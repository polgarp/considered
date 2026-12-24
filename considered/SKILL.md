---
name: considered
description: Considered, a design framework for product design (apps, websites, anything with UX). Routes each design request to one process verb (frame, direct, make, judge, refine), keeps a per-project design record so choices stay systematic across sessions, and applies the framework's accumulated guidance (jigs). Use for shaping, building, critiquing or refining interfaces, brand-to-UI systems, interaction, motion and UX copy; also for ingesting other design skills into the framework.
---

# Considered

A design framework: a process (the workshop) and the guidance it has accumulated (jigs).

Read `workshop/doctrine.md` once per session: it is short and decides everything below. If `~/.considered/makers-mark.md` exists, read it too: it's the owner's taste.

## Route the request

Pick one verb, then read only that verb's file and follow it.

| Verb | The request is about… | File |
|---|---|---|
| frame | understanding: a new product or feature, unclear user, goal or success | `workshop/verbs/frame.md` |
| direct | deciding: stance, type, colour, space, motion system, structure | `workshop/verbs/direct.md` |
| make | building: screens, components, flows, copy, motion | `workshop/verbs/make.md` |
| judge | evaluating: critique, review, audit, "does it still match" | `workshop/verbs/judge.md` |
| refine | improving what exists: polish, fix, calmer, bolder, simpler, harden | `workshop/verbs/refine.md` |
| ingest | growing the framework itself: absorb a skill, article or note; upgrade the workshop | `workshop/verbs/ingest.md` |

Common words, mapped (verb + discipline tag):
- animate, transition, micro-interaction → make if new, refine if it exists · motion
- polish, tidy, fix, tighten → refine
- critique, review, audit, check, "does it match" → judge
- calmer, quieter, bolder, louder, simplify → refine · layout, colour, type
- brief, kickoff, persona, goals → frame
- style, system, tokens, typography, palette, visual direction → direct
- microcopy, error messages, labels → make or refine · copy
- onboarding, empty states → make or refine · ux, copy
- ingest, absorb, learn from this skill, upgrade the framework → ingest

Tie-breaks: improving something that exists is refine, not make. A question about whether work matches is judge. A big ask with nothing decided upstream starts at frame: say so in one line, and let the user skip it.

Disciplines (tags): `system brand ux layout type colour motion interaction copy a11y`. `system` (tokens, scales, naming) is always in play for direct and make.

## The project record

Every verb reads the record first and writes back last; `workshop/formats/record.md` defines it. The brief's **mode** for the surface (persuade, operate, read, experience) conditions every choice: what success looks like for the visitor there.
- Always glance at the project for an existing style bible or doctrine (STYLE.md, DESIGN.md, a brand guide). It is upstream even when there is no record, and even for small requests.
- Look it up in `~/.considered/history/records.md`. No entry: ask once where the record should live, and whether the project already has a style bible or doctrine. If it does, the record points to it as upstream.
- A small request with no record: proceed; offer to start one afterwards.
- If you can't write where the record lives, show the entry for the user to paste.
- The owner's corrections are decisions: an edit to your work, a value nudged until it lands, a revert, a rejected option. Record each in the project's record as a D-entry, at the level it applies to (a class of component, not one instance). Skip bugs and one-off content, and the owner changing their mind about something they asked for: that is exploration, not a rule.
- When a correction clearly holds beyond this project, offer to add it to `~/.considered/makers-mark.md`, in the owner's words, and only with their agreement.

## Handing over

Hand over the work first. Say only what needs the owner: a decision, an assumption, what you couldn't check. Reasons go in the record, not the reply, and a habit you avoided isn't news.

## First run

The owner's taste and history live in `~/.considered/`, outside the skill, so updates never touch them. If it is missing, mention once that `workshop/interview.md` sets it up. Don't block the request.
