# Format: ledger

The ledger is the framework's history: one row per decision about a jig. It lives in `~/.considered/history/`. Agents doing everyday design work never read it.

```
ID · outcome · source · date · reason
motion-07 · add · emil-motion · 2026-12-20 · specific, testable, changed the motion cut
motion-03 · retire · emil-motion · 2026-12-20 · distilled into motion-07
copy-14 · reject · no-ai-slop · 2026-12-15 · restates the model's default behaviour
```

Outcomes: `add` `reframe` `replace` `distill` `retire` `reject` `hold` `promote-to-stance` `flag-gap`. A `hold` names its trigger in the reason ("re-test once make loads direct jigs").
- The latest row for an ID wins.
- IDs are never reused. Rejected and gap rows still take a fresh ID, so the history stays addressable.
- `source` is the slug of a source report, or `own` for the user's own discoveries.
