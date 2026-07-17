# Project Workspace Contract

The canonical, explicit contract for every section written into a client engagement's
`project-workspace/<client-slug>/` files. This is the API between Thinking Modes — no section may
exist only as an implicit convention inside a reference file. If you are editing a reference file
and changing what it reads or writes, update this document in the same change; if this document
and a reference file ever disagree, treat that as a bug to fix, not a judgment call to make
silently in either file.

Validated structurally by `scripts/validate_brain_note.py` (section presence only — see
Validation Rules per section below for what it does *not* check).

## File-Level Rules

- **`brief.md`** — created by Business Consultant the first time a new `client-slug` engagement
  starts (Orchestrator's Session Start step, `SKILL.md`). Sections are *appended*, never rewritten,
  in the fixed order below.
- **`concept.md`** — created by the Idea Generation Engine, the first writer in the Creative
  Director sequence. Does not exist until Creative Director's turn begins.
- **Resume behavior** — the Orchestrator resumes at the first mode whose output section is missing
  from these files (`SKILL.md`, Session Start). A mode is never re-run automatically just because a
  later mode wants to revisit it — only on explicit user request. There is currently no mechanism
  to invalidate a downstream section when an upstream one is revised (e.g., editing `## Business
  Context` after `## Strategic Positioning` already exists does not flag the positioning as
  possibly stale) — tracked as technical debt, see `PROJECT_STATUS.md`.
- **Client-slug** — a short kebab-case identifier the Orchestrator asks for if not given. No
  collision detection or engagement-listing mechanism exists today (`ls project-workspace/` is the
  only way to enumerate active engagements) — tracked as technical debt.

## brief.md Sections

### `## Business Context`

- **Owner:** Business Consultant (`references/business-consultant.md`)
- **Consumers:** Discovery (starting point, explicitly re-read), Strategy (reads full `brief.md`),
  Critical Reviewer L1 (checked every mode) and L2 (business perspective)
- **Required:** Yes — first section of every engagement
- **Expected format:**
  ```
  ## Business Context
  - What the business does:
  - Who pays them and why:
  - Primary business outcome this project must move:
  ```
- **Validation rules:** Never leave a field with the literal placeholder text from the template.
  The "primary business outcome" must be a concrete, later-checkable action (per P-002), not an
  abstract goal like "more customers" or "brand awareness."

### `## Target Users`

- **Owner:** Business Consultant
- **Consumers:** Discovery (starting point), Critical Reviewer L2 (user perspective)
- **Required:** Yes
- **Expected format:**
  ```
  ## Target Users
  - Primary buyer persona:
  - What they're worried about / what objection they arrive with:
  - Known competitors / alternatives:
  ```
- **Validation rules:** Persona must be specific (a situation and worry, not a demographic label
  like "small businesses").

### `## Constraints`

- **Owner:** Business Consultant
- **Consumers:** Creative Director (Step 2, reads `## Constraints` when narrowing candidates),
  Critical Reviewer L2 (technical feasibility perspective)
- **Required:** Yes
- **Expected format:**
  ```
  ## Constraints
  - Budget tier:
  - Timeline:
  - Existing brand assets:
  - Non-negotiables:
  ```
- **Validation rules:** None beyond section presence and non-placeholder content.

### `## Discovery Findings`

- **Owner:** Discovery (`references/discovery.md`)
- **Consumers:** Strategy (reads full `brief.md`), Creative Director / Idea Generation Engine
  (grounding input alongside `## Strategic Positioning`), Critical Reviewer L2 (user perspective)
- **Required:** Yes
- **Expected format:**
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
- **Validation rules:** An unconfirmed answer must be recorded under "Open assumptions," not
  invented as a confident-sounding answer — this is the one field explicitly allowed to contain
  "unknown," every other field must have a real answer.

### `## Strategic Positioning`

- **Owner:** Strategy (`references/strategy.md`)
- **Consumers:** Creative Director (Idea Generation Engine grounding, Step 2 evaluation), Critical
  Reviewer L2 (branding, conversion perspectives)
- **Required:** Yes
- **Expected format:**
  ```
  ## Strategic Positioning
  - Positioning statement:
  - What this project will NOT do/be:
  - Success criteria (concrete, checkable):
  ```
- **Validation rules:** Positioning statement should follow the "For [target user], [business] is
  the [category] that [distinct promise], unlike [alternative], because [reason]" shape. "What this
  project will NOT do/be" must be a real exclusion (per P-005), not a hedge.

### `## Project Type Classification`

- **Owner:** Strategy
- **Consumers:** Decision Framework Step 1 (confirms project type), which determines which
  `decision-framework/criteria/` get scored for the rest of the engagement
- **Required:** Yes
- **Expected format:**
  ```
  ## Project Type Classification
  - Project type: <name, matching a decision-framework/project-types/*.md file>
  - Why this classification: <one or two sentences citing the profile's own weighting>
  ```
- **Validation rules:** The named project type must match an actual file in
  `decision-framework/project-types/` (see that folder's `_index.md`) — an invented or misspelled
  project type silently breaks Decision Framework Step 1 with no error today (see
  `PROJECT_STATUS.md` Technical Debt — this coupling is unenforced by the validator).

## concept.md Sections

### `## Concept Seeds`

- **Owner:** Idea Generation Engine (`references/idea-generation-engine.md`)
- **Consumers:** Creative Director Step 2 (narrows to candidates)
- **Required:** Yes — 5-8 items
- **Expected format:**
  ```
  ## Concept Seeds
  1. <one-sentence seed> — <safe / stretch / provocative>
  ...
  ```
- **Validation rules:** Must include at least one seed tagged `provocative` and at least two tagged
  `safe` (per the Idea Generation Engine's mix requirement) — not currently checked by the
  validator, only by the reference file's own instruction.

### `## Concept Candidates`

- **Owner:** Creative Director (`references/creative-director.md`, Step 2)
- **Consumers:** Critical Reviewer L2 (runs its 7-angle review against these), Decision Framework
  (`## Consumes`)
- **Required:** Yes — 2-3 items
- **Expected format:**
  ```
  ## Concept Candidates
  ### Candidate A: <name>
  <short paragraph: what it is, why it fits positioning, what it feels like>
  ...
  ```
- **Validation rules:** Each candidate must compress to one sentence per P-008 before it's
  considered ready — enforced by Creative Director Step 3's own instruction, not by the validator.

### `## Critical Review Notes`

- **Owner:** Critical Reviewer Level 2 (`references/critical-reviewer.md`)
- **Consumers:** Creative Director Step 5 (`## Selected Concept`, references both this and Decision
  Framework Scoring)
- **Required:** Yes
- **Expected format:**
  ```
  ## Critical Review Notes
  - Business perspective:
  - User perspective:
  - UX perspective:
  - Branding perspective:
  - Conversion perspective:
  - Technical feasibility:
  - Originality / Anti-Template check:
  ```
- **Validation rules:** If a candidate fails badly on originality or business fit, say so plainly
  even if the numeric Decision Framework score doesn't fully capture it.
- **Ordering note:** `references/critical-reviewer.md` invokes Decision Framework partway through
  its own Level 2 process, and `references/decision-framework.md`'s own "Produces" section
  describes its output as "consumed by Critical Reviewer Level 2 when it writes `## Critical Review
  Notes`" — while `SKILL.md`'s Sequencing summary lists `## Decision Framework Scoring` before
  `## Critical Review Notes`, and the one worked example (`project-workspace/acme-plumbing/`) has
  them in the opposite file order. **Neither section actually depends on the other's content** —
  Decision Framework's only required input is `## Concept Candidates`, and Critical Review Notes'
  qualitative findings don't require the numeric table to exist first. Treat both as independent
  outputs of the same Level-2 step, order-independent in the file, both required before `##
  Selected Concept` is written. This is a real, previously undocumented inconsistency between
  `SKILL.md`'s listing order and the actual dependency graph — found while writing this contract;
  no reference file content was changed to resolve it, since neither file actually asserts a strict
  ordering requirement, only a cosmetic listing-order difference.

### `## Decision Framework Scoring`

- **Owner:** Decision Framework (`references/decision-framework.md`), invoked by Critical Reviewer
  Level 2
- **Consumers:** Critical Reviewer L2 (informs its qualitative write-up), Creative Director Step 5
- **Required:** Yes
- **Expected format:**
  ```
  ## Decision Framework Scoring
  Project type: <name> (studio-brain/decision-framework/project-types/PT-<slug>.md)
  | Criterion | Weight | Candidate A | Candidate B | Candidate C |
  |---|---|---|---|---|
  | <criterion> | <weight>% | <1-5> — <justification> | ... | ... |
  | **Weighted Sum** | | **<value>** | **<value>** | **<value>** |
  Recommendation: <candidate>, because <reasoning, not just "highest score">.
  ```
  Note: the `Project type: ... (studio-brain/decision-framework/project-types/PT-<slug>.md)` line
  intentionally uses a bare path, not `${CLAUDE_PLUGIN_ROOT}` — it is copied verbatim into a
  client-facing deliverable as human-readable citation text, not a path the model resolves (see
  `DECISIONS.md` ADR-008).
- **Validation rules:** Only score criteria listed in the project type's weight profile — do not
  invent additional criteria inline, do not score one the profile omits. Weighted sum = `sum(score
  × weight) / 100`, shown with the arithmetic, not just the final number (see the worked example in
  `project-workspace/acme-plumbing/concept.md` for the expected level of arithmetic transparency).
  The recommendation must state reasoning, not just cite the highest number.

### `## Selected Concept`

- **Owner:** Creative Director (Step 5)
- **Consumers:** None within Module 1 (terminal deliverable) — presented to the user by `SKILL.md`
  Ending Module 1; will become an input to Art Director once Module 3 exists.
- **Required:** Yes — the final Module 1 deliverable
- **Expected format:**
  ```
  ## Selected Concept
  <candidate name> — <reasoning referencing both Critical Review Notes and Decision Framework Scoring>
  ```
- **Validation rules:** Must reference both the qualitative review and the weighted score. A close
  second with a genuinely stronger qualitative finding may be selected over the highest numeric
  score (Decision Framework Step 6) — but the reasoning for doing so must be stated explicitly, not
  implied.

### `## Artistic Direction`

- **Owner:** Art Director (`references/art-director.md`)
- **Consumers:** UX Architect (grounding), Visual Director (systemizes this directly), Critical
  Reviewer L1
- **Required:** Yes
- **Expected format:**
  ```
  ## Artistic Direction
  - Mood:
  - Rhythm:
  - Hierarchy:
  - Visual metaphor:
  ```
  Each bullet's claim ends with a citation: `(per DNA-###)`, `(per P-###)`, `(per [[pattern-slug]])`,
  or `(project context — no matching Design DNA or Principle yet)`.
- **Validation rules:** At least one bullet must cite a real Brain source (`DNA-###`/`P-###`/a
  `patterns/` wikilink) OR every bullet explicitly states project-context grounding — a section
  with an uncited bullet (no citation of any kind, including the explicit project-context form) is
  a defect, not a style choice (Module 3 design spec §6).

### `## UX Structure`

- **Owner:** UX Architect (`references/ux-architect.md`)
- **Consumers:** Visual Director (structure the visual system applies onto), Production Planner
- **Required:** Yes
- **Expected format:**
  ```
  ## UX Structure
  - Information architecture:
  - Primary flow(s):
  - Key screens/sections:
  - Structural rationale:
  ```
  Same per-bullet citation rule as `## Artistic Direction`.
- **Validation rules:** Same citation-presence rule as `## Artistic Direction`.

### `## Visual System`

- **Owner:** Visual Director (`references/visual-director.md`)
- **Consumers:** Production Planner
- **Required:** Yes
- **Expected format:**
  ```
  ## Visual System
  - Color palette:
  - Type scale:
  - Component visual language:
  - Spacing:
  ```
  Same per-bullet citation rule. Must additionally reference `## Artistic Direction` and `## UX
  Structure` by name at least once each in prose (not just as a citation target) — systemizing one
  onto the other is this mode's whole job; a `## Visual System` that never mentions either hasn't
  done it.
- **Validation rules:** Same citation-presence rule, plus: the literal strings "Artistic Direction"
  and "UX Structure" must both appear somewhere in this section's body.

### `## Production Brief`

- **Owner:** Production Planner (`references/production-planner.md`)
- **Consumers:** None within Module 3 (terminal deliverable) — presented to the user by `SKILL.md`
  Ending Module 3 (Task 8); will become an input to Module 4's Frontend Engineer once it exists
  (mirrors `## Selected Concept`'s own "terminal deliverable, future input" phrasing exactly).
- **Required:** Yes — the final Module 3 deliverable
- **Expected format:**
  ```
  ## Production Brief
  - Asset list:
  - Component inventory:
  - Content per screen/section:
  - Open dependencies:
  ```
  Scoped to *what* must exist, never *how* to build it — no tech-stack names, no file paths, no
  code. Must reference `## Artistic Direction`, `## UX Structure`, and `## Visual System` by name.
- **Validation rules:** The literal strings "Artistic Direction", "UX Structure", and "Visual
  System" must all appear somewhere in this section's body — a brief that doesn't draw on the rest
  of the pipeline isn't one.

## File-Level Rules — report.md

- **`report.md`** — new in Module 2 (Website Audit design spec §6). Created entirely by Stage 4
  (Report Assembly), in one pass, once Stages 1–3 have completed within the same conversation.
  Unlike `brief.md`/`concept.md`, earlier stages do not append their sections incrementally — Stage
  1–3 output lives only in the shared conversation context until Stage 4 assembles the whole file.
  `report.md` is never edited in place once written; a later re-run of the same audit creates a new
  `<audit-id>` folder instead (Module 2 design spec §5).

## report.md Sections

### `## Executive Summary`

- **Owner:** Stage 4 (Report Assembly)
- **Consumers:** The user (final deliverable), presented first even though written last.
- **Required:** Yes
- **Expected format:** short prose — headline finding, overall state, top 3–5 priorities by name.
  No fixed sub-bullets; this is the one `report.md` section that stays free-form prose.
- **Validation rules:** None beyond section presence — content quality is a Stage 4 judgment call,
  not structurally checkable.

### `## Scope & Context`

- **Owner:** Stage 1 (Scope & Context)
- **Consumers:** Stage 2 (reads target/competitor identity), Stage 4 (assembly), the validator
  (`scripts/validate_website_audit.py`, cross-checks `Competitors included:` against `##
  Observations`'s `### Competitor: <name>` subsections)
- **Required:** Yes
- **Expected format:**
  ```
  ## Scope & Context
  - Entry point: Standalone | Engagement
  - Target: <URL, or source type and description for image-first>
  - Project type: <name>
  - Audit scope: Full | Narrowed — <description if narrowed>
  - Competitors included: <comma-separated display names> | None
  ```
- **Validation rules:** `Competitors included:` must be the literal string `None` when no
  competitor is in scope, or a comma-separated list of the exact display names used as
  `### Competitor: <name>` subsection headers in `## Observations` — every name on one side must
  have a match on the other (checked by the validator). Display names must not contain commas,
  since the list itself is comma-separated — if a competitor's real name has one, use a short
  comma-free form consistently in both this line and its `### Competitor:` subsection heading.

### `## Observations`

- **Owner:** Stage 2 (Evidence Review)
- **Consumers:** Stage 3 (maps observations to principles/recommendations), the validator (OBS-ID
  and source-path cross-checks)
- **Required:** Yes
- **Expected format:** one subsection per site — `### Target`, then `### Competitor: <name>` per
  competitor, in the order listed in `## Scope & Context`. Each observation is a single bullet:
  ```
  ## Observations

  ### Target
  - **OBS-001**: <objective description of what was observed, no judgment or priority language>
    - Source: `target/screenshots/mobile-375.png`

  ### Competitor: <name>
  - **OBS-004**: <observation>
    - Source: `competitors/<slug>/accessibility-tree.json`
  ```
  IDs are sequential (`OBS-001`, `OBS-002`, ...), unique across the whole report, target first then
  competitors in listed order (Module 2 design spec §4). The `Source:` line cites one or more
  acquisition paths as backtick-quoted strings relative to `acquisition/` (comma-separated if more
  than one, e.g. `` `target/screenshots/mobile-375.png`, `target/accessibility-tree.json` ``). An
  observation with no traceable source is not written down.
- **Validation rules:** Every `Source:` path must exist under this audit run's `acquisition/`
  (checked by the validator). Observations only — no priority, recommendation, or "should fix"
  language; that belongs entirely to `## Recommendations`.

### `## Recommendations`

- **Owner:** Stage 3 (Synthesis & Recommendations)
- **Consumers:** The user (primary deliverable, alongside `## Executive Summary`), the validator
  (`Based on:` OBS-ID cross-check, `Confidence:` value check)
- **Required:** Yes
- **Expected format:** grouped under exactly four `### ` priority headings, in this order:
  `### Critical`, `### High`, `### Medium`, `### Low` (a priority with no findings still gets its
  heading, immediately followed by `None.`). Each finding is a `#### <title>` block:
  ```
  ## Recommendations

  ### Critical
  #### <finding title>
  - What's wrong: <...>
  - Why: <...>
  - User impact: <...>
  - Business impact: <...>
  - How to fix: <...>
  - Principle(s): [[P-XXX-slug]]
  - Based on: OBS-001, OBS-004
  - Confidence: High

  ### High
  None.

  ### Medium
  ...

  ### Low
  ...
  ```
- **Validation rules:** Every `Based on:` ID must exist in `## Observations` (checked by the
  validator). `Confidence:` must be exactly `High`, `Medium`, or `Low` (Module 2 design spec §4) —
  every finding requires both a `Based on:` and a `Confidence:` line, checked by the validator.
  Confidence and priority are independent axes (design spec §4) — do not infer one from the other.

## File-Level Rules — implementation-specification.md

- **`implementation-specification.md`** — new in Design Architect (design spec §17). Created by
  Implementation Specification Generation (draft) and finalized by Handoff (terminal `Status`) — no
  other stage writes it. Sibling to `brief.md`/`concept.md`, not nested under a run-id folder.
  `implementation-specification.md` is never edited in place after Handoff finalizes it; a later
  re-run of Design Architect for the same `client-slug` regenerates it from scratch, the same
  reproducibility discipline Module 4 applies to `frontend/` (design spec §17, §7 cross-reference).

## implementation-specification.md Sections

### `## Implementation Specification` (header)

- **Owner:** Implementation Specification Generation (draft fields), finalized by Handoff (`Status`)
- **Consumers:** The user; Module 4, once a future design connects them (design spec §4 — not
  today)
- **Required:** Yes — present regardless of outcome
- **Expected format:**
  ```
  ## Implementation Specification
  - Status: <Insufficient input — returned to Module 3 | QA exhausted — escalated to user | Approved — Implementation Specification delivered>
  - Generated by: design-architect skill, Implementation Specification Generation stage
  - Generated at: <ISO 8601 date>
  - Version: v1
  - Blueprint source: <path to the concept.md/brief.md consumed>
  - Selected direction: <direction name chosen at User Selection, or "N/A — rejected before Direction Generation ran" when Status is "Insufficient input — returned to Module 3">
  ```
- **Validation rule:** `Status` must be exactly one of the three defined values — a closed enum,
  checked structurally by `scripts/validate_implementation_specification.py` (Task 9), the same
  discipline `implementation-report.md`'s `Status` field already uses.

### `## Missing Information`

- **Owner:** Setup / Preconditions, via Handoff
- **Required:** Yes, exactly when `Status` is `Insufficient input — returned to Module 3`; absent
  otherwise
- **Expected format:** one entry per gap found:
  ```
  ## Missing Information
  1. What is missing: <specific gap>. Why required: <which of this module's checks needs it>. Depends on: <Direction Generation | Implementation Specification Generation>. How to resolve: <what the user or Module 3 should do>.
  ```

### `## QA History`

- **Owner:** Design QA Gate findings, finalized by Handoff
- **Required:** Yes, exactly when `Status` is `QA exhausted — escalated to user` or
  `Approved — Implementation Specification delivered`; absent when `Status` is
  `Insufficient input — returned to Module 3` (Design QA Gate never ran)
- **Expected format:** one entry per correction iteration, including the first pass:
  ```
  ## QA History
  1. Iteration: 1. Findings: <objective + quality findings, or "none">. Corrections requested: <list, or "none">. Corrections applied: <list, or "N/A — no findings">. Result: <pass | fail>.
  ```
  When `Status` is `QA exhausted — escalated to user`, the final iteration additionally states a
  concise explanation of why automatic convergence was not achieved (design spec §14).

### The fourteen Implementation Specification content sections

- **Owner:** Implementation Specification Generation (draft), never modified by Handoff
- **Required:** Yes, all fourteen, exactly when `Status` is `QA exhausted — escalated to user` or
  `Approved — Implementation Specification delivered` (the escalation package always includes the
  full draft, design spec §14); absent when `Status` is `Insufficient input — returned to Module 3`
  (Implementation Specification Generation never ran)
- **The fourteen sections, exact headers:** `## Design Tokens`, `## Typography System`,
  `## Color System`, `## Component Decisions`, `## Motion Specification`,
  `## Interaction Specification`, `## Layout Rules`, `## Responsive Rules`, `## Accessibility`,
  `## Conversion-Oriented UX Decisions`, `## Block-by-Block Implementation Notes`,
  `## Content & Microcopy Specification`, `## Asset Requirements`, `## Design Constraints` (design
  spec §9 — content requirements for each are specified there, not repeated here)
- **Validation rules** (structural only, design spec §17):
  - Every entry under `## Component Decisions` states both `Ideal source:` and
    `Executable resolution:` labels.
  - Every interactive entry under `## Component Decisions` states a `State variants:` label.
  - `## Design Constraints` contains at least one line beginning `- Do not`.
  - `## Content & Microcopy Specification` is present as its own section whenever the fourteen
    sections are required.

## File-Level Rules — implementation-report.md

- **`implementation-report.md`** — new in Module 4 (Frontend Engineer design spec §8). Created
  entirely by the Handoff stage, in one pass, once the pipeline reaches a terminal state — earlier
  stages (Blueprint Gate, Generation, Fidelity Review) decide the outcome but never write this file
  themselves (design spec §3, Terminal-status ownership). `implementation-report.md` is never
  edited in place once written; a later re-run of `frontend-engineer` for the same `client-slug`
  regenerates both `frontend/` and this report from scratch (design spec §7) rather than appending
  to or patching the previous run's report.

## implementation-report.md Sections

### `## Implementation Report`

- **Owner:** Handoff stage of the `frontend-engineer` skill (`references/handoff.md`)
- **Consumers:** The user (final artifact); a future browser-based QA module would consume
  `frontend/` itself once it exists, not this report (design spec §14)
- **Required:** Yes — exactly one report per run, regardless of outcome
- **Expected format:**
  ```
  ## Implementation Report
  - Status: <Blueprint rejected — returned to Module 3 | Build failed — terminal | Fidelity check failed — terminal | Delivered>
  - Blueprint gaps: <required when Status is "Blueprint rejected — returned to Module 3">
  - Build failure detail: <required when Status is "Build failed — terminal">
  - Fidelity divergences: <required when Status is "Fidelity check failed — terminal"; optional notes when "Delivered">
  - Open dependencies carried from Production Brief: <list, if any>
  ```
- **Validation rules:** `Status` must be exactly one of the four defined values — a closed enum,
  checked structurally by `scripts/validate_implementation_report.py` (design spec §8, §11) rather
  than left to a manual reading check. `Blueprint gaps` is required exactly when `Status` is
  "Blueprint rejected — returned to Module 3"; `Build failure detail` exactly when "Build failed —
  terminal"; `Fidelity divergences` exactly when "Fidelity check failed — terminal" (optional
  otherwise) — each checked by the same validator.
