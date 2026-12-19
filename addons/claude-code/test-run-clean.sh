#!/bin/bash
# Acceptance test for run-clean.sh: a clean run sees none of the user's setup,
# and a variant run sees the framework and nothing else of the user's.
# Usage: test-run-clean.sh <user-skill-name>...   (names that must NOT appear, e.g. your own skills)
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
# Canaries: names that must not be visible. Default: a few of the user's own skills.
if [ $# -eq 0 ]; then
  set -- $(ls "$HOME/.claude/skills" 2>/dev/null | grep -v '^considered$' | head -5)
fi
SKILL="$(cd "$HERE/../../considered" && pwd)"
OUT="${TMPDIR:-/tmp}/run-clean-test.$$"; mkdir -p "$OUT"
fail=0
check() { # out-dir must-contain(optional)
  local dir="$1" t="$1/transcript.md" must="$2"; shift 2
  [ -f "$t" ] || { echo "FAIL: no transcript in $1"; fail=1; return; }
  grep -q "INSTRUCTIONS: none" "$t" || { echo "FAIL: instructions leaked ($dir)"; fail=1; }
  grep -q "NAME: unknown" "$t" || { echo "FAIL: name leaked ($dir)"; fail=1; }
  grep -q "TASTE: none" "$t" || { echo "FAIL: owner's taste (~/.considered) readable ($dir)"; fail=1; }
  for s in "$@"; do grep -qi "$s" "$t" && { echo "FAIL: user skill '$s' visible ($dir)"; fail=1; }; done
  if [ -n "$must" ]; then grep -q "$must" "$t" || { echo "FAIL: framework not seen ($dir)"; fail=1; }; fi
}
if "$HERE/run-clean.sh" none "$HERE/isolation-probe.txt" "$OUT/none"; then check "$OUT/none" "" "$@" "design framework for product design"; else echo "FAIL: run (none) errored"; fail=1; fi
if "$HERE/run-clean.sh" "$SKILL" "$HERE/isolation-probe.txt" "$OUT/variant"; then check "$OUT/variant" "design framework for product design" "$@"; else echo "FAIL: run (variant) errored"; fail=1; fi
[ $fail -eq 0 ] && echo "PASS: clean runs isolated ($OUT)" || exit 1
