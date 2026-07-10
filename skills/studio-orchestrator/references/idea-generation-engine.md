# Idea Generation Engine

## Purpose

A generative engine, not a thinking mode — the structural mirror of the Decision Framework (`references/decision-framework.md`), which is evaluative. Runs at the very start of Creative Director's turn, before any evaluation happens, so the studio genuinely diverges before it converges instead of elaborating the first plausible idea.

## When This Runs

First step of Creative Director's turn, immediately after Strategy hands off — before Creative Director does anything evaluative.

## What It Reads

Light-touch only:
- `${CLAUDE_PLUGIN_ROOT}/studio-brain/inspiration/_index.md` — scan every row (research-library entries, Brain spec §4.7); open a full note only when its Summary or `project_types` suggests real creative fuel for this project, not every note in the folder.
- `${CLAUDE_PLUGIN_ROOT}/studio-brain/design-dna/` — every note, if any exist (may be empty in Module 1 — the studio's taste has not been seeded yet; treat an empty folder as normal, not an error). No index exists for this folder yet since it has no content — read it directly once it does.

Deliberately does **not** read `${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/` or `${CLAUDE_PLUGIN_ROOT}/studio-brain/decision-framework/` at this stage. Pulling in evaluative criteria this early collapses the search space before it's had a chance to open up — that's Creative Director's evaluative phase and Critical Reviewer Level 2's job, later.

## Process

Using `## Strategic Positioning` and `## Discovery Findings` from `brief.md` as the only required grounding (plus whatever creative fuel the Brain reads above provide), generate 5-8 raw concept seeds. Each seed is a metaphor, narrative angle, or unexpected point of view for the project — not a fully-formed concept, not a layout, not a color palette. A seed should be expressible in one sentence.

The batch must include a mix:
- 2-3 "safe" seeds that clearly serve the positioning with low risk
- 2-3 "stretch" seeds that reinterpret the positioning from a less obvious angle
- 1-2 deliberately provocative or "unreasonable" seeds — ideas that might get cut, but that ensure the safe idea isn't the only one on the table when Decision Framework ranks candidates later

Do not evaluate, rank, or filter the seeds while generating them. Generation and judgment are different postures — mixing them is the default failure mode this engine exists to prevent.

## Output

Written into `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/concept.md`, `## Concept Seeds` section:

```
## Concept Seeds

1. <one-sentence seed> — <safe / stretch / provocative>
2. ...
(5-8 total)
```

## Hands Off To

Creative Director's evaluative phase (`references/creative-director.md`), which narrows this batch to 2-3 concept candidates before Critical Reviewer Level 2 and the Decision Framework score them.
