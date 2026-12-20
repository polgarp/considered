# judge · evaluate

Use for critique, review, audit, and "does it still match what we decided".

Fresh eyes: self-review is weak for design. Where the harness can run a separate agent or a fresh context, run judge there with only the record, the output and this file.

1. Read the record: brief (including the surface's mode), upstream, stance, decisions, and earlier findings. Start by updating each earlier finding's status: open, partly resolved, resolved.
2. Look at the real output, rendered at desktop and mobile widths, not only the code. Play motion slowed and interrupt it where you can. Say what you couldn't judge.
3. Drift: compare against Decisions and Upstream. A departure without a D-entry is a finding. When the same decision is broken a second time, propose a sharper D-entry with the value or token that would have prevented it.
4. Run `jigs/checks/<discipline>.md` for the disciplines in play, and look for the habits named in `jigs/calibrations/<discipline>.md`.
5. Critique against the brief: does it serve the persona and the goal? Hierarchy, clarity, states, copy, accessibility.
6. Report findings ranked by severity (P0–P3, as in the record format). Each one says what and where, why it matters (traced to the brief, a decision or a jig ID), and the fix at the level where the cause lives. Then list what held up, so refine leaves it alone.

Write back: new findings and updated statuses under Findings; nothing to Decisions unless the user decides. Hand the open findings to refine.

## Scoring (testbench and comparisons)

Score each version 1–5 on five dimensions, citing evidence for every score:
1. **Fit and direction:** serves the brief's persona and goal; what matters reads first; the look belongs to this brief, not to a category default.
2. **System coherence:** values come from a small, consistent system (type sizes, spacing steps, colour roles, radii, durations). Count them.
3. **Traceability:** notable choices have stated reasons tracing to the brief, the stance or a decision.
4. **Craft:** execution of type, space, alignment, words and motion feel; nothing unearned.
5. **Completeness:** every state present and working, contrast and focus pass, holds at mobile width.

Score blind (versions labelled X and Y in random order). Give a preference per dimension, never a total. The owner has the final say.
