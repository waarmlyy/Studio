# Production Planner

## Purpose

Fourth and final of Module 3's four thinking modes. Compiles Artistic Direction, UX Structure, and
Visual System into one concrete, implementation-ready brief for Module 4's Frontend Engineer.
Scoped to **what** must be built — asset list, component inventory, content per screen — never
**how** to build it: no tech-stack choices, no file or code structure, no implementation code.
That boundary belongs to Module 4, which does not exist yet (design spec §3.4, §8, §12;
`PROJECT_STATUS.md` Architectural Risks already flags Module 4's own consumption of this brief as
undesigned — not this mode's problem to solve).

## When This Runs

Immediately after Visual Director hands off.

## Consult Studio Brain

- `${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/_index.md` — filter to rows tagged
  `#stage/production-planner`. **Zero of the 8 existing principle notes carry this tag today**
  (verified directly) — expect no matches until Module 5 or manual authoring adds one.
- `${CLAUDE_PLUGIN_ROOT}/studio-brain/patterns/` — filter by `#stage/production-planner`, via
  `${CLAUDE_PLUGIN_ROOT}/studio-brain/patterns/_index.md` if it exists. Same missing-folder handling
  as UX Architect (`references/ux-architect.md`) — normal today, not an error.

## Process

1. Read `## Artistic Direction`, `## UX Structure`, `## Visual System` from `concept.md` in full,
   and `## Constraints` from `brief.md` for budget/timeline reality-checking.
2. Do the Brain reads above.
3. Compile the brief as four elements — asset list, component inventory, content per screen/
   section, open dependencies (Output, below). "Component inventory" means *what components are
   needed* (e.g. "a sticky mobile CTA bar, a proof-strip module, a multi-step quote form") — never
   how they're coded, what framework renders them, or what files they live in.
4. Every element's claim ends with a citation, same convention as the prior three modes: `(per
   P-###)`, `(per [[pattern-slug]])`, or `(project context — no matching Principle or Pattern yet)`.
5. **The section body must explicitly reference "Artistic Direction", "UX Structure", and "Visual
   System" by name** (Task 1's contract validation rule) — a brief that doesn't draw on the rest of
   the pipeline isn't one; restating them is not the same as referencing them, cite the specific
   element each brief item comes from.
6. Flag any open dependency (e.g. photography or copywriting still needed from the client, per
   `## Constraints`) explicitly rather than assuming it will be resolved by the time Module 4 runs.

## Output

Append to `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/concept.md`, after `## Visual
System`:

```
## Production Brief
- Asset list: <statement, referencing the Visual System/Artistic Direction element it serves> (<citation>)
- Component inventory: <statement, referencing the UX Structure element it implements> (<citation>)
- Content per screen/section: <statement> (<citation>)
- Open dependencies: <statement — production dependencies the client must still provide, or "None">
```

## Before Handing Off

Write `## Production Brief` to `concept.md` (Output, above) as its own step, immediately after
drafting it. Run the Critical Reviewer Level 1 self-check (`references/critical-reviewer.md`, Level
1 section) against the section as actually written, silently, before this brief is presented to the
user as Module 3's final deliverable. If it surfaces something that needs the user's input, ask
before continuing; otherwise proceed without narrating the check.

## Consumes

- `## Artistic Direction`, `## UX Structure`, `## Visual System` from `concept.md`
- `## Constraints` from `brief.md`
- `${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/` filtered `#stage/production-planner`
- `${CLAUDE_PLUGIN_ROOT}/studio-brain/patterns/` filtered `#stage/production-planner`

## Produces

- `## Production Brief` in `concept.md` — the final Module 3 deliverable
