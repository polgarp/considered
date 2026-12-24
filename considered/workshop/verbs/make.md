# make · build

Use when building screens, components, flows, copy or motion.

1. Read the record: brief, upstream, stance, decisions. No system yet: for a sizeable build, run direct first (its steps and its jigs) and say so; for a small one, derive from the existing code and log what you assumed.
2. List the tokens and components that already exist, by name, before writing a new one. Build from the system: every value comes from a token or a decision, and a gap the scale lacks is a missing step, not a one-off number. Reuse an existing component or pattern (the record's trusted solutions first) before adding one; a new one needs a reason and a D-entry. When time is short, cut scope, not finish. A new value needs a reason, the closest existing one it was weighed against, and a D-entry.
3. Use real content that spans the brief's content ranges: uneven items, one long name, a count of one, every status at once, and for AI output the wrong, partial, empty and slow cases. Build every state the element has (default, hover, focus, active, disabled, loading, empty, error).
4. When the system leaves a component's form open, build two or three working variants on named axes, each full size in its real surroundings; the owner picks, and the pick is a D-entry.
5. Before handing over, render it once at 320px, a wide desktop, a phone on its side (about 750×340) and both sides of each breakpoint the project uses, with its menus and dialogs open, and fix what the checks below catch. If you built or changed motion, play it slowed, reverse it once and trigger it ten times quickly. Hide every paragraph and check the screen still reads; cut what it didn't need. Say what you couldn't check (device-only behaviour, gestures, real data).

Jigs: `jigs/practices/make-<discipline>.md`, `jigs/calibrations/<discipline>.md` and `jigs/checks/<discipline>.md` for the disciplines in play, where they exist.

Write back: a D-entry for every new decision; note any deviation from the record and why.
