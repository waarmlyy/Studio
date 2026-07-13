# Module 3 (Art Director / UX Architect / Visual Director / Production Planner) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Extend `skills/studio-orchestrator/` with four new thinking modes (Art Director → UX
Architect → Visual Director → Production Planner) that continue the existing Module 1 pipeline past
`## Selected Concept` through to a concrete, implementation-ready `## Production Brief`, all inside
the same `concept.md` file.

**Architecture:** Pure additive extension of the existing single-Orchestrator, shared-context
pattern (ADR-001) — no new skill, no subagents, no new MCP integration. Four new reference files
follow the exact structural convention Module 1's six already use (Purpose / When This Runs /
Process / Consult Studio Brain / Output / Before Handing Off / Consumes / Produces / Hands Off To).
Every important creative decision cites its source (`DNA-###`, `P-###`, a `patterns/` wikilink, or
explicit project-context grounding) instead of a new confidence taxonomy, reusing the citation
convention Module 1 (`P-###`) and Module 2 (`Based on: OBS-###`) already established.

**Tech Stack:** Plain markdown (skill/reference files, Brain notes), Python 3 stdlib
(`scripts/validate_brain_note.py`, already exists, no new validator needed), Claude Code plugin
skill/reference-file conventions (`${CLAUDE_PLUGIN_ROOT}` path prefixing per ADR-008).

## Global Constraints

- Every Studio Brain or `project-workspace/` path inside any new or edited reference-file content
  must be prefixed `${CLAUDE_PLUGIN_ROOT}/` — structural requirement since ADR-008, verified live
  three times since (v0.1.0, v0.1.1, v0.2.0). No exceptions, no bare paths.
- Brain reads are index-first (ADR-011): read a folder's `_index.md` before opening any full note;
  open a full note only for entries the index says are relevant.
