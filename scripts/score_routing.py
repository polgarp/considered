#!/usr/bin/env python3
"""Score a routing eval run.

    python3 scripts/score_routing.py <routing.tsv> <out-dir> <model>   (exit 1 unless every row passes)

Reads <out-dir>/rowNN/transcript.md; a row with an INCOMPLETE marker fails.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path


def score(tsv: Path, out: Path, model: str) -> tuple[int, int, str]:
    rows = [(l.split("\t") + [""] * 5)[:5] for l in Path(tsv).read_text().splitlines()[1:] if l.strip()]
    lines, ok_n, viol = [f"# Routing eval · {model}", ""], 0, 0
    for i, (prompt, verb, must, mustnot, _fixture) in enumerate(rows, 1):
        d = Path(out) / f"row{i:02d}"
        if (d / "INCOMPLETE").exists():
            lines.append(f"FAIL · INCOMPLETE run ({(d / 'INCOMPLETE').read_text().strip()}) · {prompt}")
            continue
        text = (d / "transcript.md").read_text() if (d / "transcript.md").exists() else ""
        m = re.search(r"VERB:\s*[`*_]*([A-Za-z-]+)", text)
        got = m.group(1).lower() if m else "?"
        step = (re.search(r"FIRST STEP:\s*(.*)", text) or [None, ""])[1]
        verb_ok = re.fullmatch(verb, got) is not None
        must_ok = (not must) or re.search(must, step) is not None
        not_ok = bool(mustnot) and re.search(mustnot, step) is not None
        ok = verb_ok and must_ok and not not_ok
        ok_n += ok
        viol += not_ok
        lines.append(f"{'PASS' if ok else 'FAIL'} · expected {verb} · got {got} · {prompt}\n    first step: {step}")
    lines += ["", f"score: {ok_n}/{len(rows)} · must_not violations: {viol}"]
    return ok_n, len(rows), "\n".join(lines) + "\n"


if __name__ == "__main__":
    tsv, out, model = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
    ok, total, text = score(tsv, out, model)
    (out / "results.md").write_text(text)
    print(text, end="")
    sys.exit(0 if ok == total else 1)
