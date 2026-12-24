# Testbench procedure

The testbench shows whether a change to the framework changes what gets made. Ingest uses it; everyday work never does.

**Clean runs only.** Every run starts with no user instructions, memory or other skills, so runs are comparable and show what any user of the framework would get. The owner's taste (`~/.considered/`) is out of reach too: a clean run can read only its own folder.

**Which cuts.** Run only the briefs that exercise the slots being changed:
- brand, colour, type, stances → `briefs/brand-site.md`, `briefs/landing-persuade.md`
- ux, interaction, a11y → `briefs/app-operate.md`
- copy, motion, layout → `briefs/landing-persuade.md`, `briefs/app-operate.md`
- overviews, tables, density → `briefs/app-overview.md` (as a page cut)
- AI features → `briefs/app-operate-ai.md`

**Briefs and fixtures change only on purpose:** results from before and after a change don't compare, so note the change in the CHANGELOG and re-run the bare model (variant C) on the new version.

**Variants.** A is the framework as it is. B is a copy of it with the candidate jigs applied, in a temporary folder. Never edit the real framework before the owner decides. The bare model (no framework) is variant C, run only when the model changes or about every three months; keep its results and reuse them.

**Cost first.** Before running, tell the owner: "N runs (briefs × variants) on <model>, because <which slots changed>", and wait for a go. After the runs, report the usage each run printed.

**Each run** gets the brief plus its cut spec (see Kinds of cut) and writes `cut.html` plus its list of decisions. Then judge scores each cut blind (fresh context, versions unlabelled), using the scoring section of `workshop/verbs/judge.md`, and writes `scores.md` next to it.

**Visual or mechanical.** A visual jig (colour, type choice, layout, voice) is judged blind by the owner, per cut and per judge dimension (fit and direction, system coherence, traceability, craft, completeness), since a verdict like "X has better colours, Y better structure" is two verdicts. Direction jigs are noisy on one run: when a verdict is mixed, run B a second time before deciding. A mechanical jig (a CSS or behaviour fact you can't see in a screenshot, like balanced headings or safe areas) gets a behaviour check instead: run variant B only, scan the cuts for the behaviour its `Check:` line names, and give the owner the page to veto anything that looks worse.

**Compare.** Build one page with `scripts/compare.py`: page cuts show at true size, one width at a time, with the brief's Success line as the question; other cuts sit side by side. For the owner's review, build it **blind** first (`--blind`: sides shuffled and labelled X/Y, notes and usage hidden, a key file to open after deciding), then the open version with the decisions, scores and usage. Summarize what changed and which candidate jigs probably caused it. The owner decides; the testbench only informs.

**Where results go:** `~/.considered/testbench-runs/<date>-<what>/`.

**Without the Claude Code runner:** do the same by hand. For each variant, open a fresh session with no other customizations, paste the brief and the cut spec (for A and B, first say "use the design framework at <path>"), save `cut.html` and the decisions, then compare side by side.

**Kinds of cut.**
- **Page cut** (`page-cut.md`, the default): a whole page at real length and with real amounts of content. Use it for anything the owner judges by eye: a whole page shows how regions relate, which a panel hides. It costs about twice a test cut.
- **Test cut** (`test-cut.md`): one composed panel, made from scratch. Use it for mechanical checks, for the parts of a system up close, and for baselines that compare with earlier ones.
- **Refine cut** (`refine-cut.md`): edit an existing page (`fixtures/<brief>.html`) to a fixed request. Use it for refine jigs and for anything about keeping what works (voice, scope).
- **Flow cut** (`flow-cut.md`): one screen across its states (first use, in use, nothing found, error), with feedback after the main action and one overlay. Use it for empty states, feedback, delight and overlays.

The Claude Code runner makes page cuts unless `CUT=test-cut`, `CUT=refine-cut` or `CUT=flow-cut` says otherwise; a refine cut needs a fixture for each brief it runs (only `app-operate` has one so far). Each run records its kind in `cut.txt`; compare and scan one kind at a time (`scripts/scan_cuts.py --kind`), since a refine cut rightly keeps its fixture's choices.

**Still untested:** direct across many screens. Record such jigs as untested, or hold them.
