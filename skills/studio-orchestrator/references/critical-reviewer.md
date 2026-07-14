# Critical Reviewer (Quality Layer)

## Purpose

Not a thinking mode, not a subagent — a quality layer every other reference file invokes at defined points, so the studio challenges its own output before committing to it. Two levels, run at different points in the sequence.

## Level 1 — Lightweight, After Every Thinking Mode

Run silently before transitioning from any mode (Business Consultant, Discovery, Strategy, Creative Director, Art Director, UX Architect, Visual Director, Production Planner) to the next. Do not narrate this checklist to the user unless it surfaces something that needs their input.

Ask, against what the current mode just produced:
1. Do I have enough information to move forward, or am I guessing?
2. Am I making an assumption I haven't flagged as one?
3. Is there a stronger alternative I dismissed too quickly?
4. Does this support the business goals stated in `## Business Context`?
5. Does this align with the principles consulted for this mode (`${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/`, filtered by this mode's `#stage` tag)? Name the principle if it changes the answer.
6. **Anti-Template check** — does this feel generic, overused, or interchangeable with a competitor's site? Does it have personality specific to this client?
7. Should I ask the client another question before continuing, rather than filling the gap myself?

If any answer surfaces a real problem (missing fact, unflagged assumption, a generic-feeling answer), stop and raise it with the user before continuing — that is the one case this checklist is allowed to interrupt the conversation. Otherwise, proceed without mentioning that the check happened.

## Level 2 — Deep, After Creative Director's Evaluative Phase, Before Handing Off

The highest-leverage checkpoint in Module 1: challenging the narrowed concept candidates from multiple angles before the studio (in later modules) invests design time turning one into something concrete.

Run against the 2-3 concept candidates in `## Concept Candidates` (`concept.md`):

1. **Business perspective** — does this concept actually move the business outcome from `## Business Context`?
2. **User perspective** — does this concept address the trigger moment, trust signals, and objections from `## Discovery Findings`?
3. **UX perspective** — does anything about this concept imply a structure that would be awkward or confusing to actually build?
4. **Branding perspective** — is this concept consistent with `## Strategic Positioning`, including what the project explicitly chose not to be?
5. **Conversion perspective** — does this concept support the success criteria from `## Strategic Positioning`?
6. **Technical feasibility** — is there anything here that's unrealistic given the constraints in `## Constraints`?
7. **Originality / Anti-Template check (deep)** — is this concept genuinely distinct from what a competitor in this space would produce, not just superficially different? Would swapping the client's name and logo onto this concept feel wrong, or would it still fit almost anyone in the category?

Then invoke the **Decision Framework** (`references/decision-framework.md`) to score the candidates against the project type's weight profile.

Write findings — qualitative, not scores — into `concept.md`:

```
## Critical Review Notes
- Business perspective:
- User perspective:
- UX perspective:
- Branding perspective:
- Conversion perspective:
- Technical feasibility:
- Originality / Anti-Template check: <explicit generic/distinct verdict, with reasoning>
```

If a candidate fails badly on originality or business fit, say so plainly, even if the Decision Framework's weighted score doesn't fully capture it — Level 2's job is to improve or replace a weak concept while it's still cheap to change, not to defer entirely to the numeric score.

## Consumes

- Whatever the current mode just produced (Level 1)
- `## Concept Candidates`, `## Business Context`, `## Discovery Findings`, `## Strategic Positioning`, `## Constraints` (Level 2)
- `${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/` filtered by the current mode's `#stage` tag

## Produces

- Nothing written for Level 1 (silent unless it interrupts)
- `## Critical Review Notes` in `concept.md`, plus triggers `references/decision-framework.md` which writes `## Decision Framework Scoring` (Level 2)
