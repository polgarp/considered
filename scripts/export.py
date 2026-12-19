#!/usr/bin/env python3
"""Copy the Considered skill into a skills folder, with or without its jigs.

    python3 scripts/export.py <skills-dir>                    # workshop and jigs
    python3 scripts/export.py <skills-dir> --workshop-only    # workshop, empty jigs/

Writes <skills-dir>/considered. The owner's taste and history live in
~/.considered, outside the skill, and are never copied. Workshop-only keeps the jigs/ skeleton (BUILT-ON, an empty probes.tsv)
so the framework can grow its own guidance through ingest.
"""
from __future__ import annotations

import argparse
import shutil
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent / "considered"


def export(skill: Path, dest: Path, workshop_only: bool = False) -> Path:
    out = Path(dest) / "considered"
    if out.exists():
        raise FileExistsError(f"{out} already exists; remove it first")
    shutil.copytree(skill, out, ignore=shutil.ignore_patterns(".DS_Store", "__pycache__"))
    if workshop_only:
        jigs = out / "jigs"
        for f in list(jigs.rglob("*.md")):
            f.unlink()
        for d in sorted((p for p in jigs.rglob("*") if p.is_dir()), reverse=True):
            if not any(d.iterdir()):
                d.rmdir()
        probes = jigs / "probes.tsv"
        if probes.exists():
            probes.write_text(probes.read_text().splitlines(True)[0])
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("skills_dir", type=Path)
    ap.add_argument("--workshop-only", action="store_true", help="leave out the accumulated jigs")
    a = ap.parse_args(argv)
    print(export(SKILL, a.skills_dir, a.workshop_only))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
