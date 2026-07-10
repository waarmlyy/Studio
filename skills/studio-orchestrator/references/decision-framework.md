# Decision Framework

## Purpose

A reusable mechanism for making any explicit design decision comparable and transparent — concept selection, Hero A/B, video vs photo, dark vs light, and any other decision the studio names as a real choice. Not a thinking mode; invoked by Critical Reviewer Level 2 (`references/critical-reviewer.md`) for concept selection in Module 1, and later by other modes for smaller decisions in Module 3+.

## When This Runs

Invoked by Critical Reviewer Level 2, after Creative Director has narrowed the Idea Generation Engine's raw batch down to 2-3 concept candidates.

## Process

**Step 1 — confirm the project type.** Already classified during Strategy (`## Project Type Classification` in `brief.md`). Read the matching note in `${CLAUDE_PLUGIN_ROOT}/studio-brain/decision-framework/project-types/`.

**Step 2 — pull the weight profile.** The Project Type Profile note's `weights` frontmatter field lists each relevant criterion and its weight (summing to 100). Only score the criteria listed in this profile — do not invent additional criteria inline, and do not score a criterion the profile omits.

**Step 3 — read the criterion definitions.** For each criterion named in the weight profile, read the matching note in `${CLAUDE_PLUGIN_ROOT}/studio-brain/decision-framework/criteria/` for its exact scale and description, so scoring is consistent across concepts and across sessions.

**Step 4 — score each candidate.** For each of the 2-3 concept candidates, assign 1-5 per criterion (1 = Very Weak, 5 = Excellent) per the criterion definition's scale. Write a one-line justification per score — a bare number is not a decision, it's an assertion.

**Step 5 — compute the weighted sum.** For each candidate: `sum(score_i * weight_i) / 100` across all criteria in the profile. Present the table with raw scores, weights, and the final weighted sum per candidate.

**Step 6 — state the recommendation, not just the number.** The highest weighted sum is a strong default recommendation, not an automatic winner — if a close second scores lower but resolves a concern from Critical Reviewer's qualitative review better, say so explicitly rather than mechanically picking the top number.

## Output

Written into `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/concept.md`, `## Decision Framework Scoring` section:

```
## Decision Framework Scoring

Project type: <name> (${CLAUDE_PLUGIN_ROOT}/studio-brain/decision-framework/project-types/PT-<slug>.md)

| Criterion | Weight | Candidate A | Candidate B | Candidate C |
|---|---|---|---|---|
| <criterion 1> | <weight>% | <1-5> — <one-line justification> | ... | ... |
| ... | | | | |
| **Weighted Sum** | | **<value>** | **<value>** | **<value>** |

Recommendation: <candidate>, because <reasoning, not just "highest score">.
```

## Consumes

- `## Project Type Classification` from `brief.md` (written by Strategy, `references/strategy.md`)
- `## Concept Candidates` from `concept.md` (written by Creative Director's evaluative phase, `references/creative-director.md`)
- `${CLAUDE_PLUGIN_ROOT}/studio-brain/decision-framework/project-types/*.md`
- `${CLAUDE_PLUGIN_ROOT}/studio-brain/decision-framework/criteria/*.md`

## Produces

`## Decision Framework Scoring` in `concept.md`, consumed by Critical Reviewer Level 2 when it writes `## Critical Review Notes` and by Creative Director when it writes `## Selected Concept`.
