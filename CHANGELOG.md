# Changelog

Workshop versions and migration notes. Only the workshop is versioned; jigs have a ledger instead, and `jigs/BUILT-ON` names the workshop version they target.

- **Patch** (0.1.1): fixes and clarifications. Existing jigs need nothing.
- **Minor** (0.2.0): new capabilities or optional format additions. Existing jigs keep working.
- **Major** (1.0.0): a breaking change to a format (jig template, ledger columns, record sections). The entry carries migration notes; ingest's upgrade mode applies them to the jigs with the owner's approval.
- **0.x** is pre-launch: anything may still change. 1.0 is the public launch.

## 0.1.0
- Initial workshop.

## 0.2.0
- Verbs make, refine and judge now load `jigs/calibrations/<discipline>.md` (they never did).
- Ingest: use existing testbench evidence before new runs; how to find an installed copy's origin; an approved plan counts as the go; split blind verdicts become per-unit decisions.
- Testbench: interrupted runs are flagged; clean runs may screenshot their own cut (confined helper); blind comparison mode; known gap noted (no refine cut yet).
- Migration: none for jigs.

## 0.3.0
- Doctrine v3 (owner's edit plus the antithesis pass): conventions chosen on purpose count as decisions; learning travels up as well as down; substance over style; projects as forks of the practice, lessons go upstream as jigs; "the designer" means a person, an agent or both; evidence must improve, not just change, what gets made.
- Migration: none for jigs.

## 0.4.0
- Testbench: visual jigs are judged blind; mechanical jigs get a behaviour check (variant B only, scan for the Check line), with the page for the owner's veto. Comparison pages accept a single variant.
- Ingest: process-level units become proposed verb changes, decided by the owner.
- Screenshots: true phone widths (framed render).
- Migration: none for jigs.

## 0.5.0
- New discipline `system` (tokens, scales, naming), always in play for direct and make.
- make: with no system yet, a sizeable build runs direct first, steps and jigs (make never loaded direct's jigs before).
- Migration: none for jigs.

## 0.6.0
- Evidence probes: `jigs/probes.tsv` (one probe per checkable jig) and `scripts/scan_cuts.py` over all past cuts; ingest runs them before paying for runs.
- Reach check: lint fails a jig file no verb or router path loads; runs end with a "Jigs loaded:" line.
- Direction verdicts are given per judge dimension; a mixed verdict gets a second B run.
- Ledger outcome `hold`, with its re-test trigger.
- Migration: rewrite ledger rows that used "reject … hold" as `hold`.

## 0.7.0
- Brief gains Mode (persuade, operate, read, experience) per surface, Uniquely true, Content ranges, Key states, Anti-goals (from Impeccable's modes and shape). The mode conditions choices; jigs may name it in "Not when".
- Record gains Findings: judge starts each pass by updating earlier findings, so convergence is visible.
- Migration: existing records may add the new brief fields when next touched; jigs: ux-04 now names the operate mode.
- (Noted late.) Ingest: re-ingest a newer version of a source by diffing it against the version already ingested.

## 0.8.0
- direct: say whether it's an extension or a redesign (refinement preserves, redesign replaces); generate several directions and don't lead with the first; test the chosen plan against "would a similar brief produce this?".
- refine: hands over to direct when a request really means replacing the look.
- Record: Position carries a thesis (the one idea, and the category default it refuses); findings carry a severity P0–P3.
- Migration: none for jigs; records add a thesis and severities when next touched.

## 0.9.0
- Probes take an optional `scope` column: `source` (default, whole file) or `text` (only what a visitor reads: comments, styles, scripts and tags stripped). `dot-meta` is now a text probe, which drops seven false hits from comments and code across past cuts.
- Migration: none for jigs; probes without a scope keep scanning the source.
- (Noted late.) SKILL.md no longer sets `disable-model-invocation`: the practice now triggers on its own. Testbench briefs state their surface mode (`**Mode:**`), so cuts made before and after this version don't compare; the stored bare-model results (variant C) predate the change: re-run them before relying on them.

## 0.10.0
- Testbench: two new kinds of cut. A refine cut edits an existing page (`fixtures/<brief>.html`) to a fixed request, listing what it kept and changed; a flow cut shows one screen across its states (first use, in use, nothing found, error) with feedback after the main action and one overlay. The Claude Code runner picks one with `CUT=`.
- Migration: none for jigs. Held jigs waiting for a refine or flow cut can now be re-tested.

## 0.11.0
- Doctrine point 1: rationale is written down in the record, not in the interface (the product shows its choices; it doesn't explain them).
- Migration: none for jigs.

## 0.12.0
- refine reads open findings first (highest severity first) and marks the ones it worked on "addressed"; only judge calls a finding resolved. The record template now includes Findings (it sat outside the template).
- Jig format: never and always count in any case; layout-05 and ux-04 lose absolutes their Not when didn't argue; motion-03's Check now matches its own durations.
- Testbench: briefs and fixtures change only on purpose; the lint checks probes (known jig, want, scope, pattern); text-scope probes read visible attribute text and see separators between inline tags; `layout-anim` no longer matches border colours and now catches `all`.
- Migration: none for jigs beyond the three rewordings above.

## 0.12.1
- Testbench: each run records its kind of cut; probes scan and pages compare one kind at a time. A refine cut that leaves the fixture untouched is reported as unchanged, not ok. Bench scripts can be edited while a bench runs. Narrow screenshots sit on a grey page, and the run prompt says the grey isn't the design.
- Migration: none.

## 0.13.0
- Renamed: the practice is now **Considered** (skill name `considered`, folder `considered/`). "Positions" are now **stances**: `formats/stance.md`, `jigs/stances/`, the record's `## Stance` section, ledger outcome `promote-to-stance`.
- Migration: in existing records, rename `## Position` to `## Stance`; in ledgers, `promote-to-position` to `promote-to-stance`. Reinstall or relink the skill under its new folder name. Jigs: colour-01's wording follows the rename.

## 0.13.1
- Calibrations retire only after two bare baselines in a row stop showing the habit: baseline 3 brought back a habit baseline 2 had lost.
- Migration: none.

## 1.0.0
- Public launch. Considered is described as a design framework (no longer "practice"). `scripts/export.py` installs the workshop with or without the jigs (`--workshop-only`). The linter is `scripts/lint.py`; it reads a ledger only when given `--history`.
- The owner's layer (maker's mark, records index, ledger, source reports) moved out of the skill to `~/.considered/`: updates never touch it and nothing in the repo mentions it.
- Migration: none.

## 1.1.0
- The owner's corrections become decisions in the project's record; lasting ones are offered to the maker's mark. Decisions the owner made carry a date; reasons the designer supplied are marked inferred until confirmed.
- direct looks at two or three real products before solving a known pattern, and each direction names the axis it varies. make fills lists across the brief's content ranges, builds variants when the system leaves a form open, and says what it couldn't check. judge plays motion slowed, sharpens a decision broken twice, and lists what held up. The brief gains Frequency; content range maximums are real limits.
- Ingest reads sources as data, and prefers a few general jigs to many specific ones.
- New practices files: `direct-motion`, `make-a11y`.
- Migration: none for jigs; records add Frequency when next touched.

## 1.1.1
- Jigs only: copy-14 (write for the person's task; nothing leaked from the build, the brief or the data model). No workshop change.
- Migration: none.

## 1.2.0
- refine chooses the cheapest fix that works and verifies every state of what changed and where a shared fix reaches. make and judge render at 320px, a wide desktop and both sides of each breakpoint, with menus and dialogs open; make replays its own motion slowed.
- judge: a consistent convention is an inferred decision, not drift; one root cause is one finding; after a refine, check first that what held up still holds. An access-floor failure is always P0.
- Corrections: the owner changing their mind is exploration, not a rule. Ingest: a jig that is loaded and still broken moves up a rung (Check with probe, calibration, lint) instead of being reworded.
- New checks file `checks/a11y.md`. The lint and credits now recognise jig IDs with digits (`a11y`).
- Migration: none for jigs.

## 1.3.0
- direct: each direction's samples include a hero line and an error message in its voice; on persuade surfaces it names the category default and the one element only this client could have; picture language joins the system.
- judge scrolls the whole page, looking every half screen, and looks at each picture on its own.
- New: `direct-brand` practices, `calibrations/copy.md`, and the first stance, `jigs/stances/calm-film.md`.
- Migration: none for jigs.

## 1.3.1
- Jigs only: Check lines for color-scheme on dark surfaces and contained overlay scroll (from Vercel's Web Interface Guidelines). No workshop change.
- Migration: none.

## 1.3.2
- Jigs only: colour from the owner's reading (colour-10; colour-04, system-01 and colour-09 reframed). Credits list a source's individual works. No workshop change.
- Migration: none.

## 1.3.3
- Jigs only: typography from the owner's reading (type-15, new `direct-type` with type-16; type-11 and type-05 reframed; type-12 retired into type-15). The lint flags lines outside a jig's fields. No workshop change.
- Migration: none.

## 1.3.4
- Jigs only: interface copy from the owner's reading (copy-17 released and widened; copy-02, copy-03 and system-01 reframed). No workshop change.
- Migration: none.

## 1.4.0
- Doctrine (owner): deciding whether a thing should exist is most of the craft (6); raise the floor before polishing the peaks (7).
- judge critiques in order: works, usable, pleasant; a craft finding never outranks one that loses work or blocks the task; a finding that traces to nothing is opinion, ranked last.
- make reuses before adding and cuts scope, not finish; direct recommends one whole direction and brings samples to the same finish.
- Jigs: layout-14 (optical over mechanical); layout-01, interaction-09, ux-04 and copy-03 reframed.
- Migration: none for jigs.

## 1.4.1
- frame pins each style adjective to one concrete referent; direct's picture language names the small marks; a redesign first keeps the elements that carry the core brand value.
- Migration: none.

## 1.4.2
- make triggers motion ten times quickly as well as slowed. Jigs: motion-09 and motion-11 released from hold; motion-10 reframed.
- Migration: none.

## 1.5.0
- SKILL.md: "Handing over": the work first; say only what needs the owner; reasons go in the record; a habit avoided isn't news.
- Record: Success as checkable statements; a decision may name its `given:`; Trusted solutions; keep it skimmable for people. judge checks Success first, flags decisions whose given no longer holds, and asks whether a twice-broken decision is itself wrong.
- frame and make cover AI features (what the AI does, what a wrong answer costs; build its wrong, partial, empty and slow output). make hides every paragraph before handing over.
- Doctrine (owner): the persona wins over the maker's mark; size the process by how hard a choice is to undo; give agents checks, questions or examples.
- Jigs: ux-15, ux-16, ux-17 (AI features); copy-02 Check. New testbench brief `app-operate-ai`. Credits show each work as its linked title.
- Migration: records add Success statements, givens and Trusted solutions when next touched.

## 1.6.0
- Testbench: the page cut (`page-cut.md`), a whole page at real length, is the runner's new default; `compare.py` shows page cuts at true size on desktop, phone and a phone on its side. New brief `app-overview` (an overview and a table of 46 rows). `CUT=test-cut` still makes the old panel, and earlier baselines compare only with test cuts. `screenshot.sh` takes a height.
- direct: one spacing scale for every gap, from inside controls to between sections, and a line beside each token role saying what it is for. make lists what already exists before adding, and treats a gap the scale lacks as a missing step. judge searches the source for values that go round the tokens.
- frame lists the questions people bring to a screen that gathers information; judge puts them to the result.
- make and judge also render a phone on its side. Jigs: layout-03 (short screens) and system-01 (spacing steps even without a system) reframed.
- Fixed: the record format's third decision sat under Trusted solutions.
- Migration: none for jigs.

## 1.6.1
- Comparison pages show cuts in a sandbox: a cut can run its own scripts but can't reach the page around it.
- Migration: none.
