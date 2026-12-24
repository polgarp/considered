#!/bin/bash
# One testbench variant: run each brief's cut cleanly, in parallel.
#   run-testbench.sh <skill-dir|none> <out-variant-dir> <model> <brief-name>...
# e.g. run-testbench.sh none runs/bare opus landing-persuade app-operate brand-site
# CUT picks the kind of cut: page-cut (default), test-cut, flow-cut, or refine-cut (each brief then
# needs a starting page in testbench/fixtures/<brief>.html, seeded into the run as cut.html).
set -euo pipefail
# The body is one function, parsed whole before it runs, and the last line exits, so
# editing this file while a bench runs can't change what that bench does next.
main() {
  HERE="$(cd "$(dirname "$0")" && pwd)"
  TB="$HERE/../../considered/workshop/testbench"
  [ $# -ge 4 ] || { echo "usage: run-testbench.sh <skill-dir|none> <out-dir> <model> <brief>..." >&2; exit 2; }
  SKILL="$1"; OUT="$2"; MODEL="$3"; shift 3
  CUT="${CUT:-page-cut}"
  [[ "$CUT" =~ ^[a-z]+-cut$ ]] || { echo "CUT must be a cut name like flow-cut" >&2; exit 2; }
  [ -f "$TB/$CUT.md" ] || { echo "no cut spec: $TB/$CUT.md" >&2; exit 2; }
  for brief in "$@"; do
    [ -f "$TB/briefs/$brief.md" ] || { echo "no brief: $brief" >&2; exit 2; }
    [ "$CUT" != refine-cut ] || [ -f "$TB/fixtures/$brief.html" ] || { echo "no fixture: fixtures/$brief.html" >&2; exit 2; }
  done
  mkdir -p "$OUT"
  # Prove isolation once per bench run; set SKIP_ISOLATION=1 only when a probe just passed.
  if [ "${SKIP_ISOLATION:-0}" != 1 ]; then
    "$HERE/test-run-clean.sh" > "$OUT/isolation.log" 2>&1 || { echo "isolation probe failed: see $OUT/isolation.log" >&2; exit 1; }
  fi
  for brief in "$@"; do
    d="$OUT/$brief"; rm -rf "$d"; mkdir -p "$d"; echo "$CUT" > "$d/cut.txt"
    [ "$CUT" != refine-cut ] || { mkdir -p "$d/files"; cp "$TB/fixtures/$brief.html" "$d/files/cut.html"; }
    { cat "$TB/briefs/$brief.md"; echo; cat "$TB/$CUT.md"; echo
      echo "When done, reply with the decisions you made and why, in a short list."; } > "$d/prompt.txt"
    ( "$HERE/run-clean.sh" "$SKILL" "$d/prompt.txt" "$d" "$MODEL" > "$d/runner.log" 2>&1 \
        || echo "run failed: $d (see runner.log)" ) &
  done
  wait
  for brief in "$@"; do
    f="$OUT/$brief/files/cut.html"
    if [ -f "$OUT/$brief/INCOMPLETE" ]; then echo "INCOMPLETE $brief ($(cat "$OUT/$brief/INCOMPLETE"))"
    elif [ ! -f "$f" ]; then echo "MISS $brief (no cut.html)"
    elif [ "$CUT" = refine-cut ] && cmp -s "$f" "$TB/fixtures/$brief.html"; then echo "UNCHANGED $brief (the fixture was not edited)"
    else echo "ok   $brief"; fi
    cat "$OUT/$brief/usage.txt" 2>/dev/null || true
  done
}
main "$@"; exit
