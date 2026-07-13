# Module 3 — Art Director / UX Architect / Visual Director / Production Planner: Design Spec

Status: draft, pending user review
Date: 2026-07-13
Scope: full design for Module 3 (architecture spec §13 scoped it only at a high level; this
document is its own spec → plan → implementation cycle, per that section's own note — same pattern
Module 2's design spec followed).
Depends on: Module 1, frozen at `v0.1.1`. Additive extension of the existing Orchestrator — see §11.
Companions:
[2026-07-09-ai-design-studio-architecture-design.md](./2026-07-09-ai-design-studio-architecture-design.md)
§3, §7, §9, §10, §14;
[2026-07-09-studio-brain-specification.md](./2026-07-09-studio-brain-specification.md) §2-§7;
[PROJECT_WORKSPACE_CONTRACT.md](../../PROJECT_WORKSPACE_CONTRACT.md)

## 1. Purpose & Scope

Extends the Orchestrator past concept selection (Module 1's terminal deliverable, `## Selected
Concept`) through to a concrete, implementation-ready production brief. Four new thinking modes,
run in strict sequence, in the same shared conversational context Module 1 already established —
not a new skill, not new subagents:

```
... Creative Director → Art Director → UX Architect → Visual Director → Production Planner
```

**Art Director** sets the concept's artistic direction (mood, rhythm, hierarchy, visual metaphor)
before any structure exists to constrain it. **UX Architect** turns the concept into a concrete UX
structure (information architecture, flows, key screens). **Visual Director** systemizes Art
Director's direction into an executable visual system (color, type scale, component visual
language, spacing) applied onto UX Architect's structure. **Production Planner** compiles
everything into a concrete, buildable brief for Module 4's Frontend Engineer. Architecture spec §9
explains why Art Director and Visual Director are two distinct modes rather than one — that
reasoning is unchanged and not repeated here.

The Decision Framework (architecture §7) gets its second real workout here, on granular,
non-concept-level choices (Hero A/B, video vs. photo, dark vs. light, animate or not) rather than
just concept selection.

## 2. Pipeline Position

Unlike Module 2, Module 3 introduces no new entry point and no branching. It is a pure continuation
of the one pipeline Module 1 already runs. The existing Session Start resume rule (`SKILL.md`:
"resume at the first mode whose output section is missing") already generalizes correctly to the
four new modes without modification — it was written generically, not hardcoded to Module 1's
original four steps. The only required edit to existing `SKILL.md` text is additive: the current
"Ending Module 1" language ("the studio's next steps... are Module 3 and not yet available in this
plugin version") is now false and must be updated to reflect that they are available — covered in
§11.

## 3. The Four Thinking Modes

Each gets its own reference file, `skills/studio-orchestrator/references/{art-director,
ux-architect, visual-director, production-planner}.md` — living alongside Module 1's existing six,
exactly as architecture spec §10's repository structure already planned before Module 1 was built.
Each, like every existing mode, has its own "Before Handing Off" section invoking Critical Reviewer
Level 1 (§8). Its seven checklist questions are already mode-agnostic, but its actual current text
enumerates the four Module 1 modes by name ("before transitioning from any mode (Business
Consultant, Discovery, Strategy, Creative Director)") — this needs a small additive edit, not zero
change; corrected in §8/§11.

### 3.1 Art Director

- **Reads:** `design-dna/` (primary input) + `principles/` filtered by `#stage/art-director`, plus
  `concept.md`'s `## Selected Concept` and earlier sections for grounding.
- **Produces:** `## Artistic Direction` in `concept.md` (§6) — mood, rhythm, hierarchy, visual
  metaphor, overall artistic coherence.
- **Design DNA state handling:** see §4.

### 3.2 UX Architect

- **Reads:** `principles/` filtered by `#stage/ux-architect` + `patterns/` tagged for the current
  project type and `#stage/ux-architect`, plus `## Artistic Direction` and earlier sections.
- **Produces:** `## UX Structure` in `concept.md` — information architecture, key flows, key
  screens/sections, structural rationale.

### 3.3 Visual Director

- **Reads:** `design-dna/` (secondary input, per Brain spec §4.3) + `principles/` filtered by
  `#stage/visual-director`, plus `## Artistic Direction` and `## UX Structure`.
- **Produces:** `## Visual System` in `concept.md` — color palette, type scale, component visual
  language, spacing — applied onto the structure UX Architect built, systemizing the direction Art
  Director set.

### 3.4 Production Planner

- **Reads:** `principles/` filtered by `#stage/production-planner` + `patterns/` tagged for that
  stage, plus everything else in `concept.md`.
- **Produces:** `## Production Brief` in `concept.md` — the final section, a concrete,
  implementation-ready brief for Module 4's Frontend Engineer. Scoped to *what* must be built (asset
  list, component inventory, content-per-screen, etc.), never *how* to build it (no tech-stack
  choices, no file/code structure, no implementation code) — that boundary belongs to Module 4
  (§8, §12). Exact prose shape is left to the implementation plan to detail against real usage, not
  fixed here — same treatment Module 1 gave "the best possible concept" without over-specifying its
  shape in advance.

## 4. Studio Brain Reading Rules & Source Citation

Brain reads stay index-first (ADR-011) — each mode reads the relevant folder's `_index.md` before
opening full notes, same mechanism every existing mode already uses, no change to that mechanism
itself.

**Design DNA has three real states, and Module 3 must behave correctly in all three** (per the
project owner's explicit instruction — this is a defined-mechanism/unseeded-content dependency, not
a blocker on writing this spec):

- **Empty** (current state — `studio-brain/design-dna/` does not yet exist as a folder): Art
  Director and Visual Director ground artistic/visual decisions in `principles/` and project
  context instead, the same "empty folder is a normal state, not an error" handling ADR-003
  established for Module 1's Idea Generation Engine and Creative Director.
- **Partial** (a handful of notes): use matching notes where `axis`/`project_types` align; fall back
  to principles/context elsewhere.
- **Mature:** direction is primarily grounded in matching Design DNA notes.

**Principles are in the same state, verified, not assumed.** None of the 8 existing principle notes
carry any of the four new `#stage` tags (`art-director`, `ux-architect`, `visual-director`,
`production-planner`) — checked directly against each note's frontmatter, not inferred from the
Brain spec's illustrative example. In practice this means both Brain inputs Module 3 depends on are
empty for these stages on day one, not just Design DNA. This doesn't change the mechanism above —
citation still falls back to project-context language exactly as the empty-DNA case describes — but
a design that only flagged Design DNA as possibly-empty would have understated how much of Module
3's earliest real output will be project-context-grounded rather than Brain-grounded.

**No new confidence-style taxonomy is introduced.** Per the project owner's explicit correction:
Module 2's `Confidence: High/Medium/Low` exists because it evaluates *external* evidence
(acquisition data); Module 3 is a creative reasoning module, not an evidence-evaluation one.
Instead, every important creative decision in `## Artistic Direction`, `## UX Structure`, `##
Visual System`, and `## Production Brief` must explicitly cite its source when one exists —
`DNA-###`, `P-###`, a `patterns/` wikilink, or, when none applies, a plain statement that the
decision is grounded in project context alone. This reuses the exact citation convention Module 1
already established ("cites which principle informed a decision," architecture §4) and Module 2
already established (`Based on: OBS-###`) rather than inventing a parallel classification system.
The empty/partial/mature states above are then simply *observable* from how often a citation
resolves to a real `DNA-###` note versus falling back to project-context language — no separate
field needed to track it.

## 5. Output Structure

**No new artifact.** Per the project owner's explicit correction: Module 3 continues writing into
the same `concept.md` Module 1 already writes to. `## Selected Concept`'s existing `Consumers` field
in `PROJECT_WORKSPACE_CONTRACT.md` already anticipates this exactly ("will become an input to Art
Director once Module 3 exists") — this design fulfills that, rather than introducing a workflow
boundary Module 1's own contract never predicted. A new artifact is reserved for a fundamentally
different contract (the same reasoning that justified `report.md` as a wholly separate file in
Module 2, since it serves a different reader — the end client, standalone) — Module 3's four new
sections are one continuous creative reasoning trail, all internal to the same engagement, so they
stay in one file.

## 6. `concept.md` Contract Additions

Four new sections, appended to `docs/PROJECT_WORKSPACE_CONTRACT.md`'s existing `concept.md
Sections`, after `## Selected Concept`, in this fixed order — additive only, no existing section's
contract changes.

### `## Artistic Direction`
- **Owner:** Art Director
- **Consumers:** UX Architect (grounding), Visual Director (systemizes this directly), Critical
  Reviewer L1
- **Required:** Yes
- **Format:** mood/rhythm/hierarchy/visual metaphor, each important claim citing its source (§4)
- **Validation rules:** at least one claim must cite a real source (`DNA-###`, `P-###`, or explicit
  project-context grounding) — an Artistic Direction with zero citations anywhere is a defect, not a
  style choice.

### `## UX Structure`
- **Owner:** UX Architect
- **Consumers:** Visual Director (structure it applies the visual system onto), Production Planner
- **Required:** Yes
- **Format:** information architecture, key flows, key screens/sections, structural rationale
  (citing `patterns/`/`principles/` per §4 where applicable)
- **Validation rules:** same citation-presence rule as `## Artistic Direction`.

### `## Visual System`
- **Owner:** Visual Director
- **Consumers:** Production Planner
- **Required:** Yes
- **Format:** color palette, type scale, component visual language, spacing — each grounded per §4
- **Validation rules:** same citation-presence rule; must reference both `## Artistic Direction` and
  `## UX Structure` explicitly (systemizing one onto the other is the mode's whole job — an
  unreferenced Visual System hasn't actually done that job).

### `## Production Brief`
- **Owner:** Production Planner
- **Consumers:** None within Module 3 (terminal deliverable) — presented to the user by `SKILL.md`
  Ending Module 3; will become an input to Module 4's Frontend Engineer once it exists (mirrors
  `## Selected Concept`'s own prior "terminal deliverable, future input" phrasing exactly).
- **Required:** Yes — the final Module 3 deliverable
- **Format:** left to the implementation plan to detail (§3.4) — must reference the prior three
  sections, not restate them.
- **Validation rules:** must reference `## Artistic Direction`, `## UX Structure`, and `## Visual
  System` by name — a Production Brief that doesn't draw on the rest of the pipeline isn't one.

Structural presence is checked the same way Module 1's existing sections already are — via
`scripts/validate_brain_note.py`'s generic `--sections` mechanism (the same tool, not a new one);
whether that check is currently wired into an actual CI/test invocation for `concept.md` today
was not confirmed during this design pass and should be verified, not assumed, when the
implementation plan is written (see §12).

## 7. Decision Framework — Expanded Usage

Same mechanism, unchanged (architecture §7, `decision-framework.md` needs no edits). New invocation
sites only: any of the four modes may invoke it for a granular, explicit choice within its own
section (Hero A/B inside Art Director, structural pattern A/B inside UX Architect, etc.), the same
way `creative-director.md` already documents invoking it today. Whether the existing 7 criteria
suffice for granular choices or new criteria are needed is left to real usage, not pre-decided here
— consistent with how Module 1 didn't pre-author every criterion a future project might need.

## 8. Quality Layer

**Level 1** runs after each of the four new modes, via each mode's own "Before Handing Off" section
(§3) — same checklist mechanism and questions, unchanged. `critical-reviewer.md`'s own Level 1
section needs one small additive edit: its current text names Module 1's four modes explicitly
("before transitioning from any mode (Business Consultant, Discovery, Strategy, Creative
Director)") rather than describing the rule generically — extend that enumeration (or generalize
the sentence) to include the four Module 3 modes, so Level 1 demonstrably applies to them rather
than relying on an implied extension of text that, read literally, doesn't yet include them. This
is the same class of small, necessary text correction as `SKILL.md`'s "Ending Module 1" sentence
(§2, §11) — not a new mechanism, a completed enumeration. **Level 2** is not duplicated or moved —
it stays exactly where architecture §6 already placed it: after Creative Director, before Art
Director. No new deep-review gate is introduced at the end of Module 3. How Module 4 validates or
critiques `## Production Brief` before Frontend Engineer consumes it is explicitly out of scope
here (§11) — `PROJECT_STATUS.md`'s Architectural Risks already flags that boundary
("Module 4's subagent-Orchestrator reintegration is undesigned") as a problem for Module 4's own
design, not something Module 3 should try to pre-solve.

## 9. Error Handling

- **Empty Design DNA** — not an error; handled per §4 (grounds in principles/context, cites plainly
  that no matching Design DNA exists).
- **No matching `patterns/` entry for the current project type/stage** — same treatment: the mode
  proceeds on principles/project-context reasoning alone, citing that plainly rather than fabricating
  a pattern reference.
- **A mode's output has no citable source anywhere** — per §6's validation rules, this is a defect
  in the drafted section, not a state to silently accept; the mode must either find a real citation
  or explicitly state the decision rests on project context alone (still a valid citation *value*,
  just not a Brain-note one) — silence is what's disallowed, not project-context grounding itself.
- **Uncertain which Decision Framework criteria apply to a granular choice** — same handling
  Module 1 already has for project-type classification: record a best guess with an explicit
  caveat, never fabricate confidence.
- **An upstream section is revised after downstream sections already depend on it** (e.g. `##
  Artistic Direction` is revised after `## Visual System` already systemized it) — Module 3
  inherits, and does not attempt to newly solve, `PROJECT_WORKSPACE_CONTRACT.md`'s existing tracked
  gap: "There is currently no mechanism to invalidate a downstream section when an upstream one is
  revised." A four-stage creative pipeline makes this gap more consequential than Module 1's
  original four steps did, but closing it is out of scope here (§12), not a new problem Module 3
  introduces.

## 10. Testing & Validation Strategy

Adapts Module 2's three-level pattern to a module with no acquisition layer:

- **Level 1 — Structural validation.** `## Artistic Direction`/`## UX Structure`/`## Visual
  System`/`## Production Brief` section presence and the cross-referencing/citation-presence rules
  in §6, via the same generic validator Module 1's sections use.
- **Level 2 — Deterministic fixture.** A fixture `concept.md`, pre-populated through `## Selected
  Concept` (reusing or extending the existing `acme-plumbing` shape, or a dedicated fixture — an
  implementation-plan decision, not fixed here), run through all four new modes to confirm the full
  pipeline produces correctly-structured, correctly-cited output end to end.
- **Level 3 — Live validation.** A real `claude --plugin-dir` session (ADR-010), same as every prior
  module. Which workspace-path convention is active when this runs (current, or ADR-015's migrated
  target) is a scheduling question for whichever lands first, not a Module 3 design decision —
  resolved when the implementation plan is written, not here.

## 11. Relationship to Module 1 & Governance

ADR-013 names "Module 1's Orchestrator sequencing" as part of the frozen foundation. This design
extends that sequencing (four new steps appended after Creative Director) without satisfying any of
ADR-013's four qualifying conditions — not because this spec waives them, but because this
extension is not a change discovered from friction; it is the pre-approved, designed-in-advance
shape of growth. The architecture spec's own diagram (§3) and repository layout (§10) placed
`art-director.md`, `ux-architect.md`, `visual-director.md`, `production-planner.md` inside
`skills/studio-orchestrator/references/` before Module 1 was even implemented, and `ROADMAP.md` —
written and accepted alongside the freeze itself — already describes exactly this shape as Module
3. There is real, already-accepted precedent for this exact reasoning: Module 2's own design spec
§9 extended `PROJECT_WORKSPACE_CONTRACT.md` with a wholly new `report.md` section, asserted "No ADR
is required for Module 2 itself," and never invoked ADR-013's four conditions — and that module
shipped and froze as `v0.2.0` on exactly that basis.

**Where this design goes further than Module 2's precedent, stated plainly rather than glossed
over:** Module 2 never edited a single existing sentence of Module 1's actual files — it only added
new, separate content. This design does edit existing frozen text, twice, though both edits are
narrow: `SKILL.md`'s "Ending Module 1" sentence and `critical-reviewer.md`'s Level 1 mode
enumeration (§8) both currently make a factual claim that becomes false the moment Module 3 ships,
and both edits complete an enumeration rather than change a decision Module 1 already made — no
existing step, section, or established behavior is altered.

**Resolved by the project owner (2026-07-13): no dedicated ADR.** This is not treated as an
architectural change or a new architectural decision — Module 3 implements an extension that was
already part of the planned orchestration pipeline (§3's diagram, §10's repository layout,
`ROADMAP.md`, all predating Module 1's implementation). The two text edits above simply complete
existing enumerations so they reflect stages that now actually exist, rather than changing anything
Module 1 already decided. The specification proceeds as a purely additive evolution of the existing
architecture; no ADR-016 or equivalent is filed for it.

Concretely, this changes:
- **Additive (new content only):** four new reference files; four new steps appended to `SKILL.md`'s
  Sequencing list; four new `concept.md` sections appended to `PROJECT_WORKSPACE_CONTRACT.md`.
- **Two narrow edits to existing text** (see above): `SKILL.md`'s "Ending Module 1" sentence;
  `critical-reviewer.md`'s Level 1 mode enumeration.
- **Unchanged:** Business Consultant, Discovery, Strategy, Creative Director, and their existing
  `brief.md` sections and `## Selected Concept`; `critical-reviewer.md`'s Level 1 questions and all
  of Level 2; `decision-framework.md` (its own text already anticipates "other modes for smaller
  decisions in Module 3+," verified directly, not assumed); the Session Start resume mechanism;
  Studio Brain's taxonomy and read-only status.

## 12. Out of Scope for v1

- **Design DNA seeding itself** — a separate task before implementation planning, per the project
  owner's explicit instruction, not part of this spec.
- **Module 4's consumption of `## Production Brief`** — how Frontend Engineer reads, critiques, or
  requests revisions to it is Module 4's own design problem (§8), already flagged as undesigned in
  `PROJECT_STATUS.md`'s Architectural Risks.
- **New Decision Framework criteria or project types** for granular choices — added later, from
  real usage, not pre-authored here (§7).
- **Confirming whether `scripts/validate_brain_note.py` is actually wired into an automated check
  for `concept.md` today** — flagged in §6 as unverified, resolved during implementation planning,
  not this spec.
- **Parallel execution of the four new modes** — strictly sequential, same as Module 1 (architecture
  §14 leaves this open generally; Module 3 doesn't reopen it).

## 13. New Plugin Surface Area

For the implementation plan: four new reference files in the existing
`skills/studio-orchestrator/references/` directory, an additive edit to `SKILL.md` (Sequencing list
+ the "Ending Module 1" → "Ending Module 3" text correction), a one-sentence edit to
`critical-reviewer.md`'s Level 1 mode enumeration (§8), a four-section addition to
`docs/PROJECT_WORKSPACE_CONTRACT.md`, and a Level 2 test fixture (new or extending `acme-plumbing`).
No new skill, no new subagents, no new MCP integration, no edit to `decision-framework.md`. Detailed
task breakdown is for the implementation plan, not this spec — which the project owner has
explicitly asked not to begin yet.
