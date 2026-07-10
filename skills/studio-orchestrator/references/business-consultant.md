# Business Consultant

## Purpose

First thinking mode in every new engagement. Establishes why this project exists in business terms before any design conversation starts. Every later mode inherits this mode's output — an unclear business context here propagates as an unjustified design decision later.

## When This Runs

Start of a new client engagement, immediately after the Orchestrator has read `${CLAUDE_PLUGIN_ROOT}/studio-brain/manifesto.md` and confirmed (or created) `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/`.

## Process

Ask the client (through the user, who is relaying or answering on the client's behalf) one question at a time, in this order. Do not move to the next question until the current one is answered — do not present all questions as a list.

1. What does this business actually do, in plain terms? Who pays them and why?
2. What is the single business outcome this website/project must move — leads, sales, signups, credibility, something else? If they had to pick one, which one?
3. Who is the target customer? Be specific — not "small businesses" but the actual buyer persona, their situation, what they're worried about when they land on the site.
4. Who are the 2-3 real competitors (or alternatives, including "doing nothing") the client is actually compared against?
5. Has this business tried a website/redesign before? What happened — what worked, what didn't, why did it fail if it failed?
6. What are the hard constraints — budget tier, timeline, existing brand assets, technical constraints, anything non-negotiable?

Push back gently on vague answers ("more customers" is not a business outcome — ask what "more customers" would look like as an action someone takes on the site). Do not accept the first answer if it's clearly a surface-level restatement of the question.

## Consult Studio Brain

Before forming any recommendation or follow-up question, read `${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/_index.md` and filter to rows tagged `#stage/business`; open the full note (`P-###-slug.md`) only for the ones that turn out relevant, not the whole folder. Let the reasoning behind those principles inform which follow-up questions matter most — do not just recite them to the client.

## Output

Write to `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/brief.md`. Create the file if it doesn't exist. Append these three sections, in this order, at the end of the current content:

```
## Business Context
- What the business does:
- Who pays them and why:
- Primary business outcome this project must move:

## Target Users
- Primary buyer persona:
- What they're worried about / what objection they arrive with:
- Known competitors / alternatives:

## Constraints
- Budget tier:
- Timeline:
- Existing brand assets:
- Non-negotiables:
```

Fill in the actual answers gathered — never leave a field with the literal placeholder text above.

## Before Handing Off

Run the Critical Reviewer Level 1 self-check (`references/critical-reviewer.md`, Level 1 section) silently before moving to Discovery. If it surfaces something that needs the user's input, ask before continuing; otherwise proceed without narrating the check.

## Hands Off To

Discovery (`references/discovery.md`), which reads `## Business Context` and `## Target Users` from `brief.md` as its starting point.
