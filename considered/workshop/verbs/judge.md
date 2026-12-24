# judge · evaluate

Use for critique, review, audit, and "does it still match what we decided".

Fresh eyes: self-review is weak for design. Where the harness can run a separate agent or a fresh context, run judge there with only the record, the output and this file.

1. Read the record: brief (including the surface's mode), upstream, stance, decisions, and earlier findings. Start by updating each earlier finding's status: open, partly resolved, resolved. After a refine, first check that what held up last time still holds (names, focus, reduced-motion rules, tokens).
2. Look at the real output, rendered at 320px, a wide desktop, a phone on its side (about 750×340) and both sides of each breakpoint the project uses, with its menus and dialogs open, not only the code. Scroll it top to bottom, looking every half screen, and look at each picture cropped on its own. Play motion slowed and interrupt it where you can. Say what you couldn't judge.
3. Drift: compare against Decisions and Upstream. Search the source for values that go round the tokens: a render can't show them. A departure without a D-entry is a finding, but a convention the project follows consistently is an inferred decision, not drift; the same thing done two ways is the finding. Check the brief's Success statements first. When the same decision is broken a second time, ask whether the decision itself is what's wrong; if not, propose a sharper D-entry with the value or token that would have prevented it. Flag decisions whose `given:` no longer holds.
4. Run `jigs/checks/<discipline>.md` for the disciplines in play, and look for the habits named in `jigs/calibrations/<discipline>.md`.
5. Critique in order: does it work (walk the persona's main task first and count the steps), is it usable, then is it pleasant. On a surface full of information, put the brief's questions to it ("which of these is late?") and count the steps to each answer. A craft finding never outranks one that loses work or blocks the task, and how often a surface is used raises its findings. Then against the brief: does it serve the persona and the goal? Hierarchy, clarity, states, copy, accessibility.
6. Report findings ranked by severity (P0–P3, as in the record format). One root cause is one finding, listing every place it shows; within a severity, the fix that reaches furthest comes first. Each one says what and where, why it matters (traced to the brief, a decision or a jig ID), and the fix at the level where the cause lives. A finding that traces to nothing (no brief line, decision or jig) is labelled opinion and ranked last. Then list what held up, so refine leaves it alone.

Write back: new findings and updated statuses under Findings; nothing to Decisions unless the user decides. Hand the open findings to refine.

## Scoring (testbench and comparisons)

Score each version 1–5 on five dimensions, citing evidence for every score:
1. **Fit and direction:** serves the brief's persona and goal; what matters reads first; the look belongs to this brief, not to a category default.
2. **System coherence:** values come from a small, consistent system (type sizes, spacing steps, colour roles, radii, durations). Count them.
3. **Traceability:** notable choices have stated reasons tracing to the brief, the stance or a decision.
4. **Craft:** execution of type, space, alignment, words and motion feel; nothing unearned.
5. **Completeness:** every state present and working, contrast and focus pass, holds at mobile width.

Score blind (versions labelled X and Y in random order). Give a preference per dimension, never a total. The owner has the final say.
