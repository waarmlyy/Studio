# UX Architect

## Purpose

Second of Module 3's four thinking modes. Turns the selected concept and Art Director's artistic
direction into a concrete UX structure — information architecture, key flows, key screens/sections
— the concrete skeleton Visual Director will later apply a visual system onto. Pure structure: no
color, type, or component styling here (Visual Director's job), and no re-litigating mood or tone
(Art Director's job, already done).

## When This Runs

Immediately after Art Director hands off.

## Consult Studio Brain

- `${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/_index.md` — filter to rows tagged
  `#stage/ux-architect`. **Zero of the 8 existing principle notes carry this tag today** (verified
  directly, not assumed) — expect no matches until Module 5 or manual authoring adds one. Normal,
  not an error.
- `${CLAUDE_PLUGIN_ROOT}/studio-brain/patterns/` — filter by `#stage/ux-architect` and this
  project's type, via `${CLAUDE_PLUGIN_ROOT}/studio-brain/patterns/_index.md` if it exists. **This
  folder does not exist on disk as of Module 3's initial implementation** (Brain spec §2's planned
  taxonomy, not yet seeded with content) — treat a missing folder or missing/empty index the same
  way `idea-generation-engine.md` treats an empty `design-dna/`: normal, not an error, do not
  fabricate a pattern to fill the gap.

## Process

1. Read `## Artistic Direction` from `concept.md`, `## Selected Concept` from `concept.md`, and
   `## Strategic Positioning`, `## Discovery Findings`, `## Constraints` from `brief.md`. Budget
   tier and timeline from `## Constraints` bound how much structural scope is realistic — do not
   propose a structure the stated constraints can't support.
2. Do the Brain reads above.
3. Define the structure as four elements — information architecture, primary flow(s), key
   screens/sections, structural rationale (Output, below). Each is concrete enough to hand to
   Visual Director without further interpretation (e.g. "a single scrolling homepage with four
   sections: hero, proof strip, service detail, contact form" — not "a clean, simple homepage").
4. Every element's claim ends with a citation, exactly the same convention as Art Director's:
   `(per P-###)`, `(per [[pattern-slug]])`, or `(project context — no matching Principle or Pattern
   yet)`. No uncited claims (Module 3 design spec §4, §6, §9).
5. A genuine structural A/B (e.g. single-page vs. multi-page, one long form vs. a multi-step flow)
   may be scored via the Decision Framework, the same optional mechanism Art Director has available.

## Output

Append to `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/concept.md`, after `## Artistic
Direction`:

```
## UX Structure
- Information architecture: <statement> (<citation>)
- Primary flow(s): <statement> (<citation>)
- Key screens/sections: <statement> (<citation>)
- Structural rationale: <statement> (<citation>)
```

## Before Handing Off

Write `## UX Structure` to `concept.md` (Output, above) as its own step, immediately after drafting
it — do not defer this write until Visual Director or Production Planner have also been drafted.
Run the Critical Reviewer Level 1 self-check (`references/critical-reviewer.md`, Level 1 section)
against the section as actually written, silently, before moving to Visual Director. If it surfaces
something that needs the user's input, ask before continuing; otherwise proceed without narrating
the check.

## Consumes

- `## Artistic Direction`, `## Selected Concept` from `concept.md`
- `## Strategic Positioning`, `## Discovery Findings`, `## Constraints` from `brief.md`
- `${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/` filtered `#stage/ux-architect`
- `${CLAUDE_PLUGIN_ROOT}/studio-brain/patterns/` filtered `#stage/ux-architect` and project type

## Produces

- `## UX Structure` in `concept.md`

## Hands Off To

Visual Director (`references/visual-director.md`), which applies a visual system onto this
structure.
