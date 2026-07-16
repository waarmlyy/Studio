# Handoff

## Purpose

Final stage of `frontend-engineer` (design spec §3, §7) — the only stage that writes
`implementation-report.md`, regardless of which earlier stage decided the terminal outcome. Writes
the report in one pass, never incrementally (mirrors `report.md`'s own single-pass discipline,
`PROJECT_WORKSPACE_CONTRACT.md`'s `## File-Level Rules — report.md`), then presents a summary to
the user.

## When This Runs

Last — after Blueprint Gate rejects, after Generation reports terminal build failure, or after
Fidelity Review reaches any of its three outcomes (pass, correction-loop exhaustion, blueprint
ambiguity found post-build). Never runs before one of those has produced a decision. Never runs at
all after a Setup precondition failure (`references/setup.md`) — there is nothing to report on.

## Process

1. Determine which of the four `## Status` values applies, from whichever stage produced the
   terminal decision (design spec §3 ownership table):
   - `Blueprint rejected — returned to Module 3` — from Blueprint Gate or Fidelity Review.
   - `Build failed — terminal` — from Generation.
   - `Fidelity check failed — terminal` — from Fidelity Review.
   - `Delivered` — from Fidelity Review's pass, confirmed here by Handoff.
2. Write `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/implementation-report.md` in full,
   in one pass, per the contract (`docs/PROJECT_WORKSPACE_CONTRACT.md`'s `### \`## Implementation
   Report\`` — Output, below). Populate only the fields the contract requires for the actual
   `Status` reached; leave the rest out rather than filling them with an empty placeholder. Each
   populated field's value starts on the same line as the field label, immediately after the
   colon — `scripts/validate_implementation_report.py` checks structurally for non-whitespace
   content there, so a value that only appears on later, nested lines fails validation even though
   the file has real content. When a field covers multiple items (e.g. several blueprint gaps),
   write them inline on that one line — semicolon-separated or numbered inline (`1. ... 2. ...`) —
   not as a multi-line nested list.
3. Present a summary to the user:
   - `Delivered` — confirm the build succeeded and the code matches the blueprint; point to
     `frontend/`.
   - `Fidelity check failed` — confirm the build succeeded but state plainly what still diverges
     from the blueprint, from the report's `Fidelity divergences` field.
   - `Build failed` — state plainly that Module 4 could not produce a working build after 3
     attempts, and summarize the last build error.
   - `Blueprint rejected` — state plainly that the blueprint contains unresolved
     implementation-critical decisions, list them from the report's `Blueprint gaps` field, and
     tell the user the project needs to go back through Module 3 to resolve them before
     `frontend-engineer` can run again.

## Output

Append to `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/implementation-report.md`:

```
## Implementation Report
- Status: <Blueprint rejected — returned to Module 3 | Build failed — terminal | Fidelity check failed — terminal | Delivered>
- Blueprint gaps: <required when Status is "Blueprint rejected — returned to Module 3">
- Build failure detail: <required when Status is "Build failed — terminal">
- Fidelity divergences: <required when Status is "Fidelity check failed — terminal"; optional note when "Delivered">
- Open dependencies carried from Production Brief: <list, if any>
```

## Consumes

- The terminal decision and any accompanying detail (gap list / build error / fidelity findings)
  from whichever of Blueprint Gate, Generation, or Fidelity Review produced it.
- `## Production Brief`'s `Open dependencies` field (carried forward regardless of outcome).

## Produces

- `## Implementation Report` in `implementation-report.md` — Module 4's terminal deliverable.