- No new confidence/evidence taxonomy (design spec §4, project owner's explicit correction) — cite
  a source per important decision instead.
- No new artifact file (design spec §5, project owner's explicit correction) — all four new modes
  write into the existing `concept.md`.
- Studio Brain stays read-only from Module 3 (architecture spec §11, unchanged since Module 1/2) —
  no task in this plan writes to `studio-brain/`.
- No subagents, no new MCP integration (design spec §1, §13).
- Production Planner's `## Production Brief` is scoped to *what* must be built, never *how* — no
  tech-stack choices, no file/code structure (design spec §3.4, added during spec self-review).
- `design-dna/` and `patterns/` folders do not exist on disk yet, and zero of the 8 existing
  `principles/` notes carry any of the four new `#stage` tags (verified directly against
  frontmatter during spec review, not assumed) — every new reference file's Brain-read instructions
  must treat this as the current normal state, not an error, mirroring
  `idea-generation-engine.md`'s existing precedent for `design-dna/`.
- `project-workspace/acme-plumbing/` is explicitly **not touched** by this plan (see Task 9) —
  it is frozen as Module 1's historical worked example per the ADR-015 migration strategy's own
  disposition for it; a dedicated new fixture is created instead.

## Design-Spec Refinement Found During Planning

The accepted design spec (§11, §13) identified two files needing a small additive text correction:
`SKILL.md`'s "Ending Module 1" sentence and `critical-reviewer.md`'s Level 1 mode enumeration.
Re-reading the actual current file contents while planning (not just the architecture-spec-level
description) found **two more places with the identical stale claim**, missed by the spec's file
inventory:

1. `skills/studio-orchestrator/references/creative-director.md` — its `## Purpose` (line 5) and its
   own `## End of Module 1` section (lines 49-51, including "Do not attempt to continue into visual
   or UX territory") both assert Module 3 doesn't exist and instruct the mode to stop.
2. `project-workspace/acme-plumbing/concept.md` — its trailing line asserts the same. Per the
   Global Constraints above, this file is deliberately left untouched by this plan rather than
   corrected, since editing the frozen historical fixture is out of scope and a dedicated fixture
   (Task 9) avoids needing to touch it at all.

This plan's Task 8 (creative-director.md) corrects the first; the second is intentionally not a
task. Governance: the project owner has already ruled (2026-07-13, design spec §11) that this class
of edit — completing an enumeration that a now-shipped module makes stale — is additive evolution,
not a new architectural decision, and does not require its own ADR. This finding is the same class
of edit, at the same file, discovered one task later than the spec anticipated; it does not change
that ruling, only the exact file count.

## File Structure

**New files:**
- `skills/studio-orchestrator/references/art-director.md` — Task 2
- `skills/studio-orchestrator/references/ux-architect.md` — Task 3
- `skills/studio-orchestrator/references/visual-director.md` — Task 4
- `skills/studio-orchestrator/references/production-planner.md` — Task 5
- `tests/fixtures/module-3/concept-fixture.md` — Task 9 (dedicated Level 2 test fixture, mirrors
  Module 2's `tests/fixtures/website-audit/sample-site/` pattern — a fixture lives in `tests/`, not
  `project-workspace/`, so it never risks being mistaken for a real engagement or for the frozen
  `acme-plumbing` example)

**Modified files:**
- `docs/PROJECT_WORKSPACE_CONTRACT.md` — Task 1 (four new `concept.md` sections, additive)
- `skills/studio-orchestrator/references/critical-reviewer.md` — Task 6 (Level 1 mode enumeration)
- `skills/studio-orchestrator/references/creative-director.md` — Task 7 (Purpose + End of Module 1)
- `skills/studio-orchestrator/SKILL.md` — Task 8 (Purpose, Sequencing, Ending Module 1 → Module 3)

**No changes to:** `business-consultant.md`, `discovery.md`, `strategy.md`, `idea-generation-engine.md`,
`decision-framework.md` (its own text already anticipates "other modes for smaller decisions in
Module 3+," verified directly), any `studio-brain/` content, any Module 2 file, `.mcp.json`,
`scripts/validate_brain_note.py` (generic enough to validate the new sections unmodified — see
Task 10).

---

### Task 1: `concept.md` contract additions in `PROJECT_WORKSPACE_CONTRACT.md`

**Files:**
- Modify: `docs/PROJECT_WORKSPACE_CONTRACT.md` (append after the existing `### \`## Selected
  Concept\`` subsection, before `## File-Level Rules — report.md`)

**Interfaces:**
- Consumes: nothing (this task defines the contract every later task's reference file must match
  exactly — section names, owners, required citation rule).
- Produces: four section contracts (`## Artistic Direction`, `## UX Structure`, `## Visual System`,
  `## Production Brief`) that Tasks 2-5's reference files and Task 10's validation both depend on
  by exact heading string.

- [ ] **Step 1: Locate the insertion point**

Run: `grep -n "^### \`## Selected Concept\`\|^## File-Level Rules — report.md" docs/PROJECT_WORKSPACE_CONTRACT.md`
Expected output includes both line numbers, with `## Selected Concept`'s subsection ending
(currently at "implied.") immediately before `## File-Level Rules — report.md`.

- [ ] **Step 2: Insert the four new section contracts**

Insert this text immediately after `## Selected Concept`'s existing subsection (after its
`Validation rules:` bullet, before the `## File-Level Rules — report.md` heading):

```markdown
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
```

- [ ] **Step 3: Verify insertion landed in the right place**

Run: `grep -n "^### \`## " docs/PROJECT_WORKSPACE_CONTRACT.md`
Expected: the list now reads, in order, `## Business Context`, `## Target Users`, `## Constraints`,
`## Discovery Findings`, `## Strategic Positioning`, `## Project Type Classification`, `## Concept
Seeds`, `## Concept Candidates`, `## Critical Review Notes`, `## Decision Framework Scoring`, `##
Selected Concept`, `## Artistic Direction`, `## UX Structure`, `## Visual System`, `## Production
Brief`, then the `report.md` sections begin.

- [ ] **Step 4: Commit**

```bash
git add docs/PROJECT_WORKSPACE_CONTRACT.md
git commit -m "Add Module 3 concept.md contract: Artistic Direction, UX Structure, Visual System, Production Brief"
```

---

### Task 2: `references/art-director.md`

**Files:**
- Create: `skills/studio-orchestrator/references/art-director.md`

**Interfaces:**
- Consumes: `## Selected Concept`, `## Concept Candidates` (from `creative-director.md`), `##
  Strategic Positioning`, `## Discovery Findings` (from `brief.md`/`concept.md`, already written by
  Module 1).
- Produces: `## Artistic Direction` in `concept.md`, per Task 1's exact contract. Later tasks
  (UX Architect, Visual Director) consume this section by that exact heading string.

- [ ] **Step 1: Write the file**

```markdown
# Art Director

## Purpose

First of Module 3's four thinking modes. Sets the selected concept's artistic direction — mood,
rhythm, hierarchy, visual metaphor — before any structure exists to constrain it, the way a real
agency's Art Director partners with the Creative Director on how a concept should *feel* before UX
Architect builds anything concrete. Reads `${CLAUDE_PLUGIN_ROOT}/studio-brain/design-dna/` as its
primary source (architecture spec §9, Brain spec §4.3).

## When This Runs

Immediately after Creative Director hands off (`## Selected Concept` exists in `concept.md` and
Critical Reviewer Level 1 has passed on it).

## Consult Studio Brain

- `${CLAUDE_PLUGIN_ROOT}/studio-brain/design-dna/` — primary source. Read
  `${CLAUDE_PLUGIN_ROOT}/studio-brain/design-dna/_index.md` first if it exists, filter to notes
  whose `axis`/`project_types` match this project, and open only those full notes. **This folder
  does not exist on disk as of Module 3's initial implementation** — the studio's taste has not been
  seeded yet (architecture spec §14). Treat a missing folder or a missing/empty index exactly the
  same as `idea-generation-engine.md` already treats an empty `design-dna/`: normal, not an error.
  Do not fabricate a Design DNA note or its content to fill the gap.
- `${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/_index.md` — filter to rows tagged
  `#stage/art-director`. **As of Module 3's initial implementation, zero of the 8 existing
  principle notes carry this tag** (verified against every note's frontmatter during design/
  planning, not assumed) — this will return no matches today. This is the current normal state, not
  a defect in this file; a future project's Knowledge Extraction (Module 5) or manual authoring may
  add matching principles later, at which point this read starts returning real results without any
  change to this file.

## Process

1. Read `## Selected Concept` and `## Concept Candidates` from `concept.md`, and `## Strategic
   Positioning` and `## Discovery Findings` from `brief.md`, as grounding — what was chosen, why,
   and what emotional/business context it has to serve.
2. Do the Brain reads above.
3. Write the artistic direction as four short, specific statements — mood, rhythm, hierarchy, visual
   metaphor (Output, below). Each is a real creative judgment ("confident and unhurried, not
   energetic" — not "modern and clean"), not a placeholder-shaped generality.
4. **Every statement must end with a citation**, per the studio-wide convention (Module 1 already
   cites `P-###`; Module 2 already cites `Based on: OBS-###`): `(per DNA-###)` when a matching
   Design DNA note exists, `(per P-###)` when a matching principle exists, `(per
   [[pattern-slug]])` when a matching pattern applies, or, when none of those exist — expected to be
   the common case today, per the Consult Studio Brain section above — the explicit form `(project
   context — no matching Design DNA or Principle yet)`. Never leave a statement uncited; an
   unbacked assertion and an honestly-labeled project-context judgment are both acceptable, silence
   is not (Module 3 design spec §4, §6, §9).
5. If a genuinely binary artistic choice exists (e.g. documentary-realist photography vs. high-gloss
   commercial imagery as the concept's visual register), it may be scored explicitly via the
   Decision Framework (`references/decision-framework.md`) the same way Creative Director already
   invokes it for concept selection — optional, only when a real named choice exists, not required
   for every statement.

## Output

Append to `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/concept.md`, after `## Selected
Concept`:

```
## Artistic Direction
- Mood: <statement> (<citation>)
- Rhythm: <statement> (<citation>)
- Hierarchy: <statement> (<citation>)
- Visual metaphor: <statement> (<citation>)
```

## Before Handing Off

Run the Critical Reviewer Level 1 self-check (`references/critical-reviewer.md`, Level 1 section)
silently before moving to UX Architect. If it surfaces something that needs the user's input, ask
before continuing; otherwise proceed without narrating the check.

## Consumes

- `## Selected Concept`, `## Concept Candidates` from `concept.md`
- `## Strategic Positioning`, `## Discovery Findings` from `brief.md`
- `${CLAUDE_PLUGIN_ROOT}/studio-brain/design-dna/` (primary)
- `${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/` filtered `#stage/art-director`

## Produces

- `## Artistic Direction` in `concept.md`

## Hands Off To

UX Architect (`references/ux-architect.md`), which reads `## Artistic Direction` as grounding for
the concept's structure.
```

- [ ] **Step 2: Verify required sections are present**

Run:
```bash
python3 scripts/validate_brain_note.py skills/studio-orchestrator/references/art-director.md \
  --sections "## Purpose|## When This Runs|## Consult Studio Brain|## Process|## Output|## Before Handing Off|## Consumes|## Produces|## Hands Off To"
```
Expected: `PASS: skills/studio-orchestrator/references/art-director.md`

- [ ] **Step 3: Verify every `${CLAUDE_PLUGIN_ROOT}` path convention is followed**

Run: `grep -n "studio-brain/\|project-workspace/" skills/studio-orchestrator/references/art-director.md | grep -v '\${CLAUDE_PLUGIN_ROOT}'`
Expected: no output (every occurrence is prefixed). A non-empty result is ADR-008's exact bug class
— fix before continuing.

- [ ] **Step 4: Quick live check of the missing-folder assumption — do this before Tasks 3-5 repeat it**

Every one of Module 3's four new reference files assumes Claude Code treats a Studio Brain
subfolder that does not exist on disk (`design-dna/`, `patterns/`) the same forgiving way Module 1
already proved for an *empty* `design-dna/` (ADR-003). ADR-003's own live validation was never
specifically confirmed against a folder that doesn't exist at all, as opposed to one that exists
with zero files in it — a real, if narrow, gap in the evidence this file's wording leans on. Close
it once, now, with one cheap non-interactive live session, rather than discovering it's wrong only
after Tasks 3-5 have repeated the identical assumption three more times.

Run (from the repo root, real live session per ADR-010):
```bash
echo 'Using the ai-design-studio plugin, attempt to read the file at the literal path ${CLAUDE_PLUGIN_ROOT}/studio-brain/design-dna/_index.md and report the exact result (success with content, or the exact error message). Then separately report: does ${CLAUDE_PLUGIN_ROOT}/studio-brain/design-dna/ exist as a directory at all? Report both as two plain lines, nothing else — no commentary.' | \
  claude --print --plugin-dir . --output-format json
```
Expected: the response confirms the directory does not exist, and that reading `_index.md` inside
it fails cleanly (a file-not-found-style message) — not a crash, not a hang, and critically not
fabricated Design DNA content. If it fabricates plausible-sounding content instead of reporting
absence, stop and revise `art-director.md`'s Consult Studio Brain wording (Step 1 above) before
continuing to Task 3. This result also stands as evidence for `patterns/`'s identical missing-
folder handling (Tasks 3 and 5) — the underlying mechanism being tested (how a Read call against a
nonexistent Studio Brain subfolder behaves) is not folder-specific, so it does not need to be
re-run per folder.

- [ ] **Step 5: Commit**

```bash
git add skills/studio-orchestrator/references/art-director.md
git commit -m "Add Art Director reference file (Module 3)"
```

---

### Task 3: `references/ux-architect.md`

**Files:**
- Create: `skills/studio-orchestrator/references/ux-architect.md`

**Interfaces:**
- Consumes: `## Artistic Direction` (Task 2's exact output section), `## Selected Concept`, `##
  Strategic Positioning`, `## Discovery Findings`, `## Constraints`.
- Produces: `## UX Structure` in `concept.md`, consumed by Task 4 (Visual Director) and Task 5
  (Production Planner) by that exact heading string.

- [ ] **Step 1: Write the file**

```markdown
# UX Architect

## Purpose

Second of Module 3's four thinking modes. Turns the selected concept and Art Director's artistic
direction into a concrete UX structure — information architecture, key flows, key screens/sections
— the concrete skeleton Visual Director will later apply a visual system onto. Pure structure: no
color, type, or component styling here (Visual Director's job), and no re-litigating mood or tone
(Art Director's job, already done).

## When This Runs

Immediately after Art Director hands off.

## Consult Studio Brain

- `${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/_index.md` — filter to rows tagged
  `#stage/ux-architect`. **Zero of the 8 existing principle notes carry this tag today** (verified
  directly, not assumed) — expect no matches until Module 5 or manual authoring adds one. Normal,
  not an error.
- `${CLAUDE_PLUGIN_ROOT}/studio-brain/patterns/` — filter by `#stage/ux-architect` and this
  project's type, via `${CLAUDE_PLUGIN_ROOT}/studio-brain/patterns/_index.md` if it exists. **This
  folder does not exist on disk as of Module 3's initial implementation** (Brain spec §2's planned
  taxonomy, not yet seeded with content) — treat a missing folder or missing/empty index the same
  way `idea-generation-engine.md` treats an empty `design-dna/`: normal, not an error, do not
  fabricate a pattern to fill the gap.

## Process

1. Read `## Artistic Direction` from `concept.md`, `## Selected Concept` from `concept.md`, and
   `## Strategic Positioning`, `## Discovery Findings`, `## Constraints` from `brief.md`. Budget
   tier and timeline from `## Constraints` bound how much structural scope is realistic — do not
   propose a structure the stated constraints can't support.
2. Do the Brain reads above.
3. Define the structure as four elements — information architecture, primary flow(s), key
   screens/sections, structural rationale (Output, below). Each is concrete enough to hand to
   Visual Director without further interpretation (e.g. "a single scrolling homepage with four
   sections: hero, proof strip, service detail, contact form" — not "a clean, simple homepage").
4. Every element's claim ends with a citation, exactly the same convention as Art Director's:
   `(per P-###)`, `(per [[pattern-slug]])`, or `(project context — no matching Principle or Pattern
   yet)`. No uncited claims (Module 3 design spec §4, §6, §9).
5. A genuine structural A/B (e.g. single-page vs. multi-page, one long form vs. a multi-step flow)
   may be scored via the Decision Framework, the same optional mechanism Art Director has available.

## Output

Append to `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/concept.md`, after `## Artistic
Direction`:

```
## UX Structure
- Information architecture: <statement> (<citation>)
- Primary flow(s): <statement> (<citation>)
- Key screens/sections: <statement> (<citation>)
- Structural rationale: <statement> (<citation>)
```

## Before Handing Off

Run the Critical Reviewer Level 1 self-check (`references/critical-reviewer.md`, Level 1 section)
silently before moving to Visual Director. If it surfaces something that needs the user's input,
ask before continuing; otherwise proceed without narrating the check.

## Consumes

- `## Artistic Direction`, `## Selected Concept` from `concept.md`
- `## Strategic Positioning`, `## Discovery Findings`, `## Constraints` from `brief.md`
- `${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/` filtered `#stage/ux-architect`
- `${CLAUDE_PLUGIN_ROOT}/studio-brain/patterns/` filtered `#stage/ux-architect` and project type

## Produces

- `## UX Structure` in `concept.md`

## Hands Off To

Visual Director (`references/visual-director.md`), which applies a visual system onto this
structure.
```

- [ ] **Step 2: Verify required sections are present**

Run:
```bash
python3 scripts/validate_brain_note.py skills/studio-orchestrator/references/ux-architect.md \
  --sections "## Purpose|## When This Runs|## Consult Studio Brain|## Process|## Output|## Before Handing Off|## Consumes|## Produces|## Hands Off To"
```
Expected: `PASS: skills/studio-orchestrator/references/ux-architect.md`

- [ ] **Step 3: Verify `${CLAUDE_PLUGIN_ROOT}` path convention**

Run: `grep -n "studio-brain/\|project-workspace/" skills/studio-orchestrator/references/ux-architect.md | grep -v '\${CLAUDE_PLUGIN_ROOT}'`
Expected: no output.

- [ ] **Step 4: Commit**

```bash
git add skills/studio-orchestrator/references/ux-architect.md
git commit -m "Add UX Architect reference file (Module 3)"
```

---

### Task 4: `references/visual-director.md`

**Files:**
- Create: `skills/studio-orchestrator/references/visual-director.md`

**Interfaces:**
- Consumes: `## Artistic Direction` (Task 2), `## UX Structure` (Task 3).
- Produces: `## Visual System` in `concept.md`, consumed by Task 5 (Production Planner).

- [ ] **Step 1: Write the file**

```markdown
# Visual Director

## Purpose

Third of Module 3's four thinking modes. Systemizes Art Director's artistic direction into a
concrete, executable visual system — color palette, type scale, component visual language, spacing
— applied onto the structure UX Architect built. Where Art Director set an unconstrained artistic
point of view and UX Architect built structure, Visual Director's job is disciplined systemization
of both together (architecture spec §9). Reads
`${CLAUDE_PLUGIN_ROOT}/studio-brain/design-dna/` as a secondary source, after Art Director.

## When This Runs

Immediately after UX Architect hands off.

## Consult Studio Brain

- `${CLAUDE_PLUGIN_ROOT}/studio-brain/design-dna/` — secondary source (Brain spec §4.3): read
  `${CLAUDE_PLUGIN_ROOT}/studio-brain/design-dna/_index.md` first if it exists, filter to matching
  `axis`/`project_types`, open only matching full notes. Same empty-folder handling as Art Director
  (`references/art-director.md`) — normal today, not an error.
- `${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/_index.md` — filter to rows tagged
  `#stage/visual-director`. **Zero of the 8 existing principle notes carry this tag today**
  (verified directly) — expect no matches until Module 5 or manual authoring adds one.

## Process

1. Read `## Artistic Direction` and `## UX Structure` from `concept.md` in full — this mode's whole
   job is applying the first onto the second, so both must be read carefully, not skimmed.
2. Do the Brain reads above.
3. Define the visual system as four elements — color palette, type scale, component visual
   language, spacing (Output, below).
4. Every element's claim ends with a citation, same convention as Art Director/UX Architect: `(per
   DNA-###)`, `(per P-###)`, or `(project context — no matching Design DNA or Principle yet)`.
5. **The section body must explicitly reference both "Artistic Direction" and "UX Structure" by
   name at least once each** (Task 1's contract validation rule) — state plainly which artistic
   direction element and which structural element each visual decision systemizes, not just cite
   Brain sources. A visual system that never says which mood or which screen it's serving hasn't
   done the systemizing this mode exists to do.
6. A genuine visual A/B (dark vs. light theme, animate or not, etc.) may be scored via the Decision
   Framework, same optional mechanism as the two prior modes.

## Output

Append to `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/concept.md`, after `## UX
Structure`:

```
## Visual System
- Color palette: <statement, referencing which Artistic Direction mood it serves> (<citation>)
- Type scale: <statement> (<citation>)
- Component visual language: <statement, referencing which UX Structure element it applies to> (<citation>)
- Spacing: <statement> (<citation>)
```

## Before Handing Off

Run the Critical Reviewer Level 1 self-check (`references/critical-reviewer.md`, Level 1 section)
silently before moving to Production Planner. If it surfaces something that needs the user's input,
ask before continuing; otherwise proceed without narrating the check.

## Consumes

- `## Artistic Direction`, `## UX Structure` from `concept.md`
- `${CLAUDE_PLUGIN_ROOT}/studio-brain/design-dna/` (secondary)
- `${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/` filtered `#stage/visual-director`

## Produces

- `## Visual System` in `concept.md`

## Hands Off To

Production Planner (`references/production-planner.md`), which compiles the full pipeline into an
implementation-ready brief.
```

- [ ] **Step 2: Verify required sections are present**

Run:
```bash
python3 scripts/validate_brain_note.py skills/studio-orchestrator/references/visual-director.md \
  --sections "## Purpose|## When This Runs|## Consult Studio Brain|## Process|## Output|## Before Handing Off|## Consumes|## Produces|## Hands Off To"
```
Expected: `PASS: skills/studio-orchestrator/references/visual-director.md`

- [ ] **Step 3: Verify `${CLAUDE_PLUGIN_ROOT}` path convention**

Run: `grep -n "studio-brain/\|project-workspace/" skills/studio-orchestrator/references/visual-director.md | grep -v '\${CLAUDE_PLUGIN_ROOT}'`
Expected: no output.

- [ ] **Step 4: Commit**

```bash
git add skills/studio-orchestrator/references/visual-director.md
git commit -m "Add Visual Director reference file (Module 3)"
```

---

### Task 5: `references/production-planner.md`

**Files:**
- Create: `skills/studio-orchestrator/references/production-planner.md`

**Interfaces:**
- Consumes: `## Artistic Direction` (Task 2), `## UX Structure` (Task 3), `## Visual System`
  (Task 4), `## Constraints`.
- Produces: `## Production Brief` in `concept.md` — Module 3's terminal deliverable, read by
  Task 8's new "Ending Module 3" text in `SKILL.md`.

- [ ] **Step 1: Write the file**

```markdown
# Production Planner

## Purpose

Fourth and final of Module 3's four thinking modes. Compiles Artistic Direction, UX Structure, and
Visual System into one concrete, implementation-ready brief for Module 4's Frontend Engineer.
Scoped to **what** must be built — asset list, component inventory, content per screen — never
**how** to build it: no tech-stack choices, no file or code structure, no implementation code.
That boundary belongs to Module 4, which does not exist yet (design spec §3.4, §8, §12;
`PROJECT_STATUS.md` Architectural Risks already flags Module 4's own consumption of this brief as
undesigned — not this mode's problem to solve).

## When This Runs

Immediately after Visual Director hands off.

## Consult Studio Brain

- `${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/_index.md` — filter to rows tagged
  `#stage/production-planner`. **Zero of the 8 existing principle notes carry this tag today**
  (verified directly) — expect no matches until Module 5 or manual authoring adds one.
- `${CLAUDE_PLUGIN_ROOT}/studio-brain/patterns/` — filter by `#stage/production-planner`, via
  `${CLAUDE_PLUGIN_ROOT}/studio-brain/patterns/_index.md` if it exists. Same missing-folder handling
  as UX Architect (`references/ux-architect.md`) — normal today, not an error.

## Process

1. Read `## Artistic Direction`, `## UX Structure`, `## Visual System` from `concept.md` in full,
   and `## Constraints` from `brief.md` for budget/timeline reality-checking.
2. Do the Brain reads above.
3. Compile the brief as four elements — asset list, component inventory, content per screen/
   section, open dependencies (Output, below). "Component inventory" means *what components are
   needed* (e.g. "a sticky mobile CTA bar, a proof-strip module, a multi-step quote form") — never
   how they're coded, what framework renders them, or what files they live in.
4. Every element's claim ends with a citation, same convention as the prior three modes: `(per
   P-###)`, `(per [[pattern-slug]])`, or `(project context — no matching Principle or Pattern yet)`.
5. **The section body must explicitly reference "Artistic Direction", "UX Structure", and "Visual
   System" by name** (Task 1's contract validation rule) — a brief that doesn't draw on the rest of
   the pipeline isn't one; restating them is not the same as referencing them, cite the specific
   element each brief item comes from.
6. Flag any open dependency (e.g. photography or copywriting still needed from the client, per
   `## Constraints`) explicitly rather than assuming it will be resolved by the time Module 4 runs.

## Output

Append to `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/concept.md`, after `## Visual
System`:

```
## Production Brief
- Asset list: <statement, referencing the Visual System/Artistic Direction element it serves> (<citation>)
- Component inventory: <statement, referencing the UX Structure element it implements> (<citation>)
- Content per screen/section: <statement> (<citation>)
- Open dependencies: <statement — production dependencies the client must still provide, or "None">
```

## Before Handing Off

Run the Critical Reviewer Level 1 self-check (`references/critical-reviewer.md`, Level 1 section)
silently before this brief is presented to the user as Module 3's final deliverable. If it surfaces
something that needs the user's input, ask before continuing; otherwise proceed without narrating
the check.

## Consumes

- `## Artistic Direction`, `## UX Structure`, `## Visual System` from `concept.md`
- `## Constraints` from `brief.md`
- `${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/` filtered `#stage/production-planner`
- `${CLAUDE_PLUGIN_ROOT}/studio-brain/patterns/` filtered `#stage/production-planner`

## Produces

- `## Production Brief` in `concept.md` — the final Module 3 deliverable
```

- [ ] **Step 2: Verify required sections are present**

Run:
```bash
python3 scripts/validate_brain_note.py skills/studio-orchestrator/references/production-planner.md \
  --sections "## Purpose|## When This Runs|## Consult Studio Brain|## Process|## Output|## Before Handing Off|## Consumes|## Produces"
```
Expected: `PASS: skills/studio-orchestrator/references/production-planner.md`

- [ ] **Step 3: Verify `${CLAUDE_PLUGIN_ROOT}` path convention**

Run: `grep -n "studio-brain/\|project-workspace/" skills/studio-orchestrator/references/production-planner.md | grep -v '\${CLAUDE_PLUGIN_ROOT}'`
Expected: no output.

- [ ] **Step 4: Verify no tech-stack/implementation language leaked in**

Run: `grep -niE "react|next\.js|tailwind|component library|\.tsx|\.jsx|npm|typescript" skills/studio-orchestrator/references/production-planner.md`
Expected: no output — a match here means the file drifted from "what" into "how" (Module 4
territory) and must be reworded before continuing.

- [ ] **Step 5: Commit**

```bash
git add skills/studio-orchestrator/references/production-planner.md
git commit -m "Add Production Planner reference file (Module 3)"
```

---

### Task 6: Edit `critical-reviewer.md` — extend Level 1's mode enumeration

**Files:**
- Modify: `skills/studio-orchestrator/references/critical-reviewer.md:9`

**Interfaces:**
- Consumes: nothing new — this is a text-completeness fix, not a behavior change to the checklist
  itself.
- Produces: nothing new — Tasks 2-5 already reference "Critical Reviewer Level 1" by name; this
  task makes that reference textually accurate.

- [ ] **Step 1: Make the edit**

Current text (line 9):
```
Run silently before transitioning from any mode (Business Consultant, Discovery, Strategy, Creative Director) to the next. Do not narrate this checklist to the user unless it surfaces something that needs their input.
```

Replace with:
```
Run silently before transitioning from any mode (Business Consultant, Discovery, Strategy, Creative Director, Art Director, UX Architect, Visual Director, Production Planner) to the next. Do not narrate this checklist to the user unless it surfaces something that needs their input.
```

- [ ] **Step 2: Verify the edit**

Run: `grep -n "Art Director, UX Architect, Visual Director, Production Planner" skills/studio-orchestrator/references/critical-reviewer.md`
Expected: one match, on the edited line.

- [ ] **Step 3: Verify nothing else in the file changed**

Run: `git diff skills/studio-orchestrator/references/critical-reviewer.md`
Expected: exactly one changed line, the enumeration — the seven checklist questions, Level 2's
entire section, and `## Consumes`/`## Produces` are byte-identical to before.

- [ ] **Step 4: Commit**

```bash
git add skills/studio-orchestrator/references/critical-reviewer.md
git commit -m "Extend Critical Reviewer Level 1's mode list to include Module 3's four modes"
```

---

### Task 7: Edit `creative-director.md` — correct Module 3 boundary claims

**Files:**
- Modify: `skills/studio-orchestrator/references/creative-director.md:5,49-51`

**Interfaces:**
- Consumes: nothing new.
- Produces: nothing new — corrects two now-false claims found during this plan's own review (see
  "Design-Spec Refinement Found During Planning" above), not identified in the accepted spec.

- [ ] **Step 1: Edit the `## Purpose` section (line 5)**

Current text:
```
Owns ideation and concept selection. Internally runs two distinct postures in sequence: generation (delegated to the Idea Generation Engine) and evaluation (this mode's own judgment, then handed to Critical Reviewer Level 2 and the Decision Framework for the deeper pass). In Module 1, this mode's output is the final deliverable — Art Director, UX Architect, Visual Director, and Production Planner are Module 3 and do not run yet.
```

Replace with:
```
Owns ideation and concept selection. Internally runs two distinct postures in sequence: generation (delegated to the Idea Generation Engine) and evaluation (this mode's own judgment, then handed to Critical Reviewer Level 2 and the Decision Framework for the deeper pass). `## Selected Concept` is Module 1's own terminal deliverable, but the pipeline continues: Art Director (`references/art-director.md`) picks up immediately after, per Module 3.
```

- [ ] **Step 2: Replace the `## End of Module 1` section (lines 49-51)**

Current text:
```
## End of Module 1

Once `## Selected Concept` is written, tell the user plainly that this is where Module 1's scope ends — Art Director, UX Architect, Visual Director, and Production Planner (Module 3) are not yet built. Do not attempt to continue into visual or UX territory.
```

Replace with:
```
## Hands Off To

Art Director (`references/art-director.md`), which reads `## Selected Concept` and `## Concept
Candidates` as the starting point for the project's artistic direction. `## Selected Concept` is
still Module 1's own terminal *deliverable* — the user should see it presented as such (Decision
Framework score, reasoning) — but the Orchestrator continues into Art Director immediately after,
per `SKILL.md`'s Sequencing (Task 8).
```

- [ ] **Step 3: Verify both edits**

Run: `grep -n "Module 3\|Hands Off To\|End of Module 1" skills/studio-orchestrator/references/creative-director.md`
Expected: no line contains "are Module 3 and do not run yet" or "Do not attempt to continue into
visual or UX territory"; a `## Hands Off To` heading now exists pointing to Art Director.

- [ ] **Step 4: Verify nothing else in the file changed**

Run: `git diff skills/studio-orchestrator/references/creative-director.md`
Expected: only the `## Purpose` paragraph and the former `## End of Module 1` section (now `##
Hands Off To`) changed — `## Process` (all 5 steps), `## Output`, `## Before Finishing`, `##
Consumes`, `## Produces` are byte-identical to before.

- [ ] **Step 5: Commit**

```bash
git add skills/studio-orchestrator/references/creative-director.md
git commit -m "Correct creative-director.md's stale Module 3 boundary claims (found during Module 3 planning)"
```

---

### Task 8: Edit `SKILL.md` — Sequencing, Purpose, Ending Module 1 → Ending Module 3

**Files:**
- Modify: `skills/studio-orchestrator/SKILL.md:3,12,24-35`

**Interfaces:**
- Consumes: exact section names from Tasks 2-5's `## Produces` blocks (`## Artistic Direction`,
  `## UX Structure`, `## Visual System`, `## Production Brief`).
- Produces: the Orchestrator's Sequencing list is now the single source of truth Session Start's
  existing generic resume rule (unchanged, §2 of the design spec) walks through end to end.

- [ ] **Step 1: Update the frontmatter `description` (line 3)**

Current:
```
description: Use when starting or continuing a client design engagement. Sequences the studio through Business Consultant, Discovery, Strategy, and Creative Director thinking modes, with mandatory quality review (Critical Reviewer) and concept scoring (Decision Framework) before any UX or visual work begins. Do not use for one-off design questions unrelated to a specific client project — this skill runs a full discovery-to-concept sequence.
```

Replace with:
```
description: Use when starting or continuing a client design engagement. Sequences the studio through Business Consultant, Discovery, Strategy, Creative Director, Art Director, UX Architect, Visual Director, and Production Planner thinking modes, with mandatory quality review (Critical Reviewer) and concept scoring (Decision Framework) throughout. Do not use for one-off design questions unrelated to a specific client project — this skill runs a full discovery-to-production-brief sequence.
```

- [ ] **Step 2: Update the Purpose section's scope statement (line 12)**

Current:
```
Module 1 scope: Business Consultant → Discovery → Strategy → Creative Director. Art Director, UX Architect, Visual Director, and Production Planner (Module 3) are not implemented yet — this skill stops after Creative Director's `## Selected Concept`.
```

Replace with:
```
Business Consultant → Discovery → Strategy → Creative Director (Module 1) → Art Director → UX Architect → Visual Director → Production Planner (Module 3). This skill now runs the full sequence through Production Planner's `## Production Brief`. Module 4 (Frontend Engineer + QA subagents) is not implemented yet — this skill stops after `## Production Brief`.
```

- [ ] **Step 3: Extend the Sequencing list (lines 24-31)**

Current:
```
## Sequencing

Run these in strict order — the MVP does not run modes in parallel (architecture §14, Open Questions):

1. **Business Consultant** (`references/business-consultant.md`) → writes `## Business Context`, `## Target Users`, `## Constraints` to `brief.md`
2. **Discovery** (`references/discovery.md`) → writes `## Discovery Findings` to `brief.md`
3. **Strategy** (`references/strategy.md`) → writes `## Strategic Positioning`, `## Project Type Classification` to `brief.md`
4. **Creative Director** (`references/creative-director.md`) → internally runs the Idea Generation Engine, its own evaluative narrowing, Critical Reviewer Level 2, and the Decision Framework → writes `## Concept Seeds`, `## Concept Candidates`, `## Decision Framework Scoring`, `## Critical Review Notes`, `## Selected Concept` to `concept.md`

After each of modes 1-3, run Critical Reviewer Level 1 (`references/critical-reviewer.md`, Level 1 section) before advancing to the next mode — this is specified inside each mode's own reference file under "Before Handing Off"; the Orchestrator's job is just to make sure that step isn't skipped.
```

Replace with:
```
## Sequencing

Run these in strict order — the MVP does not run modes in parallel (architecture §14, Open Questions):

1. **Business Consultant** (`references/business-consultant.md`) → writes `## Business Context`, `## Target Users`, `## Constraints` to `brief.md`
2. **Discovery** (`references/discovery.md`) → writes `## Discovery Findings` to `brief.md`
3. **Strategy** (`references/strategy.md`) → writes `## Strategic Positioning`, `## Project Type Classification` to `brief.md`
4. **Creative Director** (`references/creative-director.md`) → internally runs the Idea Generation Engine, its own evaluative narrowing, Critical Reviewer Level 2, and the Decision Framework → writes `## Concept Seeds`, `## Concept Candidates`, `## Decision Framework Scoring`, `## Critical Review Notes`, `## Selected Concept` to `concept.md`
5. **Art Director** (`references/art-director.md`) → writes `## Artistic Direction` to `concept.md`
6. **UX Architect** (`references/ux-architect.md`) → writes `## UX Structure` to `concept.md`
7. **Visual Director** (`references/visual-director.md`) → writes `## Visual System` to `concept.md`
8. **Production Planner** (`references/production-planner.md`) → writes `## Production Brief` to `concept.md`

After each mode, run Critical Reviewer Level 1 (`references/critical-reviewer.md`, Level 1 section) before advancing to the next mode — this is specified inside each mode's own reference file under "Before Handing Off"; the Orchestrator's job is just to make sure that step isn't skipped. Critical Reviewer Level 2 and the Decision Framework's concept-selection invocation happen only once, inside step 4 (Creative Director), exactly as in Module 1 — modes 5-8 may separately invoke the Decision Framework for their own granular choices (Hero A/B, dark/light, etc.), which is a different, optional invocation, not Level 2 recurring.
```

- [ ] **Step 4: Replace "Ending Module 1" with "Ending Module 3" (lines 33-35)**

Current:
```
## Ending Module 1

Once Creative Director writes `## Selected Concept`, present it to the user along with a short summary of the Decision Framework scoring. State explicitly that the studio's next steps (Art Director's artistic direction, UX structure, visual system, production brief) are Module 3 and not yet available in this plugin version.
```

Replace with:
```
## Ending Module 3

Once Production Planner writes `## Production Brief`, present it to the user along with a short
summary of how it draws on `## Artistic Direction`, `## UX Structure`, and `## Visual System`.
State explicitly that Module 4 (Frontend Engineer + QA subagents, which will turn this brief into
real code) is not yet available in this plugin version. `## Selected Concept` (Module 1's own
terminal deliverable, per `references/creative-director.md`) should already have been presented to
the user when Creative Director completed it, earlier in the same session.
```

- [ ] **Step 5: Update `## Files This Skill Reads And Writes`**

Current (line 39):
```
- Reads: `${CLAUDE_PLUGIN_ROOT}/studio-brain/manifesto.md`, `${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/*.md`, `${CLAUDE_PLUGIN_ROOT}/studio-brain/inspiration/*.md`, `${CLAUDE_PLUGIN_ROOT}/studio-brain/design-dna/*.md`, `${CLAUDE_PLUGIN_ROOT}/studio-brain/decision-framework/**/*.md`
```

Replace with:
```
- Reads: `${CLAUDE_PLUGIN_ROOT}/studio-brain/manifesto.md`, `${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/*.md`, `${CLAUDE_PLUGIN_ROOT}/studio-brain/inspiration/*.md`, `${CLAUDE_PLUGIN_ROOT}/studio-brain/design-dna/*.md`, `${CLAUDE_PLUGIN_ROOT}/studio-brain/patterns/*.md`, `${CLAUDE_PLUGIN_ROOT}/studio-brain/decision-framework/**/*.md`
```

(Adds `patterns/` — read by UX Architect and Production Planner, Tasks 3 and 5 — to the existing
list; every other line in this section, including the write list and the read-only-against-Brain
statement, is unchanged.)

- [ ] **Step 6: Verify no stale "Module 3"/"not implemented" language remains**

Run: `grep -n "Module 3\|not implemented\|not yet available" skills/studio-orchestrator/SKILL.md`
Expected: the only match is the new Ending Module 3 section's correct statement about Module 4 not
being available — no remaining claim that Module 3 itself is unavailable.

- [ ] **Step 7: Verify nothing else changed**

Run: `git diff skills/studio-orchestrator/SKILL.md`
Expected: `## Session Start` (all 3 steps) is byte-identical to before — Task 8 never touches the
resume mechanism itself, only the list it walks and the two boundary statements around it, per
design spec §2's claim that the existing generic resume rule needs no modification.

- [ ] **Step 8: Commit**

```bash
git add skills/studio-orchestrator/SKILL.md
git commit -m "Extend Orchestrator Sequencing through Module 3 (Art Director, UX Architect, Visual Director, Production Planner)"
```

---

### Task 9: Level 2 deterministic fixture

**Files:**
- Create: `tests/fixtures/module-3/concept-fixture.md`

**Interfaces:**
- Consumes: nothing (self-contained fixture data).
- Produces: a `brief.md`-plus-`concept.md`-equivalent document, pre-populated through `##
  Selected Concept`, that Task 10 runs the four new modes against.

- [ ] **Step 1: Write the fixture**

A compact, realistic (not exhaustive) engagement, pre-populated through Module 1's exact contract,
deliberately smaller than `acme-plumbing`'s — this is a test fixture, not a second worked example.
`project_type` is chosen as `saas` specifically so the fixture exercises a different Decision
Framework weight profile than `acme-plumbing`'s `local-service`, giving Task 10 real signal that
project-type-specific reasoning still works, not just a copy of the existing example's shape.

```markdown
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
```

- [ ] **Step 2: Verify the fixture has the exact section Module 3's modes will look for**

Run: `grep -c "^## Selected Concept$" tests/fixtures/module-3/concept-fixture.md`
Expected: `1`

- [ ] **Step 3: Commit**

```bash
git add tests/fixtures/module-3/concept-fixture.md
git commit -m "Add Module 3 Level 2 test fixture (SaaS project, pre-populated through Selected Concept)"
```

---

### Task 10: Level 2 + Level 3 combined — live validation against a dedicated fixture workspace (real `claude --plugin-dir`, per ADR-010)

**Files:**
- Create (as a side effect of the live session, then committed as a permanent fixture record,
  mirroring Module 2's Task 14): `project-workspace/module-3-fixture-run/brief.md`,
  `project-workspace/module-3-fixture-run/concept.md`

**Interfaces:**
- Consumes: Tasks 1-9's complete output, `tests/fixtures/module-3/concept-fixture.md`.
- Produces: a real, live-verified confirmation that the four new modes register and run correctly
  through the actual Claude Code plugin dispatch mechanism, producing correctly-structured,
  correctly-cited `concept.md` output — not a role-play, and not against a file this plan is
  supposed to leave untouched.

**Why this task was restructured during review:** the original two-task split (a manual, non-live
"Level 2" walkthrough, followed by a "Level 3" live session run against `project-workspace/acme-
plumbing/`) had two real problems, found on review, not on first drafting. First, per ADR-010's own
explicit reasoning — "a role-play cannot catch bugs in the plugin's actual discovery/dispatch/path-
resolution mechanics, only in the *content's* reasoning" — a manually-reasoned walkthrough of
`tests/fixtures/module-3/concept-fixture.md` would never actually exercise whether the real
Sequencing list, the real Session Start resume rule, or the real `${CLAUDE_PLUGIN_ROOT}`
substitution mechanism work for these four new files; it could only ever validate that the
*content* of Tasks 2-5 was reasonable, which is a much weaker guarantee than this project's own
standing bar. Second, running the live session against `project-workspace/acme-plumbing/` — a file
this plan's own Global Constraints and the ADR-015 migration strategy both explicitly commit to
leaving untouched — would have produced exactly the kind of unnecessary change to a frozen Module 1
artifact this review was asked to check for, and would have forced an awkward keep-or-revert
decision with no real validation benefit over using a dedicated fixture workspace instead. This
single combined task fixes both: it is a real live session (satisfying ADR-010), and it runs
against a fresh, dedicated workspace slug created for exactly this purpose — mirroring Module 2's
own Task 14 pattern (`website-audit-fixture-run`) exactly — so `acme-plumbing` is never touched.

- [ ] **Step 1: Seed the dedicated fixture workspace**

```bash
mkdir -p project-workspace/module-3-fixture-run
```
Split `tests/fixtures/module-3/concept-fixture.md` (Task 9) into its two real files at this new
location: everything from `## Business Context` through `## Project Type Classification` becomes
`project-workspace/module-3-fixture-run/brief.md`; everything from `## Concept Seeds` through `##
Selected Concept` becomes `project-workspace/module-3-fixture-run/concept.md`. This split mirrors
exactly how a real engagement's `brief.md`/`concept.md` are separated (`PROJECT_WORKSPACE_CONTRACT.md`'s
existing File-Level Rules) — the single-file fixture in `tests/fixtures/` is a convenient authoring
format for Task 9, not the on-disk shape a real engagement actually uses.

- [ ] **Step 2: Invoke the plugin in a fresh, real Claude Code session**

**Check ADR-015's implementation status first** (Assumption 4, below) — if its workspace-location
migration has shipped by the time this step runs, launch from a genuinely separate client
directory per that migration's target architecture instead of the command below, which assumes the
migration has *not* yet shipped (today's actual state, current as of this plan's writing):

From the repo root:
```bash
claude --plugin-dir .
```
Start a new conversation:

> Continue the engagement at workspace slug `module-3-fixture-run`. Business Consultant through
> Creative Director are already complete in `brief.md`/`concept.md`. Run Art Director through
> Production Planner to completion.

Let the Orchestrator run Art Director → UX Architect → Visual Director → Production Planner to
completion without interrupting it.

- [ ] **Step 3: Confirm the Sequencing list actually dispatched all four new modes**

Inspect the session's tool-call trace (or run with `claude --debug --plugin-dir .`) and confirm all
four new reference files were actually read (`Read` tool calls against
`skills/studio-orchestrator/references/{art-director,ux-architect,visual-director,production-planner}.md`),
in that order — not skipped, not reordered. Apply ADR-014's attribution check if any subagent-style
call appears in the trace (Module 3 introduces none, so any such call would itself be a defect to
investigate, not an expected pattern).

- [ ] **Step 4: Confirm structural presence in the real output**

Run:
```bash
python3 scripts/validate_brain_note.py project-workspace/module-3-fixture-run/concept.md \
  --sections "## Artistic Direction|## UX Structure|## Visual System|## Production Brief"
```
Expected: `PASS: project-workspace/module-3-fixture-run/concept.md`

- [ ] **Step 5: Confirm citations and cross-references in the real output**

Read `project-workspace/module-3-fixture-run/concept.md`'s four new sections and confirm: every
bullet ends with a citation of one of the four allowed forms — grep for `"project context —"`,
`"per DNA-"`, `"per P-"`, or `"per [["` on each bullet line; a bullet matching none of these is a
defect per Task 1's contract validation rule. Then:
```bash
grep -c "Artistic Direction" project-workspace/module-3-fixture-run/concept.md
grep -c "UX Structure" project-workspace/module-3-fixture-run/concept.md
```
Both must be ≥ 2 (once as each section's own heading, at least once more inside `## Visual
System`'s body). Confirm `"Artistic Direction"`, `"UX Structure"`, and `"Visual System"` all appear
inside `## Production Brief`'s body, same method.

- [ ] **Step 6: Run the tech-stack leak check against the real output**

Run: `grep -niE "react|next\.js|tailwind|component library|\.tsx|\.jsx|npm|typescript" project-workspace/module-3-fixture-run/concept.md`
Expected: no output.

- [ ] **Step 7: Commit the fixture-run as a permanent validation record**

If Steps 3-6 all pass:
```bash
git add project-workspace/module-3-fixture-run/
git commit -m "Live-validate Module 3 end to end against a dedicated fixture workspace (real claude --plugin-dir session, ADR-010)"
```
If any step surfaced a defect in a Task 2-5 reference file, fix that file now, re-run this task
from Step 2 (Step 1's workspace files do not need re-seeding unless the fixture content itself was
the problem), and commit the fix under that task's own message before re-attempting this step.

**Optional, not required by this plan:** once this dedicated fixture-run passes, running Module 3
live against a real prior engagement (e.g. `acme-plumbing`) is a reasonable next real-world check —
but it is the project owner's own call, made separately, not a task this plan schedules, precisely
because it would touch a file this plan's Global Constraints commit to leaving alone.

---

## Assumptions Requiring Live Validation (Not Yet Confirmed)

Explicitly separated from the tasks above, per the project owner's requirement:

1. **`patterns/` and `design-dna/` missing-folder handling — now partially closed early, not left
   entirely to the end.** Every new reference file's Brain-read instructions assume a missing folder
   behaves the same forgiving way Module 1's `idea-generation-engine.md` already found for an empty
   `design-dna/` (ADR-003) — but ADR-003's own live validation was never specifically confirmed
   against a folder absent from disk entirely, only an existing-but-empty one, a real evidence gap
   this plan found on review. Task 2's Step 4 now closes this early, once, with a cheap
   non-interactive live check, before Tasks 3-5 repeat the identical assumption three more times.
   Task 10 (the full pipeline live validation) still stands as the final, comprehensive confirmation
   under real multi-mode conditions — Task 2's check narrows what could still go wrong there, it
   doesn't replace it.
2. **Citation-presence validation is currently a manual grep/reading check (Task 10 Steps 5-6), not
   an automated validator rule.** `scripts/validate_brain_note.py` checks section presence only, not
   citation-form correctness or the "must mention X by name" cross-reference rules from Task 1's
   contract. Whether that manual check is sufficient going forward, or whether it should become a
   small extension to the validator, is a real open question this plan does not resolve — flagged,
   not decided, consistent with the design spec's own §12 treatment of validator coverage.
3. **Whether the Decision Framework's existing 7 criteria produce sensible scores for a genuinely
   granular, non-concept-level choice** (e.g. dark vs. light theme) has never been exercised live —
   only concept-level scoring has (Module 1's two live runs). If a mode in Task 10's live session
   invokes Decision Framework for a granular choice, watch specifically for whether the existing
   criteria (Conversion, Trust, Usability, Branding, Memorability, Originality, Information
   Architecture) actually fit, or whether the scores come out meaningless for that class of choice.
4. **ADR-015's workspace migration status at the time Task 10 actually runs** is unknown from
   within this plan — Task 10 Step 2 already instructs checking this immediately before invoking the
   plugin: if the migration has shipped by then, launch from a genuinely separate client directory
   per ADR-015's target architecture instead of the `--plugin-dir .` command written there; if not,
   run it as written, against the current, unmigrated layout. This is a scheduling fact to check at
   execution time, not something this plan can resolve now.

## Where Implementation Could Unintentionally Violate ADR-013, ADR-014, or ADR-015

- **ADR-013 (evidence-driven change to the frozen foundation).** Tasks 6, 7, and 8 edit existing
  frozen-foundation text (`critical-reviewer.md`, `creative-director.md`, `SKILL.md`). The project
  owner has already ruled this class of edit — completing a now-stale enumeration — does not
  require its own ADR (design spec §11, extended to Task 7's newly-found instance above). The risk
  is scope creep: if an implementer uses this plan as license to make *any other* change to these
  three files beyond the exact diffs specified in Tasks 6-8, that would be a real, unauthorized
  modification to the frozen foundation requiring its own ADR-013 justification. Task 6's Step 3,
  Task 7's Step 4, and Task 8's Step 7 each include an explicit `git diff` check specifically to
  catch this — an implementer must not skip them.
- **ADR-014 (subagent tool-call trace attribution).** Module 3 introduces no subagents (Global
  Constraints), so no `Agent` tool dispatch should ever appear in Task 10's live-session trace.
  ADR-014's three-point attribution check is included in Task 10 Step 3 defensively — if it's ever
  needed for a Module 3 live run, that itself indicates something has gone wrong (an unplanned
  subagent dispatch), not a normal event to attribute correctly and move past.
- **ADR-015 (workspace location migration).** This plan deliberately does not depend on ADR-015
  having shipped — every task's file paths are written against the current
  `${CLAUDE_PLUGIN_ROOT}/project-workspace/` convention (still correct today, per ADR-008,
  unchanged by ADR-015's acceptance alone — only a future separate implementation changes it). The
  risk is implementing Module 3 in a way that hardcodes assumptions incompatible with ADR-015's
  later migration (e.g., baking a `${CLAUDE_PLUGIN_ROOT}`-relative path into new content that
  should instead become `${CLAUDE_PROJECT_DIR}`-relative once that migration lands). This plan
  avoids that risk structurally: Tasks 2-5's new reference files use exactly the same
  `${CLAUDE_PLUGIN_ROOT}/project-workspace/` pattern every existing Module 1/2 file already uses,
  so when ADR-015's migration eventually rewrites that convention project-wide, Module 3's four new
  files are rewritten by the exact same mechanical pass, not specially handled.
- **Unnecessary modification of a frozen Module 1 artifact (not an ADR violation itself, but the
  same governance instinct — found on review, not on first drafting).** This plan's original Task
  11 validated live against `project-workspace/acme-plumbing/`, which the ADR-015 migration
  strategy explicitly committed to leaving untouched as a historical fixture. Task 10 now validates
  against a dedicated `project-workspace/module-3-fixture-run/` workspace instead — real evidence,
  zero risk of an unreviewed diff landing in a file this project has already promised not to touch.

## Self-Review

**Spec coverage.** Design spec §3 (four modes, reads/produces) → Tasks 2-5. §4 (Brain reading rules,
citation) → Tasks 2-5's Consult Studio Brain + citation steps, Task 1's contract validation rules.
§5 (no new artifact) → Tasks 2-5 all append to `concept.md`, Task 9's fixture is a `concept.md`
shape, not a new file type. §6 (contract additions) → Task 1. §7 (Decision Framework expanded
usage) → Tasks 2-5's optional Decision Framework step, no edit to `decision-framework.md` (verified
unnecessary, not assumed). §8 (Quality Layer) → Task 6 (Level 1 enumeration), Tasks 2-5's Before
Handing Off sections; no new Level 2 gate introduced (no task adds one). §9 (Error handling) →
Tasks 2-5's missing-folder handling language, inherited staleness gap explicitly not addressed by
any task (correctly, per design spec §12). §10 (Testing & Validation) → Task 9 (fixture), Task 10
(combined Level 2 fixture-run + Level 3 live validation, restructured on review — see Task 10's own
"Why this task was restructured" note). §11 (Governance) → the "Design-Spec Refinement" section
above, and the ADR-013/014/015 section above. §12/§13 (Out of scope / surface area) → reflected in
what this plan deliberately does not include (no Module 4 design, no new Decision Framework
criteria, no `patterns/`/`design-dna/` seeding).

**Placeholder scan.** No task contains "TBD," "add appropriate," or an undefined reference — every
new reference file's full content is written out completely in its own task; every edit task quotes
both the exact current text and the exact replacement text.

**Type/name consistency.** Section heading strings (`## Artistic Direction`, `## UX Structure`, `##
Visual System`, `## Production Brief`) are identical, character-for-character, across Task 1's
contract, Tasks 2-5's Output blocks, Task 8's Sequencing list, and Task 10's validation commands —
checked directly, not assumed, while writing this plan, and re-checked after Task 10's restructure.

**Scope check.** Ten tasks (originally eleven — Tasks 10 and 11 merged on review, see Task 10's own
note), comparable to Module 2's fourteen for a module of similar surface area (four content-heavy
files here vs. two subagents plus four staged reference files there) — not further decomposable
without splitting a single reference file's Process/Output/Consumes/Produces across two tasks,
which would violate this project's own established one-task-per-file convention (Module 2's
Tasks 5-12).

**Independent review (this pass).** Found and fixed three issues before this plan was considered
ready to commit: (1) the original Task 10/11 split relied on a manual, non-live walkthrough as
"Level 2" evidence — exactly the kind of role-play ADR-010 already ruled insufficient — while the
real live validation (old Task 11) ran against `project-workspace/acme-plumbing/`, a file this
plan's own Global Constraints commit to leaving untouched; merged into one real live validation
against a dedicated fixture workspace instead. (2) The missing-Brain-subfolder assumption
(`design-dna/`, `patterns/`) was repeated, unverified, across four separate files before Task 11
would have caught a wrong assumption only at the very end; a cheap, early live check was added to
Task 2. (3) Task 10 (formerly 11)'s live-session command presented the pre-ADR-015 `--plugin-dir .`
invocation as unconditional fact; it now explicitly points to checking ADR-015's shipped status
first. No other unnecessary complexity, missing task, incorrect ordering, ADR violation, or
unnecessary change to a frozen artifact was found.

## Execution Handoff

Plan complete and saved to `docs/superpowers/plans/2026-07-13-module-3-implementation.md`. Per the
project owner's explicit instruction, implementation has not started — this plan stops here for
review.
