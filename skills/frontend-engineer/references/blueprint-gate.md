# Blueprint Gate

## Purpose

First reasoning stage of `frontend-engineer` (design spec §5.1) — before any code is generated,
judges whether the approved blueprint (`## Artistic Direction`, `## UX Structure`, `## Visual
System`, `## Production Brief`) is complete enough to implement without Module 4 inventing a
decision on Module 3's behalf. This is the module's primary answer to the ADR-016 pattern (design
spec §9): a decision that was never actually made must never be implemented as if it had been.

## When This Runs

Immediately after Setup, before Generation ever dispatches the `frontend-implementer` subagent.

## Process

1. Read the full blueprint loaded by Setup.
2. For every concrete implementation-relevant detail the blueprint touches (component choices,
   design-token values, interaction rules, layout decisions, content placement), classify it into
   exactly one of two categories:
   - **A true external client dependency** — content or an asset only the client can supply (a
     photo, final copy, a logo file, a testimonial), already legitimately named in `## Production
     Brief`'s `Open dependencies` field. Does not block — it is expected, and is carried forward as
     a placeholder note for Generation (design spec §6).
   - **An unresolved implementation-critical design decision** — a choice within the studio's own
     control that the blueprint never actually made (e.g. a component named without saying which of
     two layouts it uses, a token mentioned without a value, an interaction described without a
     rule for when it triggers). Blocks.
3. **This is a judgment call, not a mechanical check** — `PROJECT_WORKSPACE_CONTRACT.md`'s
   validation rules for the four Module 3 sections check only citation-presence and cross-
   reference-by-name, never completeness (design spec §5.1). Reason about whether an engineer
   implementing this blueprint literally, with no further creative license, would have to invent
   something — if so, it's blocking, regardless of how confident the blueprint's prose sounds.
4. If any blocking gap is found: stop here. Do not proceed to Generation. Hand a structured gap
   list to Handoff — for each gap: what is unresolved, which blueprint section should have resolved
   it, and, as a pointer only (never a decision made on Module 3's behalf), which of UX Architect
   (structural/interaction decisions), Visual Director (visual/design-token decisions), or
   Production Planner (verification) most likely owns it, per the responsibility split recorded in
   `PROJECT_STATUS.md`.
5. If no blocking gap is found (including when the only open items are true client dependencies):
   continue to Generation.

## Output

A decision, not a file write (design spec §3 ownership table — only Handoff writes
`implementation-report.md`): either **pass** (continue to Generation) or **reject**, handing
Handoff a structured gap list that becomes `## Implementation Report`'s `Blueprint gaps` field with
`Status: Blueprint rejected — returned to Module 3`.

## Consumes

- The blueprint loaded by Setup (`## Artistic Direction`, `## UX Structure`, `## Visual System`,
  `## Production Brief`)

## Produces

- A pass/reject decision, consumed by `SKILL.md`'s Sequencing (continues to Generation on pass,
  skips directly to Handoff on reject) and, on reject, by Handoff's `Blueprint gaps` field.
