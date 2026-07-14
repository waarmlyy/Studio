# Visual Director

## Purpose

Third of Module 3's four thinking modes. Systemizes Art Director's artistic direction into a
concrete, executable visual system — color palette, type scale, component visual language, spacing
— applied onto the structure UX Architect built. Where Art Director set an unconstrained artistic
point of view and UX Architect built structure, Visual Director's job is disciplined systemization
of both together (architecture spec §9). Reads
`${CLAUDE_PLUGIN_ROOT}/studio-brain/design-dna/` as a secondary source, after Art Director.

## When This Runs

Immediately after UX Architect hands off.

## Consult Studio Brain

- `${CLAUDE_PLUGIN_ROOT}/studio-brain/design-dna/` — secondary source (Brain spec §4.3): read
  `${CLAUDE_PLUGIN_ROOT}/studio-brain/design-dna/_index.md` first if it exists, filter to matching
  `axis`/`project_types`, open only matching full notes. Same empty-folder handling as Art Director
  (`references/art-director.md`) — normal today, not an error.
- `${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/_index.md` — filter to rows tagged
  `#stage/visual-director`. **Zero of the 8 existing principle notes carry this tag today**
  (verified directly) — expect no matches until Module 5 or manual authoring adds one.

## Process

1. Read `## Artistic Direction` and `## UX Structure` from `concept.md` in full — this mode's whole
   job is applying the first onto the second, so both must be read carefully, not skimmed.
2. Do the Brain reads above.
3. Define the visual system as four elements — color palette, type scale, component visual
   language, spacing (Output, below).
4. Every element's claim ends with a citation, same convention as Art Director/UX Architect: `(per
   DNA-###)`, `(per P-###)`, or `(project context — no matching Design DNA or Principle yet)`.
5. **The section body must explicitly reference both "Artistic Direction" and "UX Structure" by
   name at least once each** (Task 1's contract validation rule) — state plainly which artistic
   direction element and which structural element each visual decision systemizes, not just cite
   Brain sources. A visual system that never says which mood or which screen it's serving hasn't
   done the systemizing this mode exists to do.
6. A genuine visual A/B (dark vs. light theme, animate or not, etc.) may be scored via the Decision
   Framework, same optional mechanism as the two prior modes.

## Output

Append to `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/concept.md`, after `## UX
Structure`:

```
## Visual System
- Color palette: <statement, referencing which Artistic Direction mood it serves> (<citation>)
- Type scale: <statement> (<citation>)
- Component visual language: <statement, referencing which UX Structure element it applies to> (<citation>)
- Spacing: <statement> (<citation>)
```

## Before Handing Off

Write `## Visual System` to `concept.md` (Output, above) as its own step, immediately after
drafting it — do not defer this write until Production Planner has also been drafted. Run the
Critical Reviewer Level 1 self-check (`references/critical-reviewer.md`, Level 1 section) against
the section as actually written, silently, before moving to Production Planner. If it surfaces
something that needs the user's input, ask before continuing; otherwise proceed without narrating
the check.

## Consumes

- `## Artistic Direction`, `## UX Structure` from `concept.md`
- `${CLAUDE_PLUGIN_ROOT}/studio-brain/design-dna/` (secondary)
- `${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/` filtered `#stage/visual-director`

## Produces

- `## Visual System` in `concept.md`

## Hands Off To

Production Planner (`references/production-planner.md`), which compiles the full pipeline into an
implementation-ready brief.
