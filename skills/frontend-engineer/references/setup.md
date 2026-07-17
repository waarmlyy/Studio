# Setup

## Purpose

Mechanical entry step for `frontend-engineer` (design spec §3) — no reasoning, no judgment.
Resolves the target engagement, checks whether Module 3 has actually been completed, and loads the
blueprint into context for Blueprint Gate. Distinguishes precondition failure (nothing to evaluate
yet) from every other outcome this skill can reach (design spec §2).

## When This Runs

First, at the start of every `frontend-engineer` invocation.

## Process

1. Resolve `client-slug` — ask the user if not given or not inferable from context.
2. Check `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/concept.md` exists and contains a
   `## Production Brief` section.
   - **Missing file, or file exists without `## Production Brief`:** this is a **precondition
     failure**, not a blueprint rejection (design spec §2). Stop immediately. Write nothing —
     `implementation-report.md` is never created for a precondition failure (Handoff never runs;
     there is nothing to report on). Tell the user plainly that Module 3 must be completed first
     (`## Production Brief` must exist in `concept.md`) before `frontend-engineer` can run.
   - **Present:** continue to Step 3.
3. Read `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/brief.md` in full, and
   `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/concept.md`'s `## Artistic Direction`,
   `## UX Structure`, `## Visual System`, and `## Production Brief` sections in full, into context.
   These are read-only inputs for the rest of this run — nothing in this skill ever edits
   `brief.md` or `concept.md` (design spec §4, §12).

## Output

No file written. Setup only loads context and decides whether to continue (design spec §3
ownership table — Setup may only produce a precondition failure or pass through to Blueprint Gate,
never one of the four `## Status` values).

## Consumes

- `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/brief.md` (full)
- `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/concept.md`'s `## Artistic Direction`, `##
  UX Structure`, `## Visual System`, `## Production Brief`

## Produces

- Nothing on disk. Passes the loaded blueprint forward to Blueprint Gate
  (`references/blueprint-gate.md`) in the same conversation.
