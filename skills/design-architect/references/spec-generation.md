# Implementation Specification Generation

## Purpose

Fourth stage of `design-architect` (design spec §9) — transforms the user-selected direction into a
complete, deterministic Implementation Specification, and writes it to disk as a full draft so
Design QA Gate always reviews the exact artifact that exists on disk, never an in-memory version
(design spec §5, §9, §13 — the fix for this pipeline's own internal-consistency review finding).

## When This Runs

Immediately after User Selection freezes a direction (`references/direction-generation.md`, Step 6).
Re-runs, on the same draft file, whenever Design QA Gate (`references/design-qa-gate.md`) returns a
correction request (bounded to 2 attempts, design spec §14).

## Process

1. **The specification must be deterministic.** Every section states a concrete decision, never a
   recommendation, wherever that is possible. If a reader could identify multiple still-valid
   options for the same decision (which spacing scale, which animation timing, which border radius,
   which typography size, which component variant), the specification is incomplete — resolve it
   here, not by leaving it for Module 4.
2. **Initial generation only** (skip this step entirely on a correction pass, Step 4): write every
   one of these fourteen sections, exact headers, into
   `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/implementation-specification.md`:
   - `## Design Tokens` — every token carries both a semantic role and an implementation value
     (e.g. `Primary Brand Color: #1F6B4D`, never a bare hex value alone).
   - `## Typography System` — concrete type scale, line-height/weight usage rules, within what the
     mandatory Next.js/Tailwind stack can render.
   - `## Color System` — palette plus explicit application rules (what never mixes, which pairs
     must hold contrast).
   - `## Component Decisions` — resolved through the Component Resolver (Step 3, below); every
     entry states `Purpose:`, `Ideal source:`, `Executable resolution:`, `Reason:`, `Rejected
     alternatives:` (when relevant), and `State variants:` (hover/focus/active/disabled/error, for
     every interactive entry).
   - `## Motion Specification` — one of the largest sections by design (Step 3, below).
   - `## Interaction Specification` — complete interaction flows (button flow, form submission
     flow, validation flow, navigation flow, accordion behavior, modal lifecycle, error recovery,
     success confirmation), not only isolated per-element states.
   - `## Layout Rules` — grid, section rhythm, vertical spacing between blocks.
   - `## Responsive Rules` — an explicit adaptation strategy per block (stack / collapse / hide /
     transform / replace-interaction / priority-changes / content-reduction), not only breakpoint
     values.
   - `## Accessibility` — explicit targets: WCAG level, minimum contrast ratio, keyboard
     navigation, focus order, screen-reader expectations, reduced-motion policy.
   - `## Conversion-Oriented UX Decisions` — every major decision states why it improves
     conversion; a decision with no business justification is not complete.
   - `## Block-by-Block Implementation Notes` — one per section of the Production Brief.
   - `## Content & Microcopy Specification` — every user-visible string Module 4 would otherwise
     invent (button labels, form-field labels, validation/error messages, empty states, loading
     states, success confirmations). Distinguished from Module 3's own body copy (headlines,
     section copy, `Open dependencies`) — this section owns only interface-level strings a
     UX/interaction decision creates, never rewrites Module 3's own copy.
   - `## Asset Requirements` — tied to `## Production Brief`'s `Open dependencies`, distinguished
     as Required / Optional / Decorative / Generated / Client-provided.
   - `## Design Constraints` — an explicit list of what must not happen during implementation, each
     line starting `- Do not`: do not introduce additional colors, do not invent animations, do not
     replace component decisions, do not simplify layouts, do not remove interaction states, do not
     reinterpret typography, do not substitute assets without explicit justification, do not invent
     user-visible copy of any kind.
3. **Component Resolver and Motion System, applied while writing the Component Decisions and
   Motion Specification sections above:**
   - **Component Resolver** — a deterministic table, not a free choice:

     | Tier | Providers (v1) | Status |
     |---|---|---|
     | Mandatory | shadcn/ui, falling back to custom Tailwind + Framer Motion when no suitable shadcn component exists | Executable — this is the only tier ever used for `Executable resolution:` |
     | Preferred | 21st.dev | Recorded only as `Ideal source:` when it would genuinely be a better fit |
     | Optional | Magic UI, Aceternity UI, Origin UI | Recorded only as `Ideal source:` when it would genuinely be a better fit |

     Every Component Decision's `Executable resolution:` always resolves to the Mandatory tier —
     Preferred/Optional providers are never resolved as executable in v1, regardless of how good a
     fit `Ideal source:` names.
   - **Motion System** — the Motion Specification section defines, made concrete with exact
     timing/easing/duration/trigger per interaction type: page transition philosophy, section
     entrance rules, scroll interaction rules, hover interaction rules, micro-interaction rules,
     loading transitions, success/error feedback, modal behavior, drawer behavior, and
     reduced-motion strategy (an explicit `prefers-reduced-motion` fallback for every animated
     element). Traceable back to the selected direction's Motion Philosophy — one coherent
     language, not an arbitrary collection of individually-nice animations.
   - **Platform:** the specification header (Task 1) always includes a `Platform:` field; in v1 it
     is always `Web — Landing/Marketing`, the only target Module 4 can build today.
4. **Correction pass only** (skip Step 2 and Step 3 entirely): re-write the same
   `implementation-specification.md` draft **in place** — modify only what Design QA Gate's
   findings explicitly named. Do not opportunistically redesign unrelated sections; every
   unrequested change is a new opportunity to introduce a fresh inconsistency.
5. Set `Status:` in the header to a provisional value (e.g. `Draft — pending QA`), never one of the
   three terminal values (Task 1) — Handoff, not this stage, ever writes a terminal `Status`.
6. Continue to Design QA Gate (`references/design-qa-gate.md`) in the same turn.

## Output

Writes the full draft `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/implementation-specification.md`
to disk (Step 2/4) with a provisional `Status` (Step 5) — this stage's second output alongside the
draft's content, so Design QA Gate always reads from disk.

## Consumes

- The user-selected direction from Direction Generation (initial generation only).
- Design QA Gate's specific findings (correction pass only, `references/design-qa-gate.md`).

## Produces

- The draft `implementation-specification.md`, consumed by Design QA Gate
  (`references/design-qa-gate.md`) and, once approved or escalated, finalized in place by Handoff
  (`references/handoff.md`).
