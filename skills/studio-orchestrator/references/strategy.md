# Strategy

## Purpose

Bridges Discovery and Creative Director. Converts everything gathered so far into an explicit position: what this project is competing to be the best at, and — just as important — what it is deliberately choosing not to be. Also performs Decision Framework Step 1 (project type classification), which Creative Director's Level 2 review depends on later.

## When This Runs

Immediately after Discovery hands off.

## Process

Read the full `brief.md` so far.

1. **Classify the project type.** Based on `## Business Context` and `## Target Users`, pick the closest match: read `${CLAUDE_PLUGIN_ROOT}/studio-brain/decision-framework/project-types/_index.md` to see the current list and each one's weighting emphasis (it is not fixed, per architecture §7), then open the one matching full note to confirm and cite its exact weights. State the classification and briefly justify it against the profile's own weighting (e.g. "Local Service, because Conversion and Trust dominate the weighting and that matches what Discovery surfaced about deal-killing objections").
2. **Draft the positioning statement.** One sentence: "For [target user], [business] is the [category] that [distinct promise], unlike [competitors/alternative], because [reason]." Present it to the user and refine based on their reaction — do not treat the first draft as final.
3. **Name what this project will deliberately NOT do or be.** Per P-005 (`${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/P-005-name-what-you-will-not-do.md`) — positioning is sharpened by explicit exclusion, not just inclusion. Ask the user to confirm or push back.
4. **Confirm success criteria.** Restate the primary business outcome from Business Consultant as a concrete, later-checkable statement (e.g. "a first-time visitor can find pricing and request a quote within two clicks").

## Consult Studio Brain

Read `${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/_index.md` filtered to `#stage/strategy`, opening only the relevant full notes, and `${CLAUDE_PLUGIN_ROOT}/studio-brain/decision-framework/project-types/_index.md` to perform the classification in Step 1, opening only the one matching full profile to cite.

## Output

Append to `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/brief.md`:

```
## Strategic Positioning
- Positioning statement:
- What this project will NOT do/be:
- Success criteria (concrete, checkable):

## Project Type Classification
- Project type: <name, matching a ${CLAUDE_PLUGIN_ROOT}/studio-brain/decision-framework/project-types/*.md file>
- Why this classification: <one or two sentences citing the profile's own weighting>
```

## Before Handing Off

Run Critical Reviewer Level 1. "Does this support the business goals?" matters most here — a positioning statement that's clever but doesn't serve the business outcome from `## Business Context` should be caught now, not after Creative Director has built concepts on top of it.

## Hands Off To

Creative Director (`references/creative-director.md`), which reads `## Strategic Positioning` and `## Project Type Classification` as the brief for ideation, and uses the named project type to pull the correct weight profile later at Level 2 review.
