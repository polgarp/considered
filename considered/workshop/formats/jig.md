# Format: jig

A jig is one piece of guidance. Every principle, practice, check and calibration uses this shape.

```
[motion-07] Animate from an already-visible state.
Why: content hidden until JS runs reads as broken on slow devices.
Not when: the reveal is the content (a story, a showcase).
Check: no element starts at opacity 0 without a fallback.
Note: optional, three lines at most, only for nuance the rule can't carry.
```

- **ID:** `<discipline>-<nn>`, unique across the framework, never reused. Disciplines: `system brand ux layout type colour motion interaction copy a11y` (`system` holds what crosses disciplines: tokens, scales, naming).
- **Rule:** one sentence, an instruction someone could follow tomorrow.
- **Why:** the reason. A rule without one is a habit.
- **Not when:** the boundary. Never and always (in any case) are allowed only when this line argues that no exception exists.
- **Check:** optional, something verifiable in the output.
- **Calibrations** add `Observed: <date> · <model>`. They compensate for a model habit and get pruned when two bare baselines in a row stop showing it (one run of three is too noisy).

Where jigs live (one level, no links between jig files):
- `jigs/principles/<discipline>.md`: timeless reasoning, kept thin.
- `jigs/practices/<verb>-<discipline>.md`: created only when there is content. Cap: 120 lines.
- `jigs/checks/<discipline>.md` and `jigs/calibrations/<discipline>.md`.
- `jigs/stances/<name>.md`: see the stance format.
