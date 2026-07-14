## Business Context
- What the business does: Sells a project-tracking tool for small remote teams (5-20 people).
- Who pays them and why: The team lead or founder, because they're currently coordinating work over chat and losing track of who owns what.
- Primary business outcome this project must move: Free trial signups from the marketing homepage.

## Target Users
- Primary buyer persona: A founder or team lead at a 5-20 person remote company, not a dedicated PM, evaluating tools in spare moments between other work.
- What they're worried about / what objection they arrive with: "This will be one more tool nobody actually uses" — prior tool-adoption fatigue.
- Known competitors / alternatives: Two established project-tracking SaaS incumbents, plus "just using a shared spreadsheet."

## Constraints
- Budget tier: Small, self-funded — a few thousand dollars for design/build.
- Timeline: 4 weeks to a shippable homepage.
- Existing brand assets: A logo and a primary brand color exist; no design system.
- Non-negotiables: Must clearly show the product UI, not just marketing claims — the founder is skeptical of "trust us" SaaS marketing pages.

## Discovery Findings
- Trigger moment / what makes the user start looking: A missed handoff or dropped task that visibly cost the team something this week.
- First-seconds trust signal: Seeing the actual product screen, not an illustration.
- First-seconds deal-breaker: A page that reads like every other SaaS template ("all-in-one platform for modern teams").
- Primary objection that kills deals: Belief that adoption will fail the way the last tool's adoption failed.
- Underused proof/content the client already has: Real screenshots of the product's actual task board, already in daily use by the client's own team.
- Tone, in the client's own words: "Direct, not corporate. We're built by a small team for small teams."
- Open assumptions (unanswered or uncertain items): Whether a live interactive demo is technically feasible within the 4-week timeline — unconfirmed with engineering.

## Strategic Positioning
- Positioning statement: For remote team leads burned by tools nobody adopted, [Product] is the project tracker that shows its real interface before asking for a signup, unlike incumbents that lead with abstract feature claims, because a skeptical buyer trusts what they can see working.
- What this project will NOT do/be: Will not use generic "all-in-one platform" language, and will not hide the actual product behind marketing illustrations.
- Success criteria (concrete, checkable): A visible, real product screenshot above the fold, and a working free-trial signup path in one visible action from the homepage.

## Project Type Classification
- Project type: SaaS
- Why this classification: The buyer's core task is evaluating and understanding a self-serve product before trusting it, matching `PT-saas`'s weighting toward Usability and Information Architecture over Conversion/Trust alone.

## Concept Seeds

1. Show The Board, Not The Pitch — lead the homepage with the actual product's task board, mid-use, instead of an illustration or abstract feature grid. — safe
2. The Handoff That Didn't Drop — build the entire homepage narrative around one concrete before/after: a task that would have been dropped, now visibly tracked. — safe
3. Built By Five People, For Five People — foreground the small-team origin story as the trust device, instead of enterprise-style logos/testimonials the client doesn't have yet. — stretch
4. Try It Before You Type Anything — make an interactive, no-signup product sandbox the hero, not a screenshot. — provocative

## Concept Candidates

### Candidate A: Show The Board, Not The Pitch
Combines seeds 1 and 2. The homepage hero is the actual product task board mid-use, annotated with one concrete before/after story (a task that would have been dropped, now visibly owned and tracked), directly beside a single free-trial CTA. This executes the positioning statement's core claim — proof over abstraction — and directly answers Discovery's first-seconds trust signal (seeing the real product) and deal-breaker (generic SaaS template language) at once.

### Candidate B: Built By Five People, For Five People
Combines seed 3 with a lighter version of seed 2. The homepage leads with the small-team origin story and direct, informal tone as the primary trust device, with the product board shown as supporting evidence rather than the hero. This is the most direct execution of the client's stated tone ("direct, not corporate") but is a weaker match to Discovery's specific first-seconds trust signal, which named seeing the real interface, not hearing the founder story, as the actual trust trigger.

## Critical Review Notes
- Business perspective: Candidate A more directly targets the stated business outcome (trial signups) by putting the CTA beside proof rather than beside a story.
- User perspective: Candidate A answers the exact first-seconds trust signal Discovery surfaced; Candidate B answers the tone preference but not the specific trust trigger.
- UX perspective: Candidate A requires a real, presentable product screenshot/board state — a content dependency, not a structural risk. Candidate B is structurally simpler but weaker on Discovery's actual evidence.
- Branding perspective: Both match "direct, not corporate"; Candidate A demonstrates it structurally (show, don't tell), Candidate B states it narratively.
- Conversion perspective: Candidate A's proof-beside-CTA structure most directly matches the stated success criteria (visible product screenshot above the fold, one visible signup action).
- Technical feasibility: Candidate A needs a real, clean product screenshot the client must provide — a scheduling dependency, not a build-complexity one. Candidate B has no equivalent dependency.
- Originality / Anti-Template check: Neither candidate reads as generic "all-in-one platform" SaaS marketing; Candidate A's screenshot-led structure is a more structurally distinct move against the two named incumbents (who both lead with illustrated feature grids) than Candidate B's founder-story framing, which is a more common SaaS pattern.

## Decision Framework Scoring

Project type: SaaS (studio-brain/decision-framework/project-types/PT-saas.md)

| Criterion | Weight | Candidate A: Show The Board, Not The Pitch | Candidate B: Built By Five People, For Five People |
|---|---|---|---|
| Usability | 30% | 5 — the product board itself demonstrates usability before signup | 3 — usability is asserted narratively, not demonstrated |
| Information Architecture | 25% | 4 — proof-then-CTA is a clear, single-path structure | 3 — story-then-board-then-CTA is a slightly longer path to the same action |
| Trust | 20% | 5 — directly matches Discovery's named first-seconds trust signal | 3 — matches tone, not the specific named trust trigger |
| Conversion | 15% | 4 — CTA sits directly beside the proof | 3 — CTA follows the story, one more step removed from proof |
| Branding | 10% | 4 — direct, not corporate, shown structurally | 5 — direct, not corporate, stated in the founder's own voice |
| **Weighted Sum** | | **4.55** — (5×30 + 4×25 + 5×20 + 4×15 + 4×10) / 100 = (150+100+100+60+40)/100 | **3.20** — (3×30 + 3×25 + 3×20 + 3×15 + 5×10) / 100 = (90+75+60+45+50)/100 |

Recommendation: Candidate A, because it has both the highest weighted sum and no decisive qualitative problem — its one dependency (a real, presentable product screenshot) is a production/scheduling note, not a flaw in the concept.

## Selected Concept

Candidate A — Show The Board, Not The Pitch. Selected because it scores highest on the SaaS profile (4.55, driven by Usability at 30% and Trust at 20%, where it scored 5/5 on both) and because the Critical Review Notes found no perspective where it was decisively weaker than Candidate B; its only real dependency — a clean, real product screenshot from the client — is a scheduling item, not a reason to select the alternative. Candidate B (Built By Five People, For Five People, 3.20) is not selected: it matches the client's stated tone but not Discovery's specific named trust trigger, which the review found to be the more load-bearing signal for this buyer.
