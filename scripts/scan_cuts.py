#!/usr/bin/env python3
"""Run evidence probes over every test cut in a runs folder.

    python3 scripts/scan_cuts.py <runs-dir> [--probes considered/jigs/probes.tsv]

A probe is a regex tied to a jig's Check line: `want` is `present` (the cut should
contain it) or `absent` (it shouldn't). An optional `scope` column says where to look:
`source` (default: the whole file, for CSS and markup) or `text` (only what a visitor
reads: comments, styles, scripts and tags stripped, entities decoded).
Prints hits and how many cuts are ok.
Blind copies (`*-blind/`) are skipped so nothing is counted twice. Each run records its
kind of cut in `cut.txt` (none means a test cut); one kind is scanned at a time
(`--kind`, default test-cut), since a refine cut rightly keeps its fixture's choices.
"""
from __future__ import annotations

import argparse
import html
import re
from pathlib import Path

DEFAULT = Path(__file__).resolve().parent.parent / "considered" / "jigs" / "probes.tsv"


SCOPES = ("source", "text")
HIDDEN = re.compile(r"<!--.*?-->|<(style|script)\b.*?</\1\s*>", re.S | re.I)
TAG = re.compile(r"<[^>]*>")
# Attribute text a visitor can read: placeholders, image alternatives, button values.
SHOWN = re.compile(r"""\b(?:placeholder|alt|value)\s*=\s*(?:"([^"]*)"|'([^']*)')""", re.I)


def load(probes: Path) -> list[dict]:
    rows = [l.split("\t") for l in Path(probes).read_text().splitlines()[1:] if l.strip()]
    out = [dict(zip(("id", "jig", "want", "pattern", "note", "scope"), (r + [""] * 6)[:6])) for r in rows]
    for p in out:
        p["scope"] = p["scope"].strip() or "source"
    return out


def visible(page: str) -> str:
    """What a visitor reads: no comments, styles, scripts or tags; entities decoded."""
    page = HIDDEN.sub(" ", page)
    shown = " ".join(a or b for a, b in SHOWN.findall(page))
    return re.sub(r"\s+", " ", html.unescape(TAG.sub(" ", page) + " " + shown))


def kind_of(cut: Path) -> str:
    marker = cut.parent.parent / "cut.txt"
    return marker.read_text().strip() if marker.exists() else "test-cut"


def cuts(root: Path, kind: str = "test-cut") -> list[Path]:
    root = Path(root)
    return sorted(p for p in root.rglob("cut.html")
                  if p.parent.name == "files"
                  and not any(part.endswith("-blind") for part in p.relative_to(root).parts)
                  and kind_of(p) == kind)


def scan(root: Path, probes: Path, kind: str = "test-cut") -> dict:
    files = cuts(root, kind)
    source = {f: f.read_text(errors="replace") for f in files}
    texts = {"source": source, "text": {f: visible(s) for f, s in source.items()}}
    out = {}
    for p in load(probes):
        if p["want"] not in ("present", "absent"):
            raise ValueError(f"probe {p['id']}: want must be present or absent, not {p['want']!r}")
        if p["scope"] not in SCOPES:
            raise ValueError(f"probe {p['id']}: scope must be one of {SCOPES}, not {p['scope']!r}")
        rx = re.compile(p["pattern"], re.I)
        hits = [f for f, t in texts[p["scope"]].items() if rx.search(t)]
        ok = len(hits) if p["want"] == "present" else len(files) - len(hits)
        out[p["id"]] = {"jig": p["jig"], "want": p["want"], "note": p["note"], "scope": p["scope"],
                        "hits": len(hits), "ok": ok, "total": len(files)}
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("runs_dir", type=Path)
    ap.add_argument("--probes", type=Path, default=DEFAULT)
    ap.add_argument("--kind", default="test-cut", help="test-cut, refine-cut, flow-cut or page-cut")
    a = ap.parse_args(argv)
    for pid, r in scan(a.runs_dir, a.probes, a.kind).items():
        print(f"{pid:<14} {r['jig']:<10} want {r['want']:<7} ok {r['ok']}/{r['total']}  · {r['note']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
