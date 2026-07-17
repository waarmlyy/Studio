---
name: frontend-engineer
description: Use to turn an approved Module 3 blueprint (concept.md's Production Brief) into a build-verified Next.js + Tailwind + shadcn/ui + Framer Motion codebase. Reads brief.md/concept.md from an existing ${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/ engagement — does not require the original studio-orchestrator conversation to still be open. Never makes UX, visual, or product decisions; stops and returns the project to Module 3 if the blueprint contains an unresolved implementation-critical decision. Does not do browser-based QA (visual, accessibility, performance, interaction) — that is a future module's job. Do not use before concept.md contains a completed Production Brief.
---

# Frontend Engineer

## Purpose

Runs Module 4: generation, build verification, and code-level fidelity review of a Module 3
blueprint (design spec §1). A standalone skill, not a `studio-orchestrator` thinking mode — mirrors
`website-audit`'s relationship to Module 1 (design spec §2): reuses this studio's established
patterns (subagent for heavy/isolated work, Orchestrator reasoning stages for judgment) but does
not require the originating Orchestrator conversation to still be open, matching the real gap
between a client approving a blueprint and implementation actually starting.

## Session Start

1. Resolve `client-slug` — ask if not given.
2. Run Setup (`references/setup.md`) to completion. If Setup finds a precondition failure (`##
   Production Brief` missing), the run ends there — nothing else in this file runs.

## Sequencing

Run in strict order — no parallelism between stages (mirrors Module 2's own sequential-stage
precedent, design spec §3):

1. **Setup** (`references/setup.md`) — mechanical. Resolves the engagement, checks the
   precondition, loads the blueprint.
2. **Blueprint Gate** (`references/blueprint-gate.md`) — reasoning. On reject, skip directly to
   step 5 (Handoff) with `Status: Blueprint rejected — returned to Module 3`. On pass, continue.
3. **Generation** (not a reasoning stage — mechanical dispatch, owned directly by this skill, the
   same relationship Module 2's Acquisition step has to its own Stage 1/2): dispatch the
   `frontend-implementer` subagent (`agents/frontend-implementer.md`) with the full blueprint and
   the output path `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/frontend/`. Wait for its
   single final answer. On terminal build failure, skip directly to step 5 (Handoff) with `Status:
   Build failed — terminal`. On success, continue.
4. **Fidelity Review** (`references/fidelity-review.md`) — reasoning. Runs its own bounded
   implementation-correction loop (up to 2 attempts, independent of Generation's internal
   build-repair loop) by re-dispatching `frontend-implementer` for targeted corrections when the
   only findings are implementation defects. Reaches exactly one of: `Delivered`,
   `Fidelity check failed — terminal`, or `Blueprint rejected — returned to Module 3` (on
   discovering a blueprint ambiguity Blueprint Gate missed — no correction attempt in that case).
   Continue to step 5 regardless of outcome.
5. **Handoff** (`references/handoff.md`) — writes `implementation-report.md` in one pass, whatever
   the outcome, and presents a summary to the user.

## Error Handling

(Design spec §10 — exact, no interpretation left to implementation.)

- **Precondition not met** (`## Production Brief` missing) — Setup stops immediately, writes zero
  files, tells the user to complete Module 3 first.
- **Blueprint ambiguity found pre-generation** — Blueprint Gate stops before Generation ever runs;
  no code written; `Blueprint rejected` report produced by Handoff.
- **Build cannot be fixed within 3 attempts** — Generation returns terminal failure; `Build failed`
  report produced; whatever code exists is left in `frontend/` for manual inspection, not deleted.
- **Fidelity cannot be reconciled within 2 correction attempts** — `Fidelity check failed` report
  produced; the buildable-but-imperfect result is still delivered.
- **Blueprint ambiguity found post-build** (a rare Blueprint Gate miss) — Fidelity Review stops
  immediately, no correction attempt; `Blueprint rejected` report produced.
- **True client dependency still open** (`Open dependencies` in `## Production Brief`) — never an
  error. Generation proceeds with an explicit placeholder; Handoff carries it forward as a report
  line item, not a pipeline stop.

## Ending a Run

Once Handoff writes `implementation-report.md`, present its `## Status` and the relevant detail
field to the user directly (per `references/handoff.md`'s Process Step 3), and tell them the full
report is at `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/implementation-report.md`. On `Delivered` or
`Fidelity check failed`, also point to `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/frontend/`. State plainly
that browser-based QA (visual, accessibility, performance, interaction) is not performed by this
skill and is a future module's job (design spec §14) — Module 4's guarantees stop at a
build-verified, code-level-faithful project.

## Files This Skill Reads And Writes

- Reads: `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/brief.md`,
  `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/concept.md`'s `## Artistic Direction`, `##
  UX Structure`, `## Visual System`, `## Production Brief`
- Writes: `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/frontend/` (via
  `frontend-implementer`, Generation and any implementation-correction dispatch only),
  `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/implementation-report.md` (Handoff only)
- Never writes to `${CLAUDE_PLUGIN_ROOT}/studio-brain/` — this skill does not consult Studio Brain
  at all (design spec §12); the reasoning it needs already happened in Module 3. Never writes to
  `brief.md` or `concept.md` — those are Module 1/3's files, read-only here.
