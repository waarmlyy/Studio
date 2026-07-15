# Fidelity Review

## Purpose

Second reasoning stage of `frontend-engineer` (design spec §5.2) — after a successful build, checks
that the generated code actually matches the approved blueprint. Code-level only: reads files and
structure, never a browser, never a dev server (design spec §1). This is where the Orchestrator's
own continuous-context judgment critiques a code-writing subagent's output, the same "never accept a
subagent's output blindly" posture applied everywhere else in this studio (architecture spec §3),
now exercised for the first time against generated code rather than acquired evidence.

## When This Runs

Only after Generation (`agents/frontend-implementer.md`) returns a successful build. Never runs
against a build that failed, and never runs before Generation.

## Process

1. Read the generated code in `frontend/` and the blueprint sections loaded by Setup.
2. Check, concretely:
   - Every component named in `## Production Brief`'s component inventory exists in the code.
   - Section order in the generated pages matches `## UX Structure`.
   - Design tokens in the code (color, type scale, spacing) match `## Visual System`.
   - Interactions the blueprint requires are implemented.
3. For every mismatch found, classify it into exactly one of two categories — this is the
   load-bearing distinction the whole stage exists to make (design spec §5.2):
   - **Implementation defect** — the blueprint was clear; the generated code just doesn't match it
     yet. A normal generation miss, not a design-decision gap.
   - **Blueprint ambiguity** — the real cause is that Blueprint Gate missed a genuine unresolved
     decision (a rare miss, acknowledged as possible — design spec §5.1). The code can't be made to
     match the blueprint because the blueprint itself never actually specified the thing being
     checked.
4. **If every mismatch found is an implementation defect** (or there are no mismatches at all):
   - No mismatches: pass — continue to Handoff with `Status: Delivered`.
   - At least one implementation defect: dispatch `frontend-implementer` again for
     implementation correction (per that subagent's "Implementation correction" input shape),
     passing the specific findings. Bounded at **2 attempts, tracked independently of the
     build-repair loop inside the subagent** (design spec §5.2) — each correction attempt is a
     fresh dispatch, then re-run this Process from Step 1 against the corrected code.
   - After 2 correction attempts without a full match: stop. Continue to Handoff with `Status:
     Fidelity check failed — terminal`, listing exactly what still diverges. The buildable result
     is still handed to the user — do not discard it.
5. **If any mismatch found is a blueprint ambiguity:** stop immediately. Do **not** attempt an
   implementation-correction dispatch for it — a blueprint problem is never patched around (design
   spec §5.2, explicit project-owner instruction). Continue to Handoff with `Status: Blueprint
   rejected — returned to Module 3`, using the same structured gap format Blueprint Gate uses
   (`references/blueprint-gate.md`, Process Step 4).

## Output

A decision, not a file write (design spec §3 ownership table — only Handoff writes
`implementation-report.md`): pass (`Delivered`), correction-loop exhaustion (`Fidelity check
failed — terminal`), or blueprint ambiguity (`Blueprint rejected — returned to Module 3`) — each
handed to Handoff.

## Consumes

- `frontend/` (the generated code)
- The blueprint loaded by Setup
- `frontend-implementer`'s build-success confirmation (only runs after this)

## Produces

- A pass / correction-loop-exhausted / blueprint-ambiguity decision, consumed by Handoff.
