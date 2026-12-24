# Format: project record

The record is a project's design memory. Every verb reads it first and writes back last. It lives where the project's owner says, never inside the shipped product by default.

**Finding it:** the framework keeps `~/.considered/history/records.md`, one line per project: `<project root> → <record path>`. If a project has no line, ask where the record should live, and whether the project already has a style bible or doctrine.

```
# Record: <project>

## Brief
Goal: what the product must do for whom.
Persona: one or two sentences about the main user and their situation.
Mode: persuade · operate · read · experience (per surface: what success looks like for the visitor there).
Uniquely true: what this product can say that a neighbouring product couldn't.
Content ranges: realistic minimum / typical / maximum (names, list lengths, numbers); the maximum is the real system limit, or "no limit".
Frequency: how often each main surface or action is used (many times a day, weekly, once).
Key states: the ones that matter here (first use, empty, error, overflow…).
Constraints: platform, brand, technical, time.
Anti-goals: what would feel wrong even if it looked polished.
Success: how we'll know it worked, as statements judge can check true or false.

## Upstream
- <path or URL> · existing style bible / doctrine. Authoritative; the record points, it doesn't copy.

## Stance
<stance id and name>, because <reason>. (Or: "own world" plus a short description.)
Thesis: the one idea this surface owns, and the category default it refuses.

## Decisions
D1 · Type scale 1.25, Inter for UI, Fraunces for display · editorial warmth over the tool's density · replaces —
D2 · Type scale 1.2 · the dashboard needs denser tables · replaces D1 (scale only)
D3 · 2026-12-20 · owner · Row actions always visible · tablet users have no hover (inferred) · replaces —
D4 · Status by word and icon, not colour alone · nurses read the wall tablet from across the room · given: the tablet is mounted at the station · replaces —

## Trusted solutions
- <pattern or component> · <where it lives> · why it's trusted here

## Findings
F1 · open · P1 · hierarchy: the sign-off button reads as secondary on tablet · D4
F2 · resolved (2026-12-20) · P0 · error text below 4.5:1 on the tinted card
```

Judge writes findings here with a severity (P0 blocks use or access, and an access-floor failure is always P0: no accessible name, no visible focus, a pointer-only path, failing contrast, meaning carried by colour or motion alone, content unreachable at 320px or 200% zoom, even when a decision caused it, and then the finding is against that decision; P1 breaks the brief, P2 weakens it, P3 polish) and, on its next pass, starts by updating their status (open, partly resolved, resolved). Refine marks a finding it worked on "addressed"; only judge calls it resolved. The list shows whether the design is converging.

A decision the owner made carries its date and "owner". A reason the designer supplied rather than heard is marked "(inferred)" until the owner confirms it.

A decision can name the fact it rests on (`given:`); when that fact changes, the decision is up for review. Keep the record skimmable for people as well as agents: one line per entry, newest decisions easy to find, reasons short.

**No silent drift:** a change to anything decided above needs a new D-entry naming what it replaces.
