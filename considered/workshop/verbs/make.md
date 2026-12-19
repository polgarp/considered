# make · build

Use when building screens, components, flows, copy or motion.

1. Read the record: brief, upstream, stance, decisions. No system yet: for a sizeable build, run direct first (its steps and its jigs) and say so; for a small one, derive from the existing code and log what you assumed.
2. Build from the system: every value comes from a token or a decision. A new value needs a reason and a D-entry.
3. Use real content, and build every state the element has (default, hover, focus, active, disabled, loading, empty, error).
4. Before handing over, render it once at desktop and mobile widths and fix what the checks below catch.

Jigs: `jigs/practices/make-<discipline>.md`, `jigs/calibrations/<discipline>.md` and `jigs/checks/<discipline>.md` for the disciplines in play, where they exist.

Write back: a D-entry for every new decision; note any deviation from the record and why.
