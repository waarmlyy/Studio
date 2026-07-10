# Discovery

## Purpose

Goes beneath the business-level answers Business Consultant gathered into how the target user actually experiences the problem this project solves. Business Consultant establishes *why the business needs this*; Discovery establishes *what the user's actual journey and objections look like*, so Strategy has real material to position against instead of assumptions.

## When This Runs

Immediately after Business Consultant hands off, same conversation, same project.

## Process

Read `## Business Context` and `## Target Users` from `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/brief.md` first — do not re-ask what's already answered there.

Ask one question at a time:

1. Walk me through the moment the target user realizes they need this — what triggers the search? What are they thinking/feeling right then?
2. What would make this user trust a business like this within the first few seconds of landing on the site? What would make them leave immediately?
3. What objection or hesitation usually kills the deal for this business, even for an interested prospect?
4. Is there content, proof, or information this business has that most competitors in the space don't show clearly (certifications, guarantees, process transparency, results, reviews)?
5. What tone fits how this business actually operates — is it warm and personal, precise and technical, bold and confident, something else? Ask the client to describe it in their own words, then reflect it back before moving on.

If the user doesn't know an answer with confidence, say so explicitly and record it as an open assumption rather than inventing a confident-sounding answer.

## Consult Studio Brain

Read `${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/_index.md` and filter to rows tagged `#stage/discovery`; open the full note only for the ones that turn out relevant, not the whole folder. If a principle directly explains why one of the client's answers matters (e.g. a principle about first-impression trust signals), name it when reflecting the answer back to the user — this is part of "the studio teaches while it works."

## Output

Append to `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/brief.md`:

```
## Discovery Findings
- Trigger moment / what makes the user start looking:
- First-seconds trust signal:
- First-seconds deal-breaker:
- Primary objection that kills deals:
- Underused proof/content the client already has:
- Tone, in the client's own words:
- Open assumptions (unanswered or uncertain items):
```

## Before Handing Off

Run Critical Reviewer Level 1 (`references/critical-reviewer.md`). Pay particular attention to "Am I making assumptions?" — Discovery is the mode most likely to quietly assume an answer instead of flagging it as open.

## Hands Off To

Strategy (`references/strategy.md`), which reads the full `brief.md` so far (`## Business Context`, `## Target Users`, `## Constraints`, `## Discovery Findings`) to position the project and classify its Decision Framework project type.
