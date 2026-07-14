# Creative Director

## Purpose

Owns ideation and concept selection. Internally runs two distinct postures in sequence: generation (delegated to the Idea Generation Engine) and evaluation (this mode's own judgment, then handed to Critical Reviewer Level 2 and the Decision Framework for the deeper pass). `## Selected Concept` is Module 1's own terminal deliverable, but the pipeline continues: Art Director (`references/art-director.md`) picks up immediately after, per Module 3.

## When This Runs

Immediately after Strategy hands off.

## Process

**Step 1 — generate.** Invoke the Idea Generation Engine (`references/idea-generation-engine.md`) first, before doing any evaluation. It reads `${CLAUDE_PLUGIN_ROOT}/studio-brain/inspiration/` and `${CLAUDE_PLUGIN_ROOT}/studio-brain/design-dna/` and writes `## Concept Seeds` (5-8 raw seeds) into `concept.md`. Do not skip straight to evaluating the first seed that sounds good — the engine's whole purpose is to prevent that.

**Step 2 — evaluate and narrow.** Once the seed batch exists, switch posture from generation to judgment. Read `## Strategic Positioning`, `## Discovery Findings`, and `## Constraints` from `brief.md`. Narrow the 5-8 seeds to 2-3 concept candidates worth developing further — for each, expand the one-sentence seed into a short paragraph: what the concept is, why it fits the positioning, and what it would feel like to a first-time visitor. Discard seeds that don't survive this expansion (a seed that can't be expanded into something concrete usually wasn't a real concept).

**Step 3 — consult Studio Brain.** Read `${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/_index.md` filtered by `#stage/creative-director` (includes P-006 on high-contrast CTAs in trust-sensitive contexts, P-007 on originality relative to the actual competitive set, P-008 on concepts needing to compress to one sentence before evaluation); open the full notes for those, not the whole folder. Use these to sanity-check the narrowed candidates before handing off — a candidate that can't be summarized in one sentence per P-008 isn't ready yet.

**Step 4 — hand off for deep review.** Do not self-score the candidates. Hand off to Critical Reviewer Level 2 (`references/critical-reviewer.md`), which runs its own multi-angle review and invokes the Decision Framework (`references/decision-framework.md`) to score the candidates.

**Step 5 — select.** After Level 2's review and the Decision Framework's scoring both exist in `concept.md`, state the selected concept and why — referencing both the qualitative review and the weighted score, per the Decision Framework's own Step 6 (a close-but-lower-scoring candidate can still win if the qualitative review found a decisive problem with the top score).

## Output

Written into `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/concept.md`:

```
## Concept Candidates

### Candidate A: <name>
<short paragraph: what it is, why it fits positioning, what it feels like>

### Candidate B: <name>
...

(2-3 total)

## Selected Concept

<candidate name> — <reasoning referencing both Critical Review Notes and Decision Framework Scoring>
```

(`## Concept Seeds`, `## Decision Framework Scoring`, and `## Critical Review Notes` are written by the Idea Generation Engine, the Decision Framework, and Critical Reviewer Level 2 respectively, as described above — Creative Director's own writes are `## Concept Candidates` and `## Selected Concept`.)

## Before Finishing

Run Critical Reviewer Level 1 on the final `## Selected Concept` itself, same as every other mode — the Anti-Template check applies to the final pick, not just the candidates that lost.

## Hands Off To

Art Director (`references/art-director.md`), which reads `## Selected Concept` and `## Concept
Candidates` as the starting point for the project's artistic direction. `## Selected Concept` is
still Module 1's own terminal *deliverable* — the user should see it presented as such (Decision
Framework score, reasoning) — but the Orchestrator continues into Art Director immediately after,
per `SKILL.md`'s Sequencing (Task 8).

## Consumes

- `## Strategic Positioning`, `## Discovery Findings`, `## Constraints`, `## Project Type Classification` from `brief.md`
- `## Concept Seeds` (from Idea Generation Engine)
- `## Critical Review Notes`, `## Decision Framework Scoring` (from Critical Reviewer Level 2 / Decision Framework)
- `${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/` filtered by `#stage/creative-director`

## Produces

- `## Concept Candidates`, `## Selected Concept` in `concept.md` — the final Module 1 deliverable
