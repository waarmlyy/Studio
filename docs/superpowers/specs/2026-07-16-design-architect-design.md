# Design Architect — Design Spec (future Module 4, after a deferred roadmap renumbering — see §2)

Status: draft, pending user review
Date: 2026-07-16
Scope: full design for a new module that sits between the current Module 3 (Art Director / UX
Architect / Visual Director / Production Planner, frozen `v0.3.0`) and the current Module 4
(Frontend Engineer, implemented, PR #2 open, not yet merged). This document does not modify
Module 1, Module 2, Module 3, the current Module 4 implementation, `ROADMAP.md`'s numbering, or any
code, validator, or test. It is a documentation-only architecture spec (§2, §22).
Depends on: Module 3, frozen at `v0.3.0`. Reads Module 3's output; does not modify it.
Companions:
[2026-07-15-module-4-design.md](./2026-07-15-module-4-design.md) — the closest structural
precedent, reused throughout rather than re-derived (pipeline shape, subagent-vs-reasoning-stage
split, terminal-status enum pattern, contract-addition pattern);
[2026-07-13-module-3-design.md](./2026-07-13-module-3-design.md) — the module whose output this
spec's Setup/Direction Generation stages consume;
[PROJECT_WORKSPACE_CONTRACT.md](../../PROJECT_WORKSPACE_CONTRACT.md);
[DECISIONS.md](../../DECISIONS.md) ADR-010, ADR-013, ADR-016.

## 1. Purpose & Scope

Take the creative intent Module 3 establishes (mood, rhythm, visual metaphor, high-level visual
system, business/UX structure, the `## Production Brief`) and, through a sequence of explicit
reasoning stages, produce a complete, unambiguous, implementation-ready **Implementation
Specification** — such that Module 4 (Frontend Engineer) never has to invent a design decision of
its own.

Module 3 answers *"what experience should we create?"* This module answers *"exactly how should
that experience be designed?"* Module 4 answers *"build exactly what was specified."* No
responsibility overlaps between the three.

**This module becomes the single owner of every design-*realization* decision in the Studio** — not
the creative-intent decisions §3 leaves entirely with Module 3 (mood, palette direction, visual
metaphor), but everything that turns that intent into something buildable: design tokens, component
strategy and selection, motion system, interaction patterns, layout system, responsive behavior,
visual hierarchy, spacing system, typography system, iconography strategy, imagery strategy,
accessibility design decisions, conversion-oriented UX decisions, and implementation constraints for
the frontend. Module 4 never invents any of these. Any future design-realization capability — new
component ecosystems, motion libraries, platforms, interaction patterns, AI-assisted design
generation, additional visual tooling — is integrated here, not inside Module 4 (§21). This is a
deliberate long-term architectural stance, not a scope statement specific to v1.

**Trigger for this design:** ADR-016 confirmed, from three independent real-project occurrences,
that Module 3's completion criteria do not guarantee an implementation-ready blueprint —
component choice, individual UX decisions, design tokens, motion, and other implementation-critical
details are routinely left unresolved. ADR-016 deliberately did not choose a fix and named the next
step as "a design spec... which is where a specific solution gets chosen." This document is that
design spec (§18).

**In scope for v1** (both the architecture and its v1 execution — see §22 for the current/target
distinction elsewhere in this document):
- Generating multiple, strategically distinct creative directions from Module 3's output, each with
  structured reasoning, evidence-backed references, and honest tradeoffs (§7).
- A hard user-approval gate: no implementation-specification work begins before the user selects one
  direction (§8).
- Producing a complete, deterministic Implementation Specification from the selected direction —
  design tokens, typography, color, component decisions, motion specification, interaction
  specification, layout rules, responsive rules, accessibility targets, conversion rationale,
  block-by-block implementation notes, asset requirements, and explicit Design Constraints (§9).
- An independent Design QA Gate reviewing that specification for both structural completeness and
  design quality before it is considered approved (§13).
- A bounded correction loop when QA finds issues, with an honest escalation path when it doesn't
  converge (§14).

**Out of scope for v1** (§21 has the full list with reasoning):
- Any platform other than landing pages, marketing websites, and multi-page websites.
- Any component-library provider other than shadcn/ui and custom Tailwind + Framer Motion code as
  the *executable* resolution (other providers may be *recommended* in the specification, but never
  resolved as executable — §10).
- Persisting the unselected creative directions.
- Actually connecting this module's output to Module 4's input, or changing Module 4 in any way.
- The ROADMAP renumbering this module's placement implies (§2).

## 2. Module Shape, Naming & Placement

**Working name for this document:** Design Architect. **Roadmap placement:** the user's explicit,
strong preference is for this module to become the new Module 4 — inserted between the current
Module 3 and the current Module 4 (Frontend Engineer) — with the current Module 4 shifting to
Module 5 and the current Module 5 (Studio Brain Learning Loop) shifting to Module 6. The stated
principle: *module numbers should represent execution order, not implementation history* — an
irregular "Module 3.5" would carry indefinite naming debt for a one-time migration cost avoided.

**This renumbering is explicitly deferred**, not performed by this spec (§21). The current Module 4
is mid-review in an open, unmerged PR (#2); editing `ROADMAP.md`, `PROJECT_STATUS.md`,
`DECISIONS.md`, or any reference inside that PR's branch while it is under review would violate the
scope freeze already placed on that work. Until the renumbering migration happens as its own later
task, this module is referred to throughout as **"Design Architect (future Module 4 after roadmap
migration)."** Module 1, Module 2, and Module 3's own names and numbers are unaffected by this
migration.

**Invocation model — a deliberate hybrid**, distinct from both existing precedents in the project:
- Not Module 3's shape (new reference files inside the same `studio-orchestrator` skill/file).
- Not Module 2/4's shape (a fully standalone skill, invoked as a separate, later session).
- Instead: **its own standalone skill** — own `SKILL.md`, own `references/`, own tests, own
  versioning, own completion criteria — **auto-invoked by `studio-orchestrator`'s Sequencing**
  immediately after Production Planner completes and `## Production Brief` is written. From the
  user's perspective, the Studio session continues uninterrupted; internally, the module boundary,
  independent testability, and independent evolution are fully preserved.
- This auto-chaining is scoped to Module 3 → Design Architect **only**. The transition from Design
  Architect to Module 4 remains a separate, manual invocation — exactly as Module 4 works today.
  Connecting the two automatically is explicitly deferred to a future design, after the current
  Module 4 is merged and stable (§21).

Because the same conversation continues without a session break, Design Architect's reasoning
stages have access to the full in-context reasoning trail behind all four Module 3 modes' output —
not only the terse summary bullets `concept.md` persists for UX Architect and Visual Director
specifically (per ADR-016 observation 5, those bullets are "one summary statement, not an enumerated
decision log"). This is a load-bearing
assumption of the current design and is stated explicitly, not left implicit (§22): if this module
is ever invoked in a fresh session with no prior conversation context, it degrades to reading only
the persisted `concept.md` summary — the same limitation Module 4 already has and documents when
reading Module 3's output today. No change is proposed to Module 3's Output sections to compensate
for that degraded case in v1, consistent with keeping Module 3 completely frozen (§20).

## 3. Relationship to Module 3

Module 3 remains completely frozen. Design Architect consumes Module 3's output — Art Director's
Artistic Direction, Visual Director's Visual System, UX Architect's UX Structure, Production
Planner's Production Brief — strictly as read-only creative-intent constraints. It never modifies
`concept.md`, never overrides a decision Module 3 already made, and never asks Module 3 to change
anything about how it works. Where Module 3 says *"premium minimalism, calm rhythm, soft rounded
language, deep green palette,"* Design Architect is the one that decides which specific components,
exact spacing values, exact border radii, animation timing, motion choreography, interaction
patterns, implementation-level tokens, responsive behavior, and per-section implementation notes
realize that intent. It goes several levels deeper than Module 3 was ever designed to go, and this
is why Module 3's real-usage gap (ADR-016) exists — not because Module 3 is broken, but because a
step of this depth never previously existed in the pipeline.

## 4. Relationship to Module 4 (Frontend Engineer) — Current vs. Target

**Current behavior (unchanged by this spec):** Module 4 is invoked separately from Module 3, reads
`concept.md`'s `## Artistic Direction`, `## UX Structure`, `## Visual System`, and `## Production
Brief` directly, and its own Blueprint Gate independently judges whether that content is
implementation-ready. Nothing about this changes as a result of this design. Design Architect's
output is not yet consumed by anything.

**Target architecture (explicitly not built by this spec):** once the current Module 4 is merged
and stable, a follow-up design should make Module 4 consume Design Architect's
`implementation-specification.md` as its primary input — at which point Module 4 should never need
to consult `concept.md` or reconstruct design intent from prior reasoning, and its own Blueprint
Gate's ambiguity-detection role substantially narrows (an approved Implementation Specification
should not itself be ambiguous). This target is recorded here so this document's own contracts are
designed with that future connection in mind, not because this spec performs the connection.

**Out of scope, explicitly:** any change to `agents/frontend-implementer.md`, any Module 4 reference
file, `skills/frontend-engineer/SKILL.md`, or Module 4's Bash allowlist / mandatory output stack.
Module 4's Component Resolver-equivalent behavior today is "shadcn/ui, unconditionally" — this spec
does not touch that.

## 5. Pipeline — Six Stages (five reference files — §23 explains why)

Mirrors Module 4's own proven shape (Setup → Gate → Generation → Review → Handoff), adapted for
design reasoning instead of code generation. "Six stages" counts pipeline steps; User Selection is a
human decision point embedded in Direction Generation's own flow rather than a separate
implementation file (§23) — the same treatment Module 1's Decision Framework gate already receives:

| # | Stage | Type | Writes `implementation-specification.md`? |
|---|-------|------|------------------------------------------------|
| 1 | Setup / Preconditions | reasoning (not purely mechanical — see below) | Decides only; on rejection, Handoff writes `Insufficient input` |
| 2 | Direction Generation | reasoning | No |
| 3 | User Selection | human gate, part of Direction Generation's own flow | No |
| 4 | Implementation Specification Generation | reasoning + persistence | **Yes** — writes the full draft (provisional Status) that Stage 5 reads from disk |
| 5 | Design QA Gate | reasoning, read-only | No — reads the draft Stage 4 wrote; never writes |
| 6 | Handoff | reasoning + persistence | Finalizes only: the terminal Status, `## QA History`, and (on escalation) the correction package — never regenerates specification content itself |

**One deliberate departure from Module 4's exact shape:** Module 4's Setup stage is purely
mechanical (does `## Production Brief` exist, yes/no), with judgment about implementation-readiness
handled entirely by the separate Blueprint Gate stage. Here, Setup / Preconditions combines both:
it is not just checking that the four Module 3 sections exist, but reasoning about whether *enough*
information exists across them to produce a high-quality set of creative directions. This is a
one-stage simplification relative to Module 4's two-stage split, made deliberately rather than by
oversight — see §6 for why it still cannot fail silently.

**Every stage has exactly one responsibility.** Most also produce exactly one artifact (Direction
Generation: the direction set; Spec Generation: the written draft, §9; Handoff: the terminal file,
§15) — the two exceptions are User Selection, a human decision with no artifact of its own, and
Design QA Gate, which produces findings consumed in-context by the next stage rather than a written
artifact. No stage performs part of another stage's work regardless — Direction Generation never
produces implementation detail, Spec Generation never revisits creative direction, and Design QA
Gate never generates new design ideas of its own (§13). This separation is what keeps every stage
independently testable and reviewable.

## 6. Stage 1: Setup / Preconditions

Determines whether Module 3's output contains enough information to produce a high-quality set of
creative directions — not merely whether the four sections exist structurally.

**If it fails, it must never stop silently.** It writes a structured rejection report (`Insufficient
input — returned to Module 3`, §16) stating, for every gap found:
- what information is missing
- why it is required for this module's work specifically
- which downstream stage depends on it
- how the user (or Module 3) can resolve it

This mirrors Module 4's Blueprint Gate rejection-report requirement (design spec §5.1) more than
Module 4's own mechanical Setup — a deliberate consequence of §5's departure.

## 7. Stage 2: Direction Generation

The creative heart of the pipeline. Generates a small number (target: 4–6, not fixed) of
strategically distinct directions from Module 3's constraints — quality of alternatives matters more
than quantity. Directions must never differ only by color, typography, or decorative skin; each
must represent a genuinely different product strategy (e.g. Premium Editorial, Trust-focused
Corporate, Conversion-first SaaS, Luxury Minimal, Emotional Storytelling, Interactive Experience —
illustrative, not a fixed taxonomy). If a business genuinely supports only three meaningfully
distinct strategies, three well-argued directions are correct; padding to a target count with
near-duplicates is a defect, not thoroughness.

**Every direction is a defensible argument, not a description.** For each direction the stage states
its design philosophy, target audience, emotional impression, visual language, art direction, color
strategy, typography strategy, layout philosophy, component philosophy, motion philosophy, UX
principles, conversion strengths, weaknesses/tradeoffs, suggested imagery/illustration/iconography
style, suggested component libraries, suggested animation style, and real-world references — and
must answer: why this direction, why for this audience, why better than the obvious alternative,
what business problem it solves, and what risk it introduces. Every direction must also explicitly
state how it builds trust, reduces friction, guides attention, and supports conversion — an
aesthetically strong direction with no conversion rationale never receives the top recommendation.

**Evidence hierarchy, fixed priority order, never reordered:**
1. **Real-world references** (primary source) — real websites, sections, interactions, animations,
   typography, palettes, and component libraries that actually exist, found via direct web search
   (mechanism below). For every reference: what exactly is being referenced, why it works, what principle is
   being borrowed, and what should explicitly *not* be copied. The goal is evidence for a design
   decision and learning a principle, not a moodboard of beautiful websites.
2. **Component ecosystem recommendations** — tiered as **mandatory** (what Module 4 can actually
   build today — shadcn/ui), **preferred** (what would be ideal if available — e.g. 21st.dev), and
   **optional** (nice-to-have if available — e.g. Magic UI, Aceternity UI, Origin UI). Every
   recommendation states why it fits, why an alternative is worse, expected UX/conversion impact,
   and implementation complexity. See §10 for how this tiering becomes a concrete resolution later.
3. **AI-generated moodboards** — optional, atmosphere/color/lighting/composition only, never a
   substitute for 1 or 2.

Every citation distinguishes **verified external evidence** from **internal design knowledge** —
`(verified: <source>)` vs. `(internal knowledge, unverified)`. This is a **new source-attribution
convention specific to this module**, not a reuse of Module 3's existing per-decision Brain-citation
convention (`(per DNA-###)` / `(per P-###)` / `(per [[pattern-slug]])` / explicit project-context,
`ARCHITECTURE.md`) — that convention answers "which internal Studio Brain note grounds this
decision," a question this module doesn't ask, since it doesn't consult Design DNA or Principles
directly (§20). It is also explicitly **not** a revival of the "DNA-grounded / Principle-only /
Unbacked judgment" confidence tiering Module 3's own design deliberately rejected
(`ARCHITECTURE.md`: "No separate confidence taxonomy — one citation convention") — that rejected
tiering ranked internal reasoning *confidence*; this convention marks external-evidence *presence*,
a different axis this module needs precisely because, unlike Module 3, it has real web-search access
to verify against. If an external source is unavailable in a given session, the stage continues on
internal knowledge and says so — it never silently claims verification it didn't perform.

**Proactive interaction ideas are generated even when not requested** — one of this stage's
highest-value capabilities. Every idea (e.g. a before/after scroll transformation, a product-reveal
interaction, a storytelling section, premium hover interactions) states: why it improves UX, why it
fits this business, expected conversion impact, implementation complexity, maintenance complexity,
performance impact, accessibility considerations, and a recommendation level (Recommended / Optional
/ Experimental).

**Originality principle:** the stage synthesizes ideas rather than imitating them. Real-world
references inspire the solution; they never define it. The goal is something recognizably original
while remaining grounded in proven, evidence-backed patterns.

**Mechanism:** no dedicated subagent. Reference discovery is part of design reasoning itself, not a
mechanical preprocessing step — splitting it into a subagent would lose the business/audience
context already live in the conversation and would reopen the still-unresolved
"subagent-Orchestrator reintegration" architectural risk (`PROJECT_STATUS.md`) for no benefit. This
stage calls `WebSearch`/`WebFetch` directly, and any live component-registry MCP tools available in
a given session, as ordinary reasoning-stage tool use.

## 8. Stage 3: User Selection

A hard architectural boundary, not a formality. Everything before this stage explores possibilities;
everything after it commits to a single implementation path. No implementation-specification work —
not even preliminary — begins before the user explicitly selects one direction. The selected
direction is then frozen: the Design QA Gate's correction loop (§14) may refine the specification
that realizes it, but never reopens or re-litigates which direction was chosen.

**If the user finds none of the proposed directions acceptable**, this is not a failure requiring a
terminal outcome (§16) — nothing has gone wrong, the user simply hasn't decided yet. Direction
Generation (§7) may be re-invoked, incorporating explicit feedback about what was wrong with the
prior set, bounded to one regeneration round to avoid an unbounded loop. If the user still selects
nothing after that, the module stops and waits for explicit guidance rather than forcing a choice or
looping indefinitely — this is a legitimate paused state, distinct from any of the three terminal
statuses.

## 9. Stage 4: Implementation Specification Generation

Transforms the selected direction into a complete, deterministic specification, and **writes it to
`implementation-specification.md` as a full draft** (§17) — with a provisional `Status` value, not
yet the terminal enum (§16) — so that Design QA Gate (§13) always reviews the exact artifact on
disk, never an in-memory version. This is the stage's second output alongside the draft's content
itself; Handoff (§15) never regenerates this content, only finalizes the file's terminal state on
top of what this stage already wrote.

**The specification must be deterministic**: every section states a concrete decision, not a recommendation, wherever
that is possible. If a reader can identify multiple still-valid options for the same decision (which
spacing scale, which animation timing, which border radius, which typography size, which component
variant), the specification is incomplete — that is a real Design QA Gate finding (§13), not
acceptable ambiguity for Module 4 to resolve.

Sections (each an implementation of the ownership list in §1, now with concrete values rather than
philosophy):

- **Design Tokens** — every token carries both a semantic role and an implementation value (e.g.
  "Primary Brand Color: #1F6B4D," never a bare hex value alone) — keeps the specification portable
  across future design systems, not tied to one token format.
- **Typography System** — concrete type scale, line-height/weight usage rules, within what the
  mandatory Next.js/Tailwind stack can actually render.
- **Color System** — palette plus explicit application rules (what never mixes, which pairs must
  hold contrast).
- **Component Decisions** — resolved through the Component Resolver (§10); each decision states its
  purpose, its executable implementation, the reason it was chosen, rejected alternatives when
  relevant, and — for every interactive component or token — its state variants (hover, focus,
  active, disabled, error), not only its base/default value. An architectural record, not a bare
  component list.
- **Motion Specification** — one of the largest sections by design (§11); a coherent motion language
  across the whole product, not decoration bolted onto individual elements.
- **Interaction Specification** — complete interaction flows (button flow, form submission flow,
  validation flow, navigation flow, accordion behavior, modal lifecycle, error recovery, success
  confirmation), not only isolated per-element states.
- **Layout Rules** — grid, section rhythm, vertical spacing between blocks.
- **Responsive Rules** — an explicit adaptation strategy per block (stack / collapse / hide /
  transform / replace-interaction / priority-changes / content-reduction), not only breakpoint
  values.
- **Accessibility decisions** — explicit targets: WCAG level, minimum contrast ratio, keyboard
  navigation, focus order, screen-reader expectations, reduced-motion policy. A first-class design
  decision, not a post-processing step.
- **Conversion-oriented UX decisions** — every major decision states why it improves conversion; a
  decision with no business justification is not considered complete.
- **Block-by-block implementation notes** — one per section of the Production Brief.
- **Content & Microcopy Specification** — every user-visible string Module 4 would otherwise have to
  invent: button labels, form-field labels, validation/error messages, empty states, loading states,
  success confirmations. Distinguished from Module 3's own body copy (headlines, section copy —
  Module 3's/`Open dependencies`' responsibility, carried forward, never rewritten here): this
  section owns exactly the interface-level strings a UX/interaction decision creates but Module 3
  never had reason to write, because they didn't exist until an interaction pattern was specified.
- **Asset requirements** — tied to Module 3's `Open dependencies`, further distinguished as
  Required / Optional / Decorative / Generated / Client-provided.
- **Design Constraints** — an explicit list of what must not happen during implementation (do not
  introduce additional colors, do not invent animations, do not replace component decisions, do not
  simplify layouts, do not remove interaction states, do not reinterpret typography, do not
  substitute assets without explicit justification, **do not invent user-visible copy of any kind**).
  This is the formal contract boundary with Module 4, symmetric to Module 4's own
  `frontend-implementer.md` "never invent" constraints, stated from Design Architect's side of that
  boundary.

## 10. Component Resolver

A deterministic table, not a free LLM choice — extensible by design, conservative in execution,
following one general principle applied everywhere in this module (§12, §21): **generic
architecture, executable v1, evidence-driven expansion.**

| Tier | Providers (v1) | Status |
|---|---|---|
| Mandatory | shadcn/ui, falling back to custom Tailwind + Framer Motion when no suitable shadcn component exists | Executable — matches exactly what Module 4 can install and build today |
| Preferred | 21st.dev | Recorded as a recommendation only |
| Optional | Magic UI, Aceternity UI, Origin UI | Recorded as a recommendation only |

Every Component Decision in the specification carries two distinct fields: **Ideal source** (what
the resolver would choose without v1's execution constraint) and **Executable resolution** (what
Module 4 will actually build, always resolved to the Mandatory tier in v1). This separation is what
lets the design language evolve independently of Module 4's current capabilities — a future
provider becomes executable by widening the Mandatory tier, not by redesigning the specification
format. Preferred/Optional providers are never resolved as executable until Module 4 itself gains
the ability to install and validate them through real live execution (ADR-010) — this spec does not
grant that ability.

## 11. Motion System

Elevated to the same importance as Typography or Layout, not treated as decoration. The
Implementation Specification's Motion Specification section defines, per direction and then made
concrete: page transition philosophy, section entrance rules, scroll interaction rules, hover
interaction rules, micro-interaction rules, loading transitions, success/error feedback, modal
behavior, drawer behavior, and reduced-motion strategy — plus, at the concrete level, exact
timing/easing/duration/trigger per interaction type. Motion should read as one coherent design
language across the entire product, traceable back to the selected direction's Motion Philosophy,
not an arbitrary collection of individually-nice animations.

## 12. Platform Resolver

Same principle as the Component Resolver (§10): the data model is platform-neutral from the start (a
`Platform:` field exists in the specification header from v1), but v1 only defines and validates
rules for platforms that have a real, executable implementation today.

**v1 supported targets:** landing pages, marketing websites, multi-page websites — the only products
Module 4 can currently generate, build, and validate through real live validation.

**Future, not built now:** dashboards, SaaS applications, internal tools, mobile applications,
desktop applications. Their implementation rules, component taxonomies, motion rules, QA criteria,
and validation logic do not exist until there is a real implementation capable of generating and
validating them — the architecture must not define behavior it cannot execute and verify (§21).

**Honest limit of "generic":** the `Platform:` field and the rule-addition model are additive, but
§9's specification *schema itself* is shaped by v1's web scope — breakpoints, hover states, and
scroll interactions assume a pointer-and-viewport model that doesn't transfer cleanly to touch-only
or non-visual targets. A future non-web platform may require additive *schema* extension (new
sections, not just new rule values), not purely new rows in an existing table — "generic
architecture" describes the resolver pattern, not a claim that zero schema work will ever be needed.

## 13. Stage 5: Design QA Gate

An independent reasoning stage that reads the draft **Implementation Specification Generation (§9)
already wrote to disk**, never from conversation memory — the same discipline this project already
applies elsewhere (Module 3's discrete-per-mode-write requirement exists for the identical reason).
Design QA Gate itself never writes; every correction cycle re-reads whatever Stage 4 most recently
wrote (§14).

**Two distinct check categories, never conflated:**

**Objective validation** (structural presence and shape checks; "determinism" and "completeness"
below are reasoning judgments about the content, not mechanical checks — labeled honestly rather
than as guaranteed, the same humility Module 4's own Blueprint Gate applies to itself): implementation
completeness, determinism (§9's "no valid alternative should remain" rule), internal consistency,
Design Constraints compliance, Component Resolver compliance, accessibility targets present,
responsive rules present, token consistency (including state variants — hover/focus/active/disabled/
error — for every interactive token and component, not only base values), motion consistency,
Content & Microcopy Specification present and covering every user-visible string named in the
Interaction Specification's flows (§9).

**Design quality validation** (requires reasoning, always includes written justification, never a
bare pass/fail): originality, conversion quality, visual hierarchy, trust-building, clarity,
cognitive load, perceived quality, balance between creativity and usability.

**Design QA Gate never generates new design ideas.** Its responsibility is exclusively to verify the
quality of the already-chosen Implementation Specification and request targeted corrections.
Creative exploration belongs exclusively to Direction Generation (§7); implementation detail belongs
exclusively to Spec Generation (§9); QA belongs exclusively to validation. This separation is a
hard rule, not a style preference (§5).

**Every finding is standardized:** Severity, Category, Affected section, Explanation, Why it
matters, Suggested correction — the same shape this project's own code-review process already uses,
applied to design specifications instead of code.

**Approved means:** implementation-ready, deterministic, and QA-verified against this stage's own
checklist above. This is the literal contract this module makes with Module 4 (§4, §16) — but it is
a v1 architectural goal asserted by this module's own self-review, not yet an end-to-end-proven
guarantee, since nothing today actually hands the output to Module 4 (§4, §22 Known Limitation).

## 14. Bounded Correction Loop

- On a QA failure, control returns **only** to Implementation Specification Generation (§9) — never
  to Direction Generation (the selected direction is frozen, §8) and never to Setup.
- A correction pass re-writes the same `implementation-specification.md` draft **in place** (§9) —
  it is not a new file and not a new draft from scratch. Design QA Gate then re-reads that same file
  from disk again (§13), the same discipline as the first pass.
- A correction pass may modify **only** what the QA Gate's findings explicitly named. It must not
  opportunistically redesign unrelated parts of the specification — every unrequested change is a
  new opportunity to introduce a fresh inconsistency.
- Maximum two correction attempts.
- If the Gate still fails after two attempts, the module escalates rather than retrying indefinitely
  or silently accepting a failing specification (§16).
- `QA exhausted` does not imply the specification is wrong. It means only that the module could not
  produce a specification satisfying its own quality criteria within the allowed correction budget —
  the remaining issue may be conflicting business constraints, ambiguous creative intent, a
  limitation of the reasoning process, or a genuine judgment call requiring a human decision. The
  escalation package always includes the final specification, the QA findings, both correction
  attempts, and a concise explanation of why automatic convergence was not achieved — enough for the
  user to make an informed decision, not merely a failure status.

## 15. Stage 6: Handoff

The stage that finalizes `implementation-specification.md` into one of the three terminal outcomes
(§16). Handoff never regenerates specification content — Stage 4 already wrote the full draft (§9)
that Design QA Gate reviewed (§13); Handoff's own writes are limited to setting the terminal
`Status` value, finalizing `## QA History` with every correction iteration's record, and — on
`Insufficient input` (no draft ever existed, since Setup rejected before Stage 4 ran) — writing that
rejection report directly. Reasoning and persistence stay separated by *responsibility* (content
generation is Stage 4's job, never Handoff's) rather than by which stage touches the file first.

## 16. Terminal Outcomes — Status Enum & Ownership

A closed three-value enum, mirroring Module 4's proven pattern (design spec §8):

| Status | Owner | When |
|---|---|---|
| `Insufficient input — returned to Module 3` | Setup / Preconditions (via Handoff) | Module 3's output lacks enough information to produce quality directions (§6) |
| `QA exhausted — escalated to user` | Handoff, after the second failed correction attempt | Correction budget exhausted without convergence (§14) |
| `Approved — Implementation Specification delivered` | Handoff, after a passing Design QA Gate | Specification is complete, deterministic, and ready for Module 4 |

`QA exhausted` is deliberately **not** automatically routed back to Module 3 — unlike Setup's
rejection, where the gap is provably in the input, a QA-exhausted specification's root cause may lie
anywhere in this module's own reasoning, and only the user is positioned to decide how to proceed
(regenerate, hand-correct, or accept with reservations).

## 17. `implementation-specification.md` Contract

**Persistence principle:** the persisted document represents the current approved (or escalated)
implementation contract — never a history of the design process. History belongs only where it has
practical downstream value. Between Stage 4's draft write and Handoff's finalization (§5, §9, §15),
the file briefly carries a provisional `Status` distinct from the three terminal values (§16) — any
consumer reading it mid-pipeline (there should be none in normal operation) must treat a provisional
`Status` as not-yet-authoritative.

**Location:** `project-workspace/<slug>/implementation-specification.md`, a standalone artifact,
sibling to `concept.md`/`brief.md` (and, once Module 4 is merged, `implementation-report.md`) — not
new sections inside `concept.md`. `concept.md` remains Module 3's own output; this new file becomes
the contract between Design Architect and Module 4. Keeping them separate keeps ownership
unambiguous and prevents either document from becoming overloaded.

**Self-describing header**, present regardless of outcome: Status, Generated by, Generated at,
Version, Blueprint source, Selected direction — every specification is independently understandable
without external context.

**`## QA History`**, structured per iteration: Iteration number, Findings, Corrections requested,
Corrections applied, Result — preserves traceability (including for a first-pass `Approved` outcome,
which still records what was checked) without turning the document into a design-process narrative.

**New `PROJECT_WORKSPACE_CONTRACT.md` section** (deferred to implementation, described here as the
target shape): a `## Implementation Specification` file-level rules entry mirroring the shape Module
4 design spec §8 proposes for `## Implementation Report` — owner, path, consumers, required-yes,
expected format keyed to the three-value Status enum, and validation rules. That shape currently
exists only on the unmerged `module-4-frontend-engineer` branch (PR #2), not yet on `master` — this
spec follows its *pattern*, not an already-shipped contract entry.

**Validator responsibility is strictly structural, never a quality judgment** — deferred to
implementation, but the boundary is part of this contract: a future
`scripts/validate_implementation_specification.py` may verify that a Motion Specification section
exists, that every Component Decision carries both `Ideal source` and `Executable resolution` (and a
labeled state-variant entry for hover/focus/active/disabled/error where applicable, §9), that every
major Production Brief block has a corresponding implementation section, that a Content & Microcopy
Specification section exists (§9), that Design Constraints is present, that every required Design
Token category exists, and that every responsive breakpoint has stated rules. It must never judge
whether the motion feels elegant or the
accessibility strategy is good enough — that judgment belongs exclusively to Design QA Gate (§13).
Keeping this separation explicit at the contract level, not just the reasoning-stage level, is what
keeps the eventual validator and the eventual QA Gate independently testable.

**Not persisted in v1:** the unselected creative directions from Direction Generation (§7). They
have no downstream consumer today; persisting them would be speculative infrastructure. Reserved,
explicitly documented extension point: *future versions may optionally persist exploration
artifacts once a downstream consumer exists (for example, a Learning Module or Design Knowledge
Base).*

## 18. Relationship to ADR-016

ADR-016's own Decision named "a design spec... which is where a specific solution gets chosen" as
its necessary next step, without deciding what that solution should be. This module is one solution
within that open option space — worth stating precisely rather than overclaiming: ADR-016's own
"Scope of impact" section enumerated only Module-3-internal candidates (`ux-architect.md`,
`visual-director.md`, `production-planner.md`, the contract's four Module 3 validation rules,
`critical-reviewer.md`); this module sits outside that enumerated surface, as an external gating
layer rather than a Module-3-internal fix. It does not modify Module 3, and it does not adopt or
reject ADR-016's "Interpretation" hypothesis about Module 3's own root cause — ADR-016's own "Future
implications" asked a future design spec to "validate or revise" that hypothesis, which this spec
declines to do, since it addresses the same real-usage gap by adding a layer that cannot be skipped
rather than by evaluating Module 3's own root cause. It does not foreclose a future, separate fix
inside Module 3 itself if one is ever separately authorized (ADR-016's own Scope of Impact already
reserves that possibility).

## 19. Testing & Validation Strategy

Mirrors Module 4's own three-level pyramid (design spec §11), deferred to the implementation plan
but described here as the target shape:

- **Level 1 — Structural validation.** `implementation-specification.md` section presence, Status
  enum-membership, and the structural checks named in §17 (dual-field Component Decisions, Motion
  Decision completeness, block coverage, Design Constraints presence).
- **Level 2 — Deterministic fixtures.** At minimum: a complete, high-quality Module 3 output
  exercising the full happy path through to `Approved` (Module 4's existing `complete-blueprint.md`
  fixture may be reusable here — an implementation-plan decision, not decided by this spec); a
  deliberately insufficient Module 3 output exercising Setup / Preconditions' rejection path.
- **Level 3 — Live smoke test** (`claude --plugin-dir`, ADR-010). A real dispatch exercising Direction
  Generation's actual web-search-backed reasoning and the full pipeline through to a written
  `implementation-specification.md`. The bounded correction loop's actual behavior (a real QA
  finding, a real targeted correction, a real re-check) is expected to be discovered and confirmed
  through this kind of real live testing rather than engineered deterministically in advance — the
  same pattern that surfaced Module 4's own most significant real defects (its design spec §11,
  its implementation plan's own live-validation task).
- **Optional v1 proxy check for the "no invention needed" claim** (§22 Known Limitation): since
  actually connecting to Module 4 is out of scope, a weaker but real proxy is available today — feed
  a produced `implementation-specification.md` to the *current* Module 4's Blueprint Gate in a
  read-only trial and observe whether it still flags residual ambiguity. A clean pass is evidence,
  not proof (Blueprint Gate reviews `concept.md`'s shape, not this file's actual contract); a flagged
  gap is a real, actionable finding. Not required for v1 completion — recommended before the future
  Module 4 integration is designed.

## 20. Relationship to Module 1-3 & Governance

Design Architect does not change the responsibilities or decision logic of Module 1, Module 2, or
Module 3's own reference files or reasoning stages — but it may require, and does require, one
targeted documentation update where the orchestration flow itself changes. **One honest exception,
stated plainly rather than glossed over:** the auto-invocation this design requires (§2, §23) is a
narrow edit to `studio-orchestrator/SKILL.md`'s `## Ending Module 3` section — the same file Module
1 originated and Module 3 already extended once, and the same *class* of edit Module 3's own
precedent used (below): its existing text ("present `## Production Brief` and state Module 4 isn't
available yet, full stop") stops describing actual behavior once Production Planner's completion
auto-continues into Design Architect, so it is brought up to date rather than left stale beside new,
contradictory text. This is a real edit to a Module 1-hosted file, not "no change" — but it changes
what the orchestration *documentation says happens next*, never what any existing mode itself
decides or produces.

- `docs/PROJECT_WORKSPACE_CONTRACT.md` gains one new file-level rule (§17) for a new file type — no
  change to how `brief.md`/`concept.md` are read or written by any earlier module.
- Studio Brain is not touched — Design Architect does not consult Design DNA or Principles directly;
  Module 3 already did that reasoning, and this module's job is to go deeper on implementation
  detail, not to re-derive creative judgment independently.
- **Why this SKILL.md edit still does not require a new ADR — and why that is a different reason
  than Module 3's own precedent for editing the same file:** Module 3's design spec (§11) edited
  this same file's Sequencing and was ruled "purely additive evolution, no ADR" specifically because
  that growth was *pre-planned* — the original architecture spec's diagram and `ROADMAP.md` already
  described exactly that shape before Module 1 was even implemented. That specific justification
  does **not** apply here: nothing in the original architecture spec or `ROADMAP.md` pre-planned a
  design-specification layer between Module 3 and Module 4. This edit exists because of real-usage
  friction, not pre-approved growth. The correct justification is different but still sufficient: it
  is precisely the kind of real, reproducible, evidence-driven change ADR-013 exists to gate — and
  that evidence bar is already met by **ADR-016 itself** (three independent real-project
  occurrences, already documented). No separate new ADR is filed because ADR-016 already is the
  qualifying evidence-driven decision this design spec acts on (§18), not because the SKILL.md edit
  is behavior-neutral. What the edit does *not* do — consistent with Module 3's own precedent, which
  made the identical kind of narrow completing-edit to a stale post-completion sentence rather than
  a pure append — is alter any existing mode's own text, reasoning, or output requirements; it only
  updates the orchestration note describing what happens right after Production Planner completes.
- Standard feature-branch → PR → merge workflow (ADR-009) applies to this module's implementation —
  Module 3's direct-to-`master` history remains a one-off exception, not a precedent this module
  extends.

## 21. Out of Scope for v1

Explicitly deferred — not because any of these are unimportant, but because none is needed for a
working first version, and building them speculatively would violate the "generic architecture,
executable v1, evidence-driven expansion" principle applied throughout this document (§10, §12):

- **Any platform beyond landing pages, marketing websites, and multi-page websites** (§12) —
  dashboards, SaaS applications, internal tools, mobile, and desktop are future work once a real
  implementation exists to generate and validate them.
- **Any component-library provider beyond shadcn/ui and custom Tailwind + Framer Motion as the
  executable resolution** (§10) — 21st.dev, Magic UI, Aceternity UI, and Origin UI are recorded as
  recommendations, never resolved as executable, until Module 4 itself gains that capability.
- **Persisting unselected creative directions** (§17) — reserved extension point, not built.
- **Connecting this module's output to Module 4's input** (§4) — Module 4 remains unchanged, reads
  `concept.md` as it does today; the connection is a separate future design, after the current
  Module 4 (PR #2) is merged and stable.
- **The ROADMAP renumbering** this module's placement implies (§2) — a dedicated migration task
  after the current Module 4 is merged, touching `ROADMAP.md`, `PROJECT_STATUS.md`, `DECISIONS.md`,
  and any other reference to the current module numbering.
- **Any dedicated subagent for reference gathering** (§7) — Direction Generation uses `WebSearch`/
  `WebFetch` and any available live component-registry tools directly, as ordinary reasoning-stage
  tool use.
- **Browser-based QA of any kind** — already reserved as a distinct future capability by Module 4's
  own design spec §14 ("the future QA module"), which runs after Module 4 generates code. Design QA
  Gate (§13) reviews the specification before any code exists; the two never overlap.

## 22. Documented Assumptions — Current / Target / Out-of-Scope

This section exists because several parts of this design describe intent for a future state, and
the specification must never present that intent as already-implemented behavior:

- **Current:** Module 4 reads `concept.md` directly and is invoked as a fully separate session; this
  module's output is not consumed by anything yet; the current Module 4 (PR #2) is unmodified by
  this spec; `ROADMAP.md`'s numbering is unchanged; Module 1, Module 2, and Module 3's own
  responsibilities and decision logic are unmodified (§20 notes the one real exception: a narrow
  edit to `studio-orchestrator/SKILL.md`'s stale post-Module-3 orchestration note, not to any mode's
  own text); Module 3 → Design Architect auto-chaining (§2) does not exist yet — it is built by this
  spec, not already true of the current pipeline.
- **Target (future, not built by this spec):** Module 4 consumes `implementation-specification.md`
  as its primary input and no longer needs `concept.md` directly (§4); the ROADMAP renumbering in
  §2 is performed as its own migration; a possible further future step (not designed here) could
  extend this module's own auto-invocation pattern (§2) to also auto-chain into Module 4, the same
  way this spec chains Module 3 into Design Architect.
- **Out of scope (not targeted at all in v1, generic architecture reserved for later):** non-web
  platforms (§12), non-mandatory-tier component providers as executable choices (§10), persisted
  exploration artifacts (§17).

If this module is ever invoked in a session with no prior Module 3 conversation context (§2), it
degrades to reading only `concept.md`'s persisted summary output — documented as a known limitation,
not a silently-assumed non-issue, consistent with how this project documents rather than hides its
open edges (compare Module 2's and Module 3's own "Known Limitations" entries in `PROJECT_STATUS.md`).

**Second known limitation, stated with the same discipline:** this module's central claim —
"Module 4 never has to invent a design decision" (§1, §13) — is **not falsifiable in v1**. Structural
validation checks presence and shape, not whether every real ambiguity was actually eliminated;
live validation (§19 Level 3) stops at a written `implementation-specification.md` and never reaches
Module 4, since that connection is explicitly out of scope (§4, §21); and Design QA Gate's own
"no valid alternative remains" check is a reasoning judgment about its own output, not an independent
check. The claim rests entirely on this module's self-assessment until the future Module 4
integration (§4 Target architecture) provides the first real end-to-end test. This is architectural
intent, honestly labeled as unverified, not a proven property of v1.

## 23. New Plugin Surface Area

For a future implementation plan — not built by this spec:

- A new standalone skill (name pending — working name `design-architect`), with its own `SKILL.md`
  (Session Start, Sequencing per §5, Error Handling) and `references/` — one file per reasoning
  stage (`setup.md`, `direction-generation.md`, `spec-generation.md`, `design-qa-gate.md`,
  `handoff.md`), mirroring Module 4's `references/` structure exactly. User Selection (§8) stays
  inline within Direction Generation's own flow, the same treatment Module 1's Decision Framework
  gate already receives — it is a pause point within a stage, not its own reference file.
- One narrow edit to `studio-orchestrator/SKILL.md`'s `## Ending Module 3` section (§2, §20): its
  stale post-Module-3 orchestration note is updated to auto-invoke this new skill immediately after
  Production Planner, the same class of completing-edit Module 3's own precedent already used.
- A new `## Implementation Specification` file-level rules section in
  `docs/PROJECT_WORKSPACE_CONTRACT.md` (§17).
- A new structural validator, `scripts/validate_implementation_specification.py` (§17, §19).
- New test fixtures under a new `tests/fixtures/design-architect/` directory (§19).

Detailed task breakdown, exact file contents, and the ROADMAP/PROJECT_STATUS renumbering migration
are for future work — an implementation plan for this spec, and a separate later migration task —
not this document.
