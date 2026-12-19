#!/bin/bash
# Routing eval: does the framework send each request to the right verb?
#   run-routing-eval.sh <skill-dir> <routing.tsv> <out-dir> [model]
# Each row runs clean (run-clean.sh), in parallel (5 at a time). Prints a score;
# exits 1 if any row fails. Results: <out-dir>/results.md
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
SKILL="$1"; TSV="$2"; OUT="$3"; MODEL="${4:-opus}"
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"
# Row setup in Python: bash `read` collapses empty tab-separated fields.
python3 -I - "$TSV" "$OUT" "$HERE" <<'PY'
import shutil, sys, pathlib
tsv, out, here = (pathlib.Path(a) for a in sys.argv[1:4])
suffix = (here / "evals" / "route-suffix.txt").read_text()
for i, line in enumerate([l for l in tsv.read_text().splitlines()[1:] if l.strip()], 1):
    prompt, verb, must, mustnot, fixture = (line.split("\t") + [""] * 5)[:5]
    d = out / f"row{i:02d}"
    (d / "files").mkdir(parents=True, exist_ok=True)
    if fixture:
        shutil.copytree(here / "evals" / "fixtures" / fixture, d / "files", dirs_exist_ok=True)
    (d / "prompt.txt").write_text(prompt + "\n" + suffix)
PY
i=0
for d in "$OUT"/row*/; do
  d="${d%/}"
  ( "$HERE/run-clean.sh" "$SKILL" "$d/prompt.txt" "$d" "$MODEL" > "$d/runner.log" 2>&1 || true ) &
  i=$((i+1)); [ $((i % 5)) -eq 0 ] && wait
done
wait
python3 -I "$HERE/../../scripts/score_routing.py" "$TSV" "$OUT" "$MODEL"
