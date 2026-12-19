# Claude Code add-ons (optional)

Everything here is a convenience for Claude Code. The framework works without it. The testbench scripts need Python 3; screenshots need Google Chrome (set `CHROME` if it isn't in the default place).

- `run-testbench.sh <skill-dir|none> <out-dir> <model> <brief…>`: one bench variant, every brief in parallel, after an isolation probe (`SKIP_ISOLATION=1` only when one just passed). `CUT=refine-cut` or `CUT=flow-cut` picks the kind of cut (default `test-cut`); a refine cut needs `workshop/testbench/fixtures/<brief>.html`.
- `run-clean.sh <skill-dir|none> <prompt-file> <out-dir> [model]`: one isolated run. Uses `claude -p --safe-mode`, so no CLAUDE.md, memory, skills, plugins or hooks leak in, on a normal subscription login. The framework variant is passed by path, the same way any harness without skills would use it.
- `screenshot.sh <file.html> <width> <out.png>`: the only shell command a clean run may use. Renders a cut with headless Chrome from an isolated local copy; widths under 520px render inside a frame of that width.
- `test-run-clean.sh <your-skill-names…>`: proves the isolation. Pass a few of your own skill names; the test fails if a run can see them, your instructions or your name.
- `run-routing-eval.sh <skill-dir> evals/routing.tsv <out-dir> [model]`: checks that requests reach the right verb, scored by `scripts/score_routing.py`.

Never edit these scripts in place while a bench is running.
