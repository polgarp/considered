#!/usr/bin/env python3
"""Build a comparison page from testbench runs.

    python3 scripts/compare.py <variant-dir> [<variant-dir> [<variant-dir>]] --out <page.html>

A variant dir holds one folder per brief, each as run-clean.sh leaves it:
files/cut.html, transcript.md, usage.txt, and optionally scores.md (judge).
Cuts are linked with paths relative to the page, so keep the page next to the runs.
Page cuts are shown at true size, one width at a time (desktop, phone, phone on its
side), since half a window squeezes a desktop page; other cuts sit side by side.
"""
from __future__ import annotations

import argparse
import html
import json
import os
import random
import re
import shutil
from datetime import date
from pathlib import Path

TESTBENCH = Path(__file__).resolve().parent.parent / "considered" / "workshop" / "testbench"
TEMPLATE = TESTBENCH / "comparison-template.html"
REVIEW = TESTBENCH / "review-template.html"


def read(p: Path, fallback: str) -> str:
    return p.read_text() if p.exists() else fallback


def cell(variant: Path, brief: str, out: Path, label: str | None = None) -> str:
    """One column. With a label (blind mode) the variant dir is already an anonymised copy:
    no notes or usage are shown, since both can reveal which variant it is."""
    d = variant / brief
    cut = d / "files" / "cut.html"
    if cut.exists():
        src = html.escape(os.path.relpath(cut, out.parent))
        view = f'<iframe sandbox="allow-scripts allow-forms" src="{src}" loading="lazy"></iframe><div class="usage"><a href="{src}">open</a></div>'
    else:
        view = '<div class="missing">no cut produced</div>'
    if (d / "INCOMPLETE").exists():
        why = html.escape(read(d / "INCOMPLETE", "").strip())
        view = f'<div class="warn">run did not finish ({why}): not a fair comparison</div>' + view
    scores = html.escape(read(d / "scores.md", "not scored"))
    notes = html.escape(read(d / "transcript.md", "no notes"))
    usage = html.escape(read(d / "usage.txt", "").strip())
    if label:
        return f'<div class="col"><h3>{label}</h3>{view}<details open><summary>scores</summary><pre>{scores}</pre></details></div>'
    return (f'<div class="col"><h3>{html.escape(variant.name)}</h3>{view}'
            f'<details open><summary>scores</summary><pre>{scores}</pre></details>'
            f'<details><summary>notes</summary><pre>{notes}</pre></details>'
            f'<div class="usage">{usage}</div></div>')


def blind_copies(variants: list[Path], out: Path, seed: int | None) -> tuple[list[Path], list[str]]:
    """Shuffle variants, copy each to <page-stem>-blind/<label>/ and write the key file."""
    order = list(variants)
    random.Random(seed).shuffle(order)
    labels = "XYZ"[:len(order)]
    base = out.parent / f"{out.stem}-blind"
    shutil.rmtree(base, ignore_errors=True)
    copies = []
    for label, v in zip(labels, order):
        dst = base / label
        for brief in (p for p in v.iterdir() if p.is_dir()):
            cut = brief / "files" / "cut.html"
            if cut.exists():
                (dst / brief.name / "files").mkdir(parents=True, exist_ok=True)
                shutil.copy(cut, dst / brief.name / "files" / "cut.html")
            if (brief / "INCOMPLETE").exists():
                (dst / brief.name).mkdir(parents=True, exist_ok=True)
                shutil.copy(brief / "INCOMPLETE", dst / brief.name / "INCOMPLETE")
            if (brief / "scores.md").exists():
                (dst / brief.name).mkdir(parents=True, exist_ok=True)
                shutil.copy(brief / "scores.md", dst / brief.name / "scores.md")
            (dst / brief.name).mkdir(parents=True, exist_ok=True)
        copies.append(dst)
    key = ["# Blind key: open after deciding", ""] + [f"- {l} = {v.name} ({v})" for l, v in zip(labels, order)]
    (out.parent / f"{out.stem}.key.md").write_text("\n".join(key) + "\n")
    return copies, list(labels)


def success(brief: str) -> str:
    """The brief's Success line: what the owner judges the page against."""
    m = re.search(r"^\*\*Success:\*\*\s*(.+)$", read(TESTBENCH / "briefs" / f"{brief}.md", ""), re.M)
    return m.group(1).strip() if m else ""


def review_data(variants: list[Path], labels: list[str | None], briefs: list[str], out: Path, meta: str) -> str:
    """Data for the true-size page, as JSON that is safe inside a script element."""
    data = {"meta": meta, "briefs": {}}
    for brief in briefs:
        cuts = {}
        for v, label in zip(variants, labels):
            d = v / brief
            cut = d / "files" / "cut.html"
            why = read(d / "INCOMPLETE", "").strip()
            notes = [read(d / f, "").strip() for f in (["scores.md"] if label else ["scores.md", "transcript.md", "usage.txt"])]
            cuts[label or v.name] = {
                "src": Path(os.path.relpath(cut, out.parent)).as_posix() if cut.exists() else "",
                "warn": f"run did not finish ({why}): not a fair comparison" if (d / "INCOMPLETE").exists() else "",
                "notes": "\n\n".join(n for n in notes if n),
            }
        data["briefs"][brief] = {"ask": success(brief), "cuts": cuts}
    return json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")


def build(variants: list[Path], out: Path, title: str = "Testbench comparison",
          blind: bool = False, seed: int | None = None) -> None:
    variants = [Path(v) for v in variants]
    out = Path(out)
    kinds = {(d / "cut.txt").read_text().strip() if (d / "cut.txt").exists() else "test-cut"
             for v in variants if v.is_dir() for d in v.iterdir() if d.is_dir()}
    if len(kinds) > 1:
        raise ValueError(f"different kinds of cut don't compare: {', '.join(sorted(kinds))}")
    labels = [None] * len(variants)
    if blind:
        variants, labels = blind_copies(variants, out, seed)
    briefs = sorted({p.name for v in variants if v.is_dir() for p in v.iterdir() if p.is_dir()})
    names = labels if blind else [v.name for v in variants]
    meta = f"{date.today().isoformat()} · " + " vs ".join(names)
    if blind:
        meta += f" · blind: decide first, then open {out.stem}.key.md"
    if kinds == {"page-cut"}:
        out.write_text(REVIEW.read_text().replace("{{title}}", html.escape(title))
                       .replace("{{data}}", review_data(variants, labels, briefs, out, meta)))
        return
    rows = []
    for brief in briefs:
        cols = "".join(cell(v, brief, out, l) for v, l in zip(variants, labels))
        rows.append(f'<section><h2>{html.escape(brief)}</h2><div class="row">{cols}</div></section>')
    page = (TEMPLATE.read_text()
            .replace("{{title}}", html.escape(title))
            .replace("{{meta}}", html.escape(meta))
            .replace("{{columns}}", str(len(variants)))
            .replace("{{rows}}", "\n".join(rows)))
    out.write_text(page)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("variants", nargs="+", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--title", default="Testbench comparison")
    ap.add_argument("--blind", action="store_true", help="shuffle, label X/Y/Z, hide notes; key in <page>.key.md")
    a = ap.parse_args(argv)
    if not 1 <= len(a.variants) <= 3:
        ap.error("give one to three variant dirs (one: a behaviour check)")
    build(a.variants, a.out, a.title, blind=a.blind)
    print(a.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
