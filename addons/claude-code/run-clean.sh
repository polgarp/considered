#!/bin/bash
# Clean, isolated testbench run (Claude Code only).
#
#   run-clean.sh <skill-dir|none> <prompt-file> <out-dir> [model]
#
# Isolation: `claude -p --safe-mode` disables every customization (CLAUDE.md,
# memory, skills, plugins, hooks, MCP) while keeping subscription auth. The run
# works in a fresh temp folder (outside any repo); safe mode hides skills, so a
# framework variant is copied in next to it and named in the
# prompt. Afterwards the outputs are copied back into <out-dir>.
#
# Writes: <out-dir>/files/ (generated files, replaced each run), <out-dir>/skill
# (the snapshot the run used), transcript.md, usage.txt, run.json, and INCOMPLETE
# when the run didn't finish.
set -euo pipefail
# One function, parsed whole, then exit: editing this file mid-run can't change the run.
main() {

  if [ $# -lt 3 ]; then
    echo "usage: run-clean.sh <skill-dir|none> <prompt-file> <out-dir> [model]" >&2
    exit 2
  fi
  SKILL="$1"; PROMPT_FILE="$2"; OUT="$3"; MODEL="${4:-opus}"
  HERE="$(cd "$(dirname "$0")" && pwd)"
  [ -f "$PROMPT_FILE" ] || { echo "no prompt file: $PROMPT_FILE" >&2; exit 2; }
  mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"

  WORK="$(mktemp -d)"; trap 'rm -rf "$WORK"' EXIT
  mkdir -p "$WORK/files"
  # Pre-seeded inputs (eval fixtures) in <out-dir>/files are copied in; old outputs are not
  # carried over because the caller seeds a fresh files/ for each run.
  [ -d "$OUT/files" ] && cp -R "$OUT/files/." "$WORK/files/"

  PROMPT="$(cat "$PROMPT_FILE")"
  ADD_DIR=()
  if [ "$SKILL" != "none" ]; then
    [ -f "$SKILL/SKILL.md" ] || { echo "not a skill dir (no SKILL.md): $SKILL" >&2; exit 2; }
    # The owner's taste (~/.considered) is outside the copy and outside the run's reach.
    rsync -a "$SKILL/" "$WORK/skill/"
    rm -rf "$OUT/skill"; cp -R "$WORK/skill" "$OUT/skill"
    PROMPT="Use the design framework at $WORK/skill: read its SKILL.md first and follow it.

  $PROMPT"
    ADD_DIR=(--add-dir "$WORK/skill")
  fi

  # Rendering: the only shell command allowed is the screenshot helper.
  SHOT="$HERE/screenshot.sh"
  PROMPT="$PROMPT

  To look at what you built, render it with: \`$SHOT <file.html> <width> <out.png> [height]\` (e.g. widths 1240 and 390; the height is 1400 unless you give one), run from the folder that holds the file, then read the PNG. Widths under 520 render inside a frame of that width on a grey page: the grey is not part of your design."

  cd "$WORK/files"
  set +e
  claude -p --safe-mode --model "$MODEL" --permission-mode acceptEdits \
    --allowedTools "Bash($SHOT:*)" \
    --output-format json ${ADD_DIR[@]+"${ADD_DIR[@]}"} -- "$PROMPT" \
    < /dev/null > "$OUT/run.json"
  set -e

  rm -rf "$OUT/files"; cp -R "$WORK/files" "$OUT/files"
  python3 -I "$HERE/../../scripts/finish_run.py" "$OUT"
}
main "$@"; exit
