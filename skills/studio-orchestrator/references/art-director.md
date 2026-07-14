# Art Director

## Purpose

First of Module 3's four thinking modes. Sets the selected concept's artistic direction — mood,
rhythm, hierarchy, visual metaphor — before any structure exists to constrain it, the way a real
agency's Art Director partners with the Creative Director on how a concept should *feel* before UX
Architect builds anything concrete. Reads `${CLAUDE_PLUGIN_ROOT}/studio-brain/design-dna/` as its
primary source (architecture spec §9, Brain spec §4.3).

## When This Runs

Immediately after Creative Director hands off (`## Selected Concept` exists in `concept.md` and
Critical Reviewer Level 1 has passed on it).

## Consult Studio Brain

- `${CLAUDE_PLUGIN_ROOT}/studio-brain/design-dna/` — primary source. Read
  `${CLAUDE_PLUGIN_ROOT}/studio-brain/design-dna/_index.md` first if it exists, filter to notes
  whose `axis`/`project_types` match this project, and open only those full notes. **This folder
  does not exist on disk as of Module 3's initial implementation** — the studio's taste has not been
  seeded yet (architecture spec §14). Treat a missing folder or a missing/empty index exactly the
  same as `idea-generation-engine.md` already treats an empty `design-dna/`: normal, not an error.
  Do not fabricate a Design DNA note or its content to fill the gap.
- `${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/_index.md` — filter to rows tagged
  `#stage/art-director`. **As of Module 3's initial implementation, zero of the 8 existing
  principle notes carry this tag** (verified against every note's frontmatter during design/
  planning, not assumed) — this will return no matches today. This is the current normal state, not
  a defect in this file; a future project's Knowledge Extraction (Module 5) or manual authoring may
  add matching principles later, at which point this read starts returning real results without any
  change to this file.

## Process

1. Read `## Selected Concept` and `## Concept Candidates` from `concept.md`, and `## Strategic
   Positioning` and `## Discovery Findings` from `brief.md`, as grounding — what was chosen, why,
   and what emotional/business context it has to serve.
2. Do the Brain reads above.
3. Write the artistic direction as four short, specific statements — mood, rhythm, hierarchy, visual
   metaphor (Output, below). Each is a real creative judgment ("confident and unhurried, not
   energetic" — not "modern and clean"), not a placeholder-shaped generality.
4. **Every statement must end with a citation.** Module 2 already writes citations directly into its
   deliverable (`Based on: OBS-###` in `report.md`); Module 1's reference files ground reasoning in
   `P-###` principles but do not write inline citations into `brief.md`/`concept.md` themselves.
   Module 3 extends visible, per-statement citation into its own deliverable content, following
   Module 2's precedent for user-facing citation: `(per DNA-###)` when a matching Design DNA note
   exists, `(per P-###)` when a matching principle exists, `(per [[pattern-slug]])` when a matching
   pattern applies, or, when none of those exist — expected to be the common case today, per the
   Consult Studio Brain section above — the explicit form `(project context — no matching Design DNA
   or Principle yet)`. Never leave a statement uncited; an unbacked assertion and an
   honestly-labeled project-context judgment are both acceptable, silence is not (Module 3 design
   spec §4, §6, §9).
5. If a genuinely binary artistic choice exists (e.g. documentary-realist photography vs. high-gloss
   commercial imagery as the concept's visual register), it may be scored explicitly via the
   Decision Framework (`references/decision-framework.md`) the same way Creative Director already
   invokes it for concept selection — optional, only when a real named choice exists, not required
   for every statement.

## Output

Append to `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/concept.md`, after `## Selected
Concept`:

```
## Artistic Direction
- Mood: <statement> (<citation>)
- Rhythm: <statement> (<citation>)
- Hierarchy: <statement> (<citation>)
- Visual metaphor: <statement> (<citation>)
```

## Before Handing Off

Write `## Artistic Direction` to `concept.md` (Output, above) as its own step, immediately after
drafting it — do not defer this write until UX Architect, Visual Director, or Production Planner
have also been drafted. Run the Critical Reviewer Level 1 self-check
(`references/critical-reviewer.md`, Level 1 section) against the section as actually written,
silently, before moving to UX Architect. If it surfaces something that needs the user's input, ask
before continuing; otherwise proceed without narrating the check.

## Consumes

- `## Selected Concept`, `## Concept Candidates` from `concept.md`
- `## Strategic Positioning`, `## Discovery Findings` from `brief.md`
- `${CLAUDE_PLUGIN_ROOT}/studio-brain/design-dna/` (primary)
- `${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/` filtered `#stage/art-director`

## Produces

- `## Artistic Direction` in `concept.md`

## Hands Off To

UX Architect (`references/ux-architect.md`), which reads `## Artistic Direction` as grounding for
the concept's structure.
