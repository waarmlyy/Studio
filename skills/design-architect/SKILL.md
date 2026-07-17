---
name: design-architect
description: Use to turn a completed Module 3 blueprint (concept.md's Production Brief, Artistic Direction, UX Structure, Visual System) into a complete, deterministic Implementation Specification, so Module 4 (Frontend Engineer) never has to make a design decision of its own. Auto-invoked by studio-orchestrator immediately after Production Planner completes — normally not invoked directly. Generates several strategically distinct creative directions, waits for the user to select one, then produces the full specification (design tokens, components, motion, interaction, layout, responsive, accessibility, conversion rationale, microcopy, assets, constraints), gated by an independent Design QA Gate before delivery. Do not use before concept.md contains a completed Production Brief.
---

# Design Architect

## Purpose

Runs the module described in
`docs/superpowers/specs/2026-07-16-design-architect-design.md` (§1): transforms Module 3's creative
intent into an implementation-ready specification through six explicit reasoning stages. A
standalone skill with its own versioning and tests, but auto-invoked by `studio-orchestrator`'s
Sequencing (design spec §2) — from the user's perspective, the Studio session continues
uninterrupted.

## Session Start

1. Resolve `client-slug` — already known from the ongoing `studio-orchestrator` conversation in the
   normal auto-invoked case; ask only if genuinely ambiguous.
2. Run Setup / Preconditions (`references/setup.md`) to completion. If it rejects, the run ends
   there at Handoff with `Status: Insufficient input — returned to Module 3` — nothing else in this
   file runs.

## Sequencing

Run in strict order — no parallelism between stages:

1. **Setup / Preconditions** (`references/setup.md`) — combines a mechanical section-presence check
   with a judgment call about whether enough specificity exists to generate quality directions. On
   reject, skip directly to step 6 (Handoff) with `Status: Insufficient input — returned to Module
   3`. On pass, continue.
2. **Direction Generation** (`references/direction-generation.md`) — reasoning. Generates 4–6
   strategically distinct directions with evidence-backed reasoning, then pauses for User Selection
   (embedded in this same stage's own flow, design spec §8) — no implementation-specification work
   begins before the user picks exactly one.
3. **Implementation Specification Generation** (`references/spec-generation.md`) — reasoning +
   persistence. Writes the full draft `implementation-specification.md` to disk with a provisional
   `Status`.
4. **Design QA Gate** (`references/design-qa-gate.md`) — reasoning, read-only. Reads the draft from
   disk. On pass, continue to step 6 with `Approved`. On fail, continue to the Bounded Correction
   Loop, below.
5. **Bounded Correction Loop** (owned by this Sequencing, not a separate reference file): on a
   Design QA Gate failure, re-invoke Implementation Specification Generation's correction-pass
   Process (Step 4 of `references/spec-generation.md`) with the specific findings, then re-invoke
   Design QA Gate again on the re-written draft. Repeat up to 2 correction attempts total. If Design
   QA Gate still fails after the second attempt, continue to step 6 with `QA exhausted — escalated
   to user`, carrying the full findings history from all attempts.
6. **Handoff** (`references/handoff.md`) — finalizes `implementation-specification.md`'s terminal
   `Status` in one pass, whatever the outcome, and presents a summary to the user.

## Error Handling

(Design spec §6, §13, §14, §16 — exact, no interpretation left to implementation.)

- **Insufficient blueprint information** (`## Artistic Direction`/`## UX Structure`/`## Visual
  System`/`## Production Brief` missing, or present but too thin for quality direction generation)
  — Setup / Preconditions stops immediately; `Insufficient input` report produced by Handoff.
- **User accepts none of the proposed directions** — not an error. Direction Generation regenerates
  once with the user's feedback (bounded to one round); if the user still selects nothing, the run
  pauses for explicit guidance rather than forcing a choice.
- **Design QA Gate finds issues within the 2-attempt correction budget** — Implementation
  Specification Generation re-writes the draft in place, targeting only the named findings; Design
  QA Gate re-reviews from disk.
- **Design QA Gate still fails after 2 correction attempts** — `QA exhausted` report produced by
  Handoff, carrying the full findings history and an explanation of why convergence was not
  achieved; the draft specification is still delivered for the user's own judgment, not discarded.

## Ending a Run

Once Handoff finalizes `implementation-specification.md`, present its `## Implementation
Specification` `Status` and the relevant detail to the user directly (per
`references/handoff.md`'s Process Step 4), and tell them the full specification is at
`${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/implementation-specification.md`. State
plainly that Module 4 does not yet consume this file automatically — connecting the two is a future
design, not built by this skill (design spec §4).

## Files This Skill Reads And Writes

- Reads: `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/brief.md`,
  `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/concept.md`'s `## Artistic Direction`, `##
  UX Structure`, `## Visual System`, `## Production Brief`
- Writes: `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/implementation-specification.md`
  (Implementation Specification Generation writes the draft; Handoff finalizes the terminal
  `Status`; no other stage writes)
- Never writes to `${CLAUDE_PLUGIN_ROOT}/studio-brain/` — this skill does not consult Studio Brain
  at all; the reasoning it needs already happened in Module 3. Never writes to `brief.md` or
  `concept.md` — those are Module 1/3's files, read-only here.
