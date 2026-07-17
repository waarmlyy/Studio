# Design Architect Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the Design Architect skill — a new standalone skill, auto-invoked by
`studio-orchestrator` immediately after Production Planner completes, that turns Module 3's
creative intent into a complete, deterministic Implementation Specification, so that Module 4
(Frontend Engineer) never has to invent a design decision of its own.

**Architecture:** Six-stage pipeline (Setup/Preconditions → Direction Generation → User Selection →
Implementation Specification Generation → Design QA Gate → Handoff), implemented as five reference
files plus one entry-point `SKILL.md`, mirroring Module 4's proven shape. Stage 4 (Spec Generation)
writes the draft `implementation-specification.md`; Design QA Gate reviews it from disk; Handoff
finalizes the terminal `Status`. No new subagent — Direction Generation uses `WebSearch`/`WebFetch`
directly. One additive Sequencing step is appended to `studio-orchestrator/SKILL.md`.

**Tech Stack:** Markdown skill/reference files (Claude Code plugin conventions,
`${CLAUDE_PLUGIN_ROOT}` path convention), Python 3 (structural validator, stdlib only —
`argparse`/`re`/`os`/`sys`, matching every existing validator in this repo).

## Global Constraints

- Design spec: `docs/superpowers/specs/2026-07-16-design-architect-design.md` (frozen, commit
  `d5b31ed`) — every task below implements one or more of its sections; exact values (Status enum
  strings, field names, section headers) are copied verbatim from it, never paraphrased.
- Module 1, Module 2, Module 3, and the current Module 4 (`agents/frontend-implementer.md`,
  `skills/frontend-engineer/`, PR #2) are **frozen** — this plan touches none of their files except
  the one explicitly agreed exception: appending (never editing existing text of) a Sequencing step
  to `studio-orchestrator/SKILL.md` (spec §2, §20, §23).
- `${CLAUDE_PLUGIN_ROOT}` path convention (ADR-008) — every path in every new file uses this
  prefix, never a bare relative path.
- Status enum is a **closed three-value set**, byte-identical everywhere it appears (design spec
  §16): `Insufficient input — returned to Module 3` | `QA exhausted — escalated to user` |
  `Approved — Implementation Specification delivered`.
- Live validation (ADR-010) is required before this plan is considered complete — no manual
  role-play as proof; real `claude --plugin-dir` sessions only (Tasks 12–13).
- One commit per task, working tree clean before starting the next task (this project's established
  discipline for both Module 3 and Module 4).

---

### Task 1: `docs/PROJECT_WORKSPACE_CONTRACT.md` — `implementation-specification.md` contract

**Files:**
- Modify: `docs/PROJECT_WORKSPACE_CONTRACT.md` (append only — no existing text edited)

**Interfaces:**
- Produces: the exact `## Implementation Specification` file format (header fields, per-Status
  required sections, the seventeen possible `##`-level sections) that every later task (2–9) must
  match byte-for-byte. This is the single source of truth for every other task's exact section
  names and field names.

- [ ] **Step 1: Read the end of the file to find the insertion point**

Run:
```bash
tail -30 docs/PROJECT_WORKSPACE_CONTRACT.md
```
Expected: the file's last content is the existing `## File-Level Rules — implementation-report.md`
/ `implementation-report.md Sections` block (Module 4's contract addition, present only on the
`module-4-frontend-engineer` branch — if this plan is executed before PR #2 merges, work on a
worktree branched from `master`, where the file instead ends after `## report.md Sections` /
`### \`## Website Audit Report\``; append after whatever the file's actual current last section is).

- [ ] **Step 2: Append the new file-level rules and section contract**

Append this exact text to the end of the file:

```markdown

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
```

- [ ] **Step 3: Verify insertion landed correctly**

Run:
```bash
tail -5 docs/PROJECT_WORKSPACE_CONTRACT.md
```
Expected: the file's last line is the `Content & Microcopy Specification is present as its own
section...` bullet, followed by nothing else.

Run:
```bash
diff <(git show HEAD:docs/PROJECT_WORKSPACE_CONTRACT.md) docs/PROJECT_WORKSPACE_CONTRACT.md | grep '^[<]' | wc -l
```
Expected: `0` — a pure append, no existing line changed or removed.

- [ ] **Step 4: Commit**

```bash
git add docs/PROJECT_WORKSPACE_CONTRACT.md
git commit -m "Add implementation-specification.md contract to PROJECT_WORKSPACE_CONTRACT.md"
```

---

### Task 2: `skills/design-architect/references/setup.md`

**Files:**
- Create: `skills/design-architect/references/setup.md`

**Interfaces:**
- Consumes: `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/brief.md`,
  `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/concept.md`'s `## Artistic Direction`,
  `## UX Structure`, `## Visual System`, `## Production Brief` — same four sections Module 4's own
  Setup reads, matching the design spec §3 boundary exactly.
- Produces (pass): the loaded blueprint, in context, for Direction Generation (Task 3).
- Produces (reject): a structured gap list handed to Handoff (Task 6), becoming
  `## Missing Information` with `Status: Insufficient input — returned to Module 3`.

- [ ] **Step 1: Write the file**

```markdown
# Setup / Preconditions

## Purpose

First stage of `design-architect` (design spec §6) — combines a mechanical check (do Module 3's
four sections exist) with a judgment call (is there *enough* information across them to produce a
high-quality set of creative directions). Unlike Module 4's purely mechanical Setup, this stage
cannot fail silently: every rejection is a structured, actionable report (design spec §5's stated
departure from Module 4's shape).

## When This Runs

First, immediately when `studio-orchestrator`'s Sequencing invokes this skill after Production
Planner completes (design spec §2).

## Process

1. Resolve `client-slug` from the ongoing conversation — this stage runs in the same session
   Production Planner just finished in, so it should already be known; ask only if genuinely
   ambiguous.
2. Check `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/concept.md` contains all four of:
   `## Artistic Direction`, `## UX Structure`, `## Visual System`, `## Production Brief`.
   - **Any missing:** this alone is enough to reject — proceed to Step 4 with a gap entry per
     missing section (`Depends on: Direction Generation`, `How to resolve: complete Module 3's
     remaining thinking modes`).
   - **All present:** continue to Step 3.
3. Read all four sections in full, plus `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/brief.md`,
   into context. Reason about whether each section carries enough **specific, concrete** content —
   not just presence — for Direction Generation to produce strategically distinct, defensible
   directions (design spec §7). This is a judgment call, not a mechanical check — the same
   discipline Module 4's Blueprint Gate applies to implementation-readiness, applied here one stage
   earlier, to creative-direction-readiness. Examples of a real gap: `## Artistic Direction` names a
   mood in one vague adjective with no rhythm, hierarchy, or metaphor context; `## Visual System`
   names a color without any strategy for how it's used; `## Production Brief`'s component
   inventory is present but has no stated business goal for what any of it should accomplish.
   Examples that are **not** gaps: a section that is concrete and specific but simply spare (a small
   business with a genuinely small site) — thinness caused by an honestly small scope is not the
   same defect as thinness caused by missing reasoning.
4. If any gap is found (structural or judgment-based): stop here. Do not invoke Direction
   Generation. Hand Handoff a structured gap list — for each gap: what is missing, why this
   module's work specifically requires it, which downstream stage depends on it (always "Direction
   Generation" for a content gap, since that is the first stage that needs the material), and how
   the user can resolve it (usually: return to the relevant Module 3 mode and add the missing
   specificity).
5. If no gap is found: continue directly to Direction Generation (`references/direction-generation.md`)
   in the same turn.

## Output

A decision, not a file write — matching Handoff's exclusive write ownership (design spec §5, §15):
either **pass** (continue to Direction Generation) or **reject**, handing Handoff a structured gap
list that becomes `## Missing Information` with `Status: Insufficient input — returned to Module 3`.

## Consumes

- `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/brief.md` (full)
- `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/concept.md`'s `## Artistic Direction`, `##
  UX Structure`, `## Visual System`, `## Production Brief`

## Produces

- Nothing on disk. Passes the loaded blueprint forward to Direction Generation
  (`references/direction-generation.md`) in the same conversation, or a gap list forward to Handoff
  (`references/handoff.md`) on rejection.
```

- [ ] **Step 2: Verify required sections are present**

Run:
```bash
python3 scripts/validate_brain_note.py skills/design-architect/references/setup.md \
  --sections "## Purpose|## When This Runs|## Process|## Output|## Consumes|## Produces"
```
Expected: `PASS: skills/design-architect/references/setup.md`

- [ ] **Step 3: Verify `${CLAUDE_PLUGIN_ROOT}` path convention**

Run:
```bash
grep -n '\$CLAUDE_PLUGIN_ROOT\|project-workspace' skills/design-architect/references/setup.md | grep -v '\${CLAUDE_PLUGIN_ROOT}'
```
Expected: no output (every path reference uses the `${CLAUDE_PLUGIN_ROOT}` prefix).

- [ ] **Step 4: Commit**

```bash
git add skills/design-architect/references/setup.md
git commit -m "Add Design Architect Setup/Preconditions reference file"
```

---

### Task 3: `skills/design-architect/references/direction-generation.md`

**Files:**
- Create: `skills/design-architect/references/direction-generation.md`

**Interfaces:**
- Consumes: the blueprint loaded by Setup (Task 2).
- Produces: a selected direction (name + full per-direction detail), consumed by Implementation
  Specification Generation (Task 4) as its sole input alongside the raw blueprint.

- [ ] **Step 1: Write the file**

```markdown
# Direction Generation

## Purpose

Second stage of `design-architect` (design spec §7) — the creative heart of the pipeline. Generates
several strategically distinct creative directions from Module 3's constraints, each a defensible,
evidence-backed argument, then pauses for the user to choose exactly one (User Selection, design
spec §8) before any implementation-specification work begins.

## When This Runs

Immediately after Setup passes (`references/setup.md`).

## Process

1. **Generate 4–6 directions, quality over quantity.** Each must represent a genuinely different
   product strategy — never differing only by color, typography, or decorative skin (e.g. Premium
   Editorial, Trust-focused Corporate, Conversion-first SaaS, Luxury Minimal, Emotional
   Storytelling, Interactive Experience — illustrative examples, not a fixed taxonomy). If the
   business genuinely supports only three meaningfully distinct strategies, generate three —
   padding to a target count with near-duplicates is a defect, not thoroughness.
2. For every direction, write out, as a defensible argument rather than a description: design
   philosophy, target audience, emotional impression, visual language, art direction, color
   strategy, typography strategy, layout philosophy, component philosophy, motion philosophy, UX
   principles, conversion strengths, weaknesses/tradeoffs, suggested imagery/illustration/iconography
   style, suggested component libraries, suggested animation style, and real-world references — and
   explicitly answer: why this direction, why for this audience, why better than the obvious
   alternative, what business problem it solves, what risk it introduces, and how it builds trust,
   reduces friction, guides attention, and supports conversion. A direction with no conversion
   rationale never receives the top recommendation, however visually strong.
3. **Gather evidence, fixed priority order, never reordered:**
   - **Real-world references (primary).** Use `WebSearch`/`WebFetch` directly — no subagent — to
     find real websites, sections, interactions, animations, typography, palettes, and component
     libraries that actually exist. For every reference state: what exactly is being referenced,
     why it works, what principle is being borrowed, and what should explicitly *not* be copied.
   - **Component ecosystem recommendations.** Tier every recommendation as **mandatory** (shadcn/ui —
     what Module 4 can build today), **preferred** (e.g. 21st.dev), or **optional** (e.g. Magic UI,
     Aceternity UI, Origin UI) — state why it fits, why an alternative is worse, expected
     UX/conversion impact, and implementation complexity, for every recommendation regardless of
     tier.
   - **AI-generated moodboards (optional).** Atmosphere/color/lighting/composition only — never a
     substitute for the two evidence layers above.
   Cite every reference as `(verified: <source>)` when it came from an actual search/fetch this
   turn, or `(internal knowledge, unverified)` when it did not — never claim verification that
   didn't happen. If a search tool is unavailable in this session, continue on internal knowledge
   and say so plainly.
4. **Generate proactive interaction ideas even when not asked** — this is one of this stage's
   highest-value capabilities. For every idea (e.g. a before/after scroll transformation, a
   product-reveal interaction, a storytelling section, premium hover interactions), state: why it
   improves UX, why it fits this business, expected conversion impact, implementation complexity,
   maintenance complexity, performance impact, accessibility considerations, and a recommendation
   level (Recommended / Optional / Experimental).
5. **Synthesize, don't imitate** — real-world references inspire the solution; they never define
   it. The goal is something recognizably original while remaining grounded in proven,
   evidence-backed patterns.
6. Present all directions to the user and explicitly ask them to select exactly one. This is a hard
   architectural boundary (design spec §8) — no implementation-specification work, not even
   preliminary, begins before this selection.
   - **If the user selects one:** the selection is now frozen — continue to Implementation
     Specification Generation (`references/spec-generation.md`) with that direction's full detail.
   - **If the user finds none acceptable:** this is not a failure — regenerate the direction set
     once, incorporating the user's explicit feedback about what was wrong with the prior set
     (bounded to one regeneration round). If the user still selects nothing after that, stop and
     wait for explicit guidance — do not force a choice or loop further.

## Output

A decision plus content, not a file write (design spec §5 — only Implementation Specification
Generation and Handoff write to disk): the frozen selected direction, in full, passed forward in
context.

## Consumes

- The blueprint loaded by Setup (`## Artistic Direction`, `## UX Structure`, `## Visual System`,
  `## Production Brief`)

## Produces

- The user-selected direction (name + full per-direction detail from Step 2), consumed by
  Implementation Specification Generation (`references/spec-generation.md`).
```

- [ ] **Step 2: Verify required sections are present**

Run:
```bash
python3 scripts/validate_brain_note.py skills/design-architect/references/direction-generation.md \
  --sections "## Purpose|## When This Runs|## Process|## Output|## Consumes|## Produces"
```
Expected: `PASS: skills/design-architect/references/direction-generation.md`

- [ ] **Step 3: Verify no dedicated subagent is referenced** (design spec §7 mechanism decision)

Run:
```bash
grep -in "dispatch\|subagent\|Task tool" skills/design-architect/references/direction-generation.md | grep -v "no subagent"
```
Expected: no output. (The file's own Process text legitimately contains the phrase "no subagent" —
Step 1's mandated content explicitly states this stage uses `WebSearch`/`WebFetch` directly instead
of one — so a bare `grep -in "dispatch\|subagent\|Task tool"` always matches that one explanatory
line; the second `grep -v "no subagent"` filters exactly that legitimate mention while still
catching any real dispatch language, e.g. "dispatch a subagent" or "use the Task tool".)

- [ ] **Step 4: Commit**

```bash
git add skills/design-architect/references/direction-generation.md
git commit -m "Add Design Architect Direction Generation reference file"
```

---

### Task 4: `skills/design-architect/references/spec-generation.md`

**Files:**
- Create: `skills/design-architect/references/spec-generation.md`

**Interfaces:**
- Consumes: the selected direction from Direction Generation (Task 3); on a correction pass, the
  specific findings named by Design QA Gate (Task 5).
- Produces: the full draft `implementation-specification.md`, written to disk with a provisional
  `Status`, consumed by Design QA Gate (Task 5) — the exact fourteen-section format from Task 1.

- [ ] **Step 1: Write the file**

```markdown
# Implementation Specification Generation

## Purpose

Fourth stage of `design-architect` (design spec §9) — transforms the user-selected direction into a
complete, deterministic Implementation Specification, and writes it to disk as a full draft so
Design QA Gate always reviews the exact artifact that exists on disk, never an in-memory version
(design spec §5, §9, §13 — the fix for this pipeline's own internal-consistency review finding).

## When This Runs

Immediately after User Selection freezes a direction (`references/direction-generation.md`, Step 6).
Re-runs, on the same draft file, whenever Design QA Gate (`references/design-qa-gate.md`) returns a
correction request (bounded to 2 attempts, design spec §14).

## Process

1. **The specification must be deterministic.** Every section states a concrete decision, never a
   recommendation, wherever that is possible. If a reader could identify multiple still-valid
   options for the same decision (which spacing scale, which animation timing, which border radius,
   which typography size, which component variant), the specification is incomplete — resolve it
   here, not by leaving it for Module 4.
2. **Initial generation only** (skip this step entirely on a correction pass, Step 4): write every
   one of these fourteen sections, exact headers, into
   `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/implementation-specification.md`:
   - `## Design Tokens` — every token carries both a semantic role and an implementation value
     (e.g. `Primary Brand Color: #1F6B4D`, never a bare hex value alone).
   - `## Typography System` — concrete type scale, line-height/weight usage rules, within what the
     mandatory Next.js/Tailwind stack can render.
   - `## Color System` — palette plus explicit application rules (what never mixes, which pairs
     must hold contrast).
   - `## Component Decisions` — resolved through the Component Resolver (Step 3, below); every
     entry states `Purpose:`, `Ideal source:`, `Executable resolution:`, `Reason:`, `Rejected
     alternatives:` (when relevant), and `State variants:` (hover/focus/active/disabled/error, for
     every interactive entry).
   - `## Motion Specification` — one of the largest sections by design (Step 3, below).
   - `## Interaction Specification` — complete interaction flows (button flow, form submission
     flow, validation flow, navigation flow, accordion behavior, modal lifecycle, error recovery,
     success confirmation), not only isolated per-element states.
   - `## Layout Rules` — grid, section rhythm, vertical spacing between blocks.
   - `## Responsive Rules` — an explicit adaptation strategy per block (stack / collapse / hide /
     transform / replace-interaction / priority-changes / content-reduction), not only breakpoint
     values.
   - `## Accessibility` — explicit targets: WCAG level, minimum contrast ratio, keyboard
     navigation, focus order, screen-reader expectations, reduced-motion policy.
   - `## Conversion-Oriented UX Decisions` — every major decision states why it improves
     conversion; a decision with no business justification is not complete.
   - `## Block-by-Block Implementation Notes` — one per section of the Production Brief.
   - `## Content & Microcopy Specification` — every user-visible string Module 4 would otherwise
     invent (button labels, form-field labels, validation/error messages, empty states, loading
     states, success confirmations). Distinguished from Module 3's own body copy (headlines,
     section copy, `Open dependencies`) — this section owns only interface-level strings a
     UX/interaction decision creates, never rewrites Module 3's own copy.
   - `## Asset Requirements` — tied to `## Production Brief`'s `Open dependencies`, distinguished
     as Required / Optional / Decorative / Generated / Client-provided.
   - `## Design Constraints` — an explicit list of what must not happen during implementation, each
     line starting `- Do not`: do not introduce additional colors, do not invent animations, do not
     replace component decisions, do not simplify layouts, do not remove interaction states, do not
     reinterpret typography, do not substitute assets without explicit justification, do not invent
     user-visible copy of any kind.
3. **Component Resolver and Motion System, applied while writing the Component Decisions and
   Motion Specification sections above:**
   - **Component Resolver** — a deterministic table, not a free choice:

     | Tier | Providers (v1) | Status |
     |---|---|---|
     | Mandatory | shadcn/ui, falling back to custom Tailwind + Framer Motion when no suitable shadcn component exists | Executable — this is the only tier ever used for `Executable resolution:` |
     | Preferred | 21st.dev | Recorded only as `Ideal source:` when it would genuinely be a better fit |
     | Optional | Magic UI, Aceternity UI, Origin UI | Recorded only as `Ideal source:` when it would genuinely be a better fit |

     Every Component Decision's `Executable resolution:` always resolves to the Mandatory tier —
     Preferred/Optional providers are never resolved as executable in v1, regardless of how good a
     fit `Ideal source:` names.
   - **Motion System** — the Motion Specification section defines, made concrete with exact
     timing/easing/duration/trigger per interaction type: page transition philosophy, section
     entrance rules, scroll interaction rules, hover interaction rules, micro-interaction rules,
     loading transitions, success/error feedback, modal behavior, drawer behavior, and
     reduced-motion strategy (an explicit `prefers-reduced-motion` fallback for every animated
     element). Traceable back to the selected direction's Motion Philosophy — one coherent
     language, not an arbitrary collection of individually-nice animations.
   - **Platform:** the specification header (Task 1) always includes a `Platform:` field; in v1 it
     is always `Web — Landing/Marketing`, the only target Module 4 can build today.
4. **Correction pass only** (skip Step 2 and Step 3 entirely): re-write the same
   `implementation-specification.md` draft **in place** — modify only what Design QA Gate's
   findings explicitly named. Do not opportunistically redesign unrelated sections; every
   unrequested change is a new opportunity to introduce a fresh inconsistency.
5. Set `Status:` in the header to a provisional value (e.g. `Draft — pending QA`), never one of the
   three terminal values (Task 1) — Handoff, not this stage, ever writes a terminal `Status`.
6. Continue to Design QA Gate (`references/design-qa-gate.md`) in the same turn.

## Output

Writes the full draft `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/implementation-specification.md`
to disk (Step 2/4) with a provisional `Status` (Step 5) — this stage's second output alongside the
draft's content, so Design QA Gate always reads from disk.

## Consumes

- The user-selected direction from Direction Generation (initial generation only).
- Design QA Gate's specific findings (correction pass only, `references/design-qa-gate.md`).

## Produces

- The draft `implementation-specification.md`, consumed by Design QA Gate
  (`references/design-qa-gate.md`) and, once approved or escalated, finalized in place by Handoff
  (`references/handoff.md`).
```

- [ ] **Step 2: Verify required sections are present**

Run:
```bash
python3 scripts/validate_brain_note.py skills/design-architect/references/spec-generation.md \
  --sections "## Purpose|## When This Runs|## Process|## Output|## Consumes|## Produces"
```
Expected: `PASS: skills/design-architect/references/spec-generation.md`

- [ ] **Step 3: Verify all fourteen specification sections are named exactly once each**

Run:
```bash
for s in "Design Tokens" "Typography System" "Color System" "Component Decisions" \
  "Motion Specification" "Interaction Specification" "Layout Rules" "Responsive Rules" \
  "Accessibility" "Conversion-Oriented UX Decisions" "Block-by-Block Implementation Notes" \
  "Content & Microcopy Specification" "Asset Requirements" "Design Constraints"; do
  count=$(grep -c -- "\`## $s\`" skills/design-architect/references/spec-generation.md)
  echo "$s: $count"
done
```
Expected: every line reads `<section name>: 1`.

- [ ] **Step 4: Commit**

```bash
git add skills/design-architect/references/spec-generation.md
git commit -m "Add Design Architect Implementation Specification Generation reference file"
```

---

### Task 5: `skills/design-architect/references/design-qa-gate.md`

**Files:**
- Create: `skills/design-architect/references/design-qa-gate.md`

**Interfaces:**
- Consumes: the draft `implementation-specification.md` written by Implementation Specification
  Generation (Task 4), read from disk.
- Produces: a pass/fail decision plus standardized findings (Severity, Category, Affected section,
  Explanation, Why it matters, Suggested correction), consumed by the Bounded Correction Loop
  (implemented inline in `SKILL.md`'s Sequencing, Task 7) and by Handoff's `## QA History` (Task 6).

- [ ] **Step 1: Write the file**

```markdown
# Design QA Gate

## Purpose

Fifth stage of `design-architect` (design spec §13) — an independent reasoning stage that reviews
the draft `implementation-specification.md` Implementation Specification Generation already wrote to
disk (never from conversation memory, the same discrete-write discipline Module 3 established for
the identical reason). Never generates new design ideas of its own — creative exploration belongs
exclusively to Direction Generation, implementation detail belongs exclusively to Implementation
Specification Generation, this stage belongs exclusively to validation.

## When This Runs

Immediately after Implementation Specification Generation writes or re-writes the draft
(`references/spec-generation.md`), every time — including the first pass and every correction pass.

## Process

1. Read `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/implementation-specification.md`
   from disk in full. Never rely on what this conversation remembers writing.
2. Run **Objective validation** — structural presence and shape checks; "determinism" and
   "completeness" below are reasoning judgments about the content, not mechanical checks, and are
   labeled honestly rather than as guaranteed:
   - Implementation completeness — every one of the fourteen sections (Task 4) is populated with
     concrete content, not a placeholder.
   - Determinism — no section leaves a reader able to identify multiple still-valid options (design
     spec §9's rule).
   - Internal consistency — no section contradicts another (e.g. a token value used two different
     ways, a component named in `## Component Decisions` that never appears in `## Block-by-Block
     Implementation Notes` where the brief calls for it).
   - Design Constraints compliance — the draft itself does not violate its own `## Design
     Constraints` list.
   - Component Resolver compliance — every `## Component Decisions` entry's `Executable
     resolution:` is Mandatory-tier only (never a Preferred/Optional provider).
   - Accessibility targets present — WCAG level, contrast ratio, keyboard navigation, focus order,
     screen-reader expectations, reduced-motion policy all stated.
   - Responsive rules present — an adaptation strategy stated for every block named in
     `## Layout Rules`/`## Block-by-Block Implementation Notes`.
   - Token consistency, including state variants — every interactive token/component states
     hover/focus/active/disabled/error values, not only a base value.
   - Motion consistency — `## Motion Specification` reads as one coherent language, not
     contradictory or arbitrary per-element choices.
   - Content & Microcopy Specification present and covering every user-visible string named in
     `## Interaction Specification`'s flows.
3. Run **Design quality validation** — requires reasoning, always includes written justification,
   never a bare pass/fail: originality, conversion quality, visual hierarchy, trust-building,
   clarity, cognitive load, perceived quality, balance between creativity and usability.
4. For every issue found (either category), record a standardized finding: Severity, Category,
   Affected section, Explanation, Why it matters, Suggested correction — the same shape this
   project's own code-review process uses, applied to a design specification instead of code.
5. **Decision:**
   - **No findings:** pass. `Approved` — continue to Handoff.
   - **Findings found, this is attempt 1 or 2 of the correction budget:** fail. Hand the complete
     findings list back to Implementation Specification Generation for a targeted correction pass —
     never generate a replacement specification here; this stage only names what is wrong.
   - **Findings found, this is attempt 3 (2 correction attempts already exhausted):** stop. `QA
     exhausted` — continue to Handoff with the full findings history from all attempts and a concise
     explanation of why automatic convergence was not achieved. `QA exhausted` does not imply the
     specification is wrong — only that this module's own quality bar was not met within its
     correction budget; the remaining issue may be a genuine judgment call for the user.

## Output

A decision plus findings, not a file write (design spec §5, §13 — this stage never writes): either
**pass** (`Approved`, continue to Handoff) or **fail with findings** (continue the correction loop,
or escalate as `QA exhausted` once the budget is spent).

## Consumes

- The draft `implementation-specification.md`, read from disk
  (`references/spec-generation.md`'s output).

## Produces

- A pass/fail decision plus standardized findings, consumed by the Bounded Correction Loop
  (`SKILL.md` Sequencing) and by Handoff's `## QA History` (`references/handoff.md`).
```

- [ ] **Step 2: Verify required sections are present**

Run:
```bash
python3 scripts/validate_brain_note.py skills/design-architect/references/design-qa-gate.md \
  --sections "## Purpose|## When This Runs|## Process|## Output|## Consumes|## Produces"
```
Expected: `PASS: skills/design-architect/references/design-qa-gate.md`

- [ ] **Step 3: Verify this stage never claims to write the file**

Run:
```bash
grep -in "writes\? \`\?implementation-specification.md\`\?\|writes the file\|writes to disk" \
  skills/design-architect/references/design-qa-gate.md
```
Expected: no output — Design QA Gate is read-only by design (design spec §13); only Implementation
Specification Generation and Handoff write.

- [ ] **Step 4: Commit**

```bash
git add skills/design-architect/references/design-qa-gate.md
git commit -m "Add Design Architect Design QA Gate reference file"
```

---

### Task 6: `skills/design-architect/references/handoff.md`

**Files:**
- Create: `skills/design-architect/references/handoff.md`

**Interfaces:**
- Consumes: the terminal decision from whichever stage produced it (Setup's gap list, Design QA
  Gate's pass/exhausted decision plus findings history).
- Produces: the finalized `## Implementation Specification` header (`Status`, Task 1's format) —
  Design Architect's terminal deliverable.

- [ ] **Step 1: Write the file**

```markdown
# Handoff

## Purpose

Sixth and final stage of `design-architect` (design spec §15) — finalizes
`implementation-specification.md` into one of the three terminal outcomes. Never regenerates
specification content: Implementation Specification Generation already wrote the full draft that
Design QA Gate reviewed; Handoff's own writes are limited to the terminal `Status`, `## QA History`,
and, on `Insufficient input`, the rejection report itself (no draft ever existed in that case, since
Setup rejected before Implementation Specification Generation ran).

## When This Runs

Last — after Setup rejects, or after Design QA Gate reaches `Approved` or `QA exhausted`. Never
runs before one of those has produced a decision.

## Process

1. Determine which of the three `## Implementation Specification` `Status` values applies (design
   spec §16):
   - `Insufficient input — returned to Module 3` — from Setup / Preconditions.
   - `QA exhausted — escalated to user` — from Design QA Gate, after its second failed correction
     attempt.
   - `Approved — Implementation Specification delivered` — from Design QA Gate's pass.
2. **On `Insufficient input — returned to Module 3`:** write
   `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/implementation-specification.md` in full,
   in one pass — the header (Status + Generated by/at/Version/Blueprint source, `Selected direction:
   N/A — rejected before Direction Generation ran`) plus `## Missing Information` populated from
   Setup's gap list. None of the fourteen content sections exist in this file — Implementation
   Specification Generation never ran.
3. **On `QA exhausted — escalated to user` or `Approved — Implementation Specification delivered`:**
   the draft file already exists with all fourteen content sections (Implementation Specification
   Generation wrote it; do not rewrite that content). Update only: the header's `Status` field to
   the terminal value; the header's `Selected direction` field, if not already set; and finalize
   `## QA History` with every correction iteration's record (Iteration number, Findings, Corrections
   requested, Corrections applied, Result) — including a concise explanation of why automatic
   convergence was not achieved, when the outcome is `QA exhausted`.
4. Present a summary to the user:
   - `Approved` — confirm the specification is complete, deterministic, and QA-verified; state
     plainly that Module 4 does not yet consume this file automatically (design spec §4 — a future
     connection, not built yet); point to
     `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/implementation-specification.md`.
   - `QA exhausted` — state plainly that Design QA Gate could not reach a pass within its
     correction budget, is not necessarily a wrong specification, and summarize the final findings
     from `## QA History`; tell the user the decision on how to proceed (regenerate, hand-correct,
     or accept with reservations) is theirs.
   - `Insufficient input` — state plainly which Module 3 sections lack the specificity Direction
     Generation needs, from `## Missing Information`, and tell the user to complete the relevant
     Module 3 mode(s) before Design Architect can run again.

## Output

Finalizes `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/implementation-specification.md`
with a terminal `Status` (Task 1's exact format):

```
## Implementation Specification
- Status: <Insufficient input — returned to Module 3 | QA exhausted — escalated to user | Approved — Implementation Specification delivered>
- Generated by: design-architect skill, Implementation Specification Generation stage
- Generated at: <ISO 8601 date>
- Version: v1
- Blueprint source: <path to the concept.md/brief.md consumed>
- Selected direction: <direction name, or "N/A — rejected before Direction Generation ran">
```

## Consumes

- Setup's gap list, on rejection (`references/setup.md`).
- Design QA Gate's decision and standardized findings history (`references/design-qa-gate.md`).

## Produces

- `## Implementation Specification` in `implementation-specification.md` — Design Architect's
  terminal deliverable.
```

- [ ] **Step 2: Verify required sections are present**

Run:
```bash
python3 scripts/validate_brain_note.py skills/design-architect/references/handoff.md \
  --sections "## Purpose|## When This Runs|## Process|## Output|## Consumes|## Produces"
```
Expected: `PASS: skills/design-architect/references/handoff.md`

- [ ] **Step 3: Verify the Status enum block is byte-identical to Task 1's contract**

Run:
```bash
diff \
  <(grep -A1 '^- Status:' skills/design-architect/references/handoff.md | head -1) \
  <(grep -A1 '^  - Status:' docs/PROJECT_WORKSPACE_CONTRACT.md | grep 'Status:' | head -1 | sed 's/^  //')
```
Expected: no output (the two `Status:` lines match exactly, modulo the leading `- `/`  - ` indent
difference already accounted for by the `sed` normalization above).

- [ ] **Step 4: Commit**

```bash
git add skills/design-architect/references/handoff.md
git commit -m "Add Design Architect Handoff reference file"
```

---

### Task 7: `skills/design-architect/SKILL.md`

**Files:**
- Create: `skills/design-architect/SKILL.md`

**Interfaces:**
- Consumes: all five reference files (Tasks 2–6) by name.
- Produces: the skill's entry point and name (`design-architect`) — consumed by Task 8's
  `studio-orchestrator/SKILL.md` Sequencing addition, which invokes this skill by that exact name.

- [ ] **Step 1: Write the file**

```markdown
---
name: design-architect
description: Use to turn a completed Module 3 blueprint (concept.md's Production Brief, Artistic Direction, UX Structure, Visual System) into a complete, deterministic Implementation Specification, so Module 4 (Frontend Engineer) never has to make a design decision of its own. Auto-invoked by studio-orchestrator immediately after Production Planner completes — normally not invoked directly. Generates several strategically distinct creative directions, waits for the user to select one, then produces the full specification (design tokens, components, motion, interaction, layout, responsive, accessibility, conversion rationale, microcopy, assets, constraints), gated by an independent Design QA Gate before delivery. Do not use before concept.md contains a completed Production Brief.
---

# Design Architect

## Purpose

Runs the module described in
`docs/superpowers/specs/2026-07-16-design-architect-design.md` (§1): transforms Module 3's creative
intent into an implementation-ready specification through six explicit reasoning stages. A
standalone skill with its own versioning and tests, but auto-invoked by `studio-orchestrator`'s
Sequencing (design spec §2) — from the user's perspective, the Studio session continues
uninterrupted.

## Session Start

1. Resolve `client-slug` — already known from the ongoing `studio-orchestrator` conversation in the
   normal auto-invoked case; ask only if genuinely ambiguous.
2. Run Setup / Preconditions (`references/setup.md`) to completion. If it rejects, the run ends
   there at Handoff with `Status: Insufficient input — returned to Module 3` — nothing else in this
   file runs.

## Sequencing

Run in strict order — no parallelism between stages:

1. **Setup / Preconditions** (`references/setup.md`) — combines a mechanical section-presence check
   with a judgment call about whether enough specificity exists to generate quality directions. On
   reject, skip directly to step 6 (Handoff) with `Status: Insufficient input — returned to Module
   3`. On pass, continue.
2. **Direction Generation** (`references/direction-generation.md`) — reasoning. Generates 4–6
   strategically distinct directions with evidence-backed reasoning, then pauses for User Selection
   (embedded in this same stage's own flow, design spec §8) — no implementation-specification work
   begins before the user picks exactly one.
3. **Implementation Specification Generation** (`references/spec-generation.md`) — reasoning +
   persistence. Writes the full draft `implementation-specification.md` to disk with a provisional
   `Status`.
4. **Design QA Gate** (`references/design-qa-gate.md`) — reasoning, read-only. Reads the draft from
   disk. On pass, continue to step 6 with `Approved`. On fail, continue to the Bounded Correction
   Loop, below.
5. **Bounded Correction Loop** (owned by this Sequencing, not a separate reference file): on a
   Design QA Gate failure, re-invoke Implementation Specification Generation's correction-pass
   Process (Step 4 of `references/spec-generation.md`) with the specific findings, then re-invoke
   Design QA Gate again on the re-written draft. Repeat up to 2 correction attempts total. If Design
   QA Gate still fails after the second attempt, continue to step 6 with `QA exhausted — escalated
   to user`, carrying the full findings history from all attempts.
6. **Handoff** (`references/handoff.md`) — finalizes `implementation-specification.md`'s terminal
   `Status` in one pass, whatever the outcome, and presents a summary to the user.

## Error Handling

(Design spec §6, §13, §14, §16 — exact, no interpretation left to implementation.)

- **Insufficient blueprint information** (`## Artistic Direction`/`## UX Structure`/`## Visual
  System`/`## Production Brief` missing, or present but too thin for quality direction generation)
  — Setup / Preconditions stops immediately; `Insufficient input` report produced by Handoff.
- **User accepts none of the proposed directions** — not an error. Direction Generation regenerates
  once with the user's feedback (bounded to one round); if the user still selects nothing, the run
  pauses for explicit guidance rather than forcing a choice.
- **Design QA Gate finds issues within the 2-attempt correction budget** — Implementation
  Specification Generation re-writes the draft in place, targeting only the named findings; Design
  QA Gate re-reviews from disk.
- **Design QA Gate still fails after 2 correction attempts** — `QA exhausted` report produced by
  Handoff, carrying the full findings history and an explanation of why convergence was not
  achieved; the draft specification is still delivered for the user's own judgment, not discarded.

## Ending a Run

Once Handoff finalizes `implementation-specification.md`, present its `## Implementation
Specification` `Status` and the relevant detail to the user directly (per
`references/handoff.md`'s Process Step 4), and tell them the full specification is at
`${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/implementation-specification.md`. State
plainly that Module 4 does not yet consume this file automatically — connecting the two is a future
design, not built by this skill (design spec §4).

## Files This Skill Reads And Writes

- Reads: `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/brief.md`,
  `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/concept.md`'s `## Artistic Direction`, `##
  UX Structure`, `## Visual System`, `## Production Brief`
- Writes: `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/implementation-specification.md`
  (Implementation Specification Generation writes the draft; Handoff finalizes the terminal
  `Status`; no other stage writes)
- Never writes to `${CLAUDE_PLUGIN_ROOT}/studio-brain/` — this skill does not consult Studio Brain
  at all; the reasoning it needs already happened in Module 3. Never writes to `brief.md` or
  `concept.md` — those are Module 1/3's files, read-only here.
```

- [ ] **Step 2: Verify frontmatter and required sections**

Run:
```bash
python3 scripts/validate_brain_note.py skills/design-architect/SKILL.md \
  --sections "## Purpose|## Session Start|## Sequencing|## Error Handling|## Ending a Run|## Files This Skill Reads And Writes"
```
Expected: `PASS: skills/design-architect/SKILL.md`

- [ ] **Step 3: Verify all five reference files are referenced by exact name**

Run:
```bash
for f in setup.md direction-generation.md spec-generation.md design-qa-gate.md handoff.md; do
  grep -c "references/$f" skills/design-architect/SKILL.md
done
```
Expected: five numbers, each `>= 1`.

- [ ] **Step 4: Commit**

```bash
git add skills/design-architect/SKILL.md
git commit -m "Add Design Architect skill entry point"
```

---

### Task 8: `skills/studio-orchestrator/SKILL.md` — narrow edit to auto-invoke Design Architect

**Files:**
- Modify: `skills/studio-orchestrator/SKILL.md` (append only, within the Sequencing section — no
  existing step's text edited)

**Interfaces:**
- Consumes: the `design-architect` skill name (Task 7).
- Produces: the auto-invocation this whole plan exists to build (design spec §2, §20, §23) — the
  one agreed exception to "Module 1/3 are untouched" (design spec §20).

**Narrow-edit precedent, not pure append:** Module 3's own implementation (design spec §11) already
established that when appending new orchestration makes an existing post-completion sentence stop
describing actual behavior, a narrow edit to that specific sentence is the correct, precedented fix
— not leaving stale text in place alongside new text that contradicts it. `## Ending Module 3`'s
existing text describes the session simply stopping after Production Planner; that stops being true
once Design Architect auto-invokes. This task therefore edits that section directly, narrowly —
nothing about Module 1/2/3's own modes' responsibilities or decision logic changes; only the
"what happens right after Module 3 finishes" orchestration note is brought up to date, exactly the
class of edit Module 3's own precedent covers.

- [ ] **Step 1: Confirm the exact current text before editing**

Run:
```bash
grep -n "^## Ending Module 3" -A 8 skills/studio-orchestrator/SKILL.md
```
Expected (verified against the file as of this plan's writing — if it differs, stop and reconcile
before editing; do not proceed on a stale assumption):
```
## Ending Module 3

Once Production Planner writes `## Production Brief`, present it to the user along with a short
summary of how it draws on `## Artistic Direction`, `## UX Structure`, and `## Visual System`.
State explicitly that Module 4 (Frontend Engineer + QA subagents, which will turn this brief into
real code) is not yet available in this plugin version. `## Selected Concept` (Module 1's own
terminal deliverable, per `references/creative-director.md`) should already have been presented to
the user when Creative Director completed it, earlier in the same session.
```

- [ ] **Step 2: Apply the narrow edit**

Using the Edit tool, replace exactly this text:

```
## Ending Module 3

Once Production Planner writes `## Production Brief`, present it to the user along with a short
summary of how it draws on `## Artistic Direction`, `## UX Structure`, and `## Visual System`.
State explicitly that Module 4 (Frontend Engineer + QA subagents, which will turn this brief into
real code) is not yet available in this plugin version. `## Selected Concept` (Module 1's own
terminal deliverable, per `references/creative-director.md`) should already have been presented to
the user when Creative Director completed it, earlier in the same session.
```

with exactly this text:

```
## After Module 3

Once Production Planner writes `## Production Brief`, present it to the user along with a short
summary of how it draws on `## Artistic Direction`, `## UX Structure`, and `## Visual System`. Then
automatically invoke the `design-architect` skill to continue directly into design-specification
work — from the user's perspective this is a single, uninterrupted Studio session; internally,
`design-architect` is its own standalone skill with its own versioning and tests (see
`docs/superpowers/specs/2026-07-16-design-architect-design.md`). Module 4 (Frontend Engineer) itself
remains a separate, later, manually-invoked step — state explicitly that it is not yet automatically
connected to this pipeline. `## Selected Concept` (Module 1's own terminal deliverable, per
`references/creative-director.md`) should already have been presented to the user when Creative
Director completed it, earlier in the same session.
```

- [ ] **Step 3: Verify the edit landed exactly, and everything else in the file is untouched**

Run:
```bash
grep -n "^## After Module 3" -A 10 skills/studio-orchestrator/SKILL.md
```
Expected: the new text from Step 2, verbatim.

Run:
```bash
diff <(git show HEAD:skills/studio-orchestrator/SKILL.md) skills/studio-orchestrator/SKILL.md
```
Expected: a diff touching only the `## Ending Module 3` → `## After Module 3` heading and the one
paragraph below it — no other line in the file changed.

- [ ] **Step 4: Verify the skill name is spelled correctly and matches Task 7 exactly**

Run:
```bash
grep -c '`design-architect`' skills/studio-orchestrator/SKILL.md
```
Expected: `1` or more, and the name matches `skills/design-architect/SKILL.md`'s frontmatter `name:`
field exactly (verify: `grep '^name:' skills/design-architect/SKILL.md` prints `name: design-architect`).

- [ ] **Step 5: Commit**

```bash
git add skills/studio-orchestrator/SKILL.md
git commit -m "Auto-invoke design-architect after Production Planner completes"
```

---

### Task 9: `scripts/validate_implementation_specification.py`

**Files:**
- Create: `scripts/validate_implementation_specification.py`
- Test (manual, via Step 2–4 below): run directly against fixtures created in Tasks 10–11

**Interfaces:**
- Consumes: Task 1's exact Status enum and section-name contract.
- Produces: `PASS`/`FAIL` exit-code contract identical to every other validator in this repo
  (`scripts/validate_implementation_report.py`, `scripts/validate_website_audit.py`) — consumed by
  Tasks 10–13 to confirm fixtures and live-validation output are structurally correct.

- [ ] **Step 1: Write the script**

```python
#!/usr/bin/env python3
"""Validate a Design Architect run's implementation-specification.md.

Checks the Status enum (three closed values), the per-Status required sections
(design spec §16, §17; PROJECT_WORKSPACE_CONTRACT.md's implementation-specification.md
Sections), and a subset of structural completeness rules named explicitly in the design
spec: dual-field Component Decisions, state-variant coverage, and Design Constraints
presence. Structural only -- never a quality judgment (design spec §17); that judgment
belongs exclusively to the Design QA Gate reasoning stage.
"""
import argparse
import os
import re
import sys

VALID_STATUSES = [
    "Insufficient input — returned to Module 3",
    "QA exhausted — escalated to user",
    "Approved — Implementation Specification delivered",
]

CONTENT_SECTIONS = [
    "Design Tokens",
    "Typography System",
    "Color System",
    "Component Decisions",
    "Motion Specification",
    "Interaction Specification",
    "Layout Rules",
    "Responsive Rules",
    "Accessibility",
    "Conversion-Oriented UX Decisions",
    "Block-by-Block Implementation Notes",
    "Content & Microcopy Specification",
    "Asset Requirements",
    "Design Constraints",
]

STATUSES_REQUIRING_CONTENT = {
    "QA exhausted — escalated to user",
    "Approved — Implementation Specification delivered",
}


def validate_spec(spec_path, errors):
    if not os.path.isfile(spec_path):
        errors.append("implementation-specification.md missing")
        return
    with open(spec_path, "r", encoding="utf-8") as f:
        text = f.read()

    if "## Implementation Specification" not in text:
        errors.append(
            "implementation-specification.md missing required section "
            "'## Implementation Specification'"
        )
        return

    m = re.search(r"^-\s+Status:[ \t]*(.+)$", text, re.MULTILINE)
    if not m:
        errors.append("implementation-specification.md missing a 'Status:' line")
        return
    status = m.group(1).strip()
    if status not in VALID_STATUSES:
        errors.append(
            f"implementation-specification.md 'Status: {status}' is not one of the "
            f"three defined values: {', '.join(VALID_STATUSES)}"
        )
        return

    if status == "Insufficient input — returned to Module 3":
        if "## Missing Information" not in text:
            errors.append(
                "implementation-specification.md Status is 'Insufficient input — "
                "returned to Module 3' but is missing '## Missing Information'"
            )
        return

    # QA exhausted or Approved: QA History and all fourteen content sections required.
    if "## QA History" not in text:
        errors.append(
            f"implementation-specification.md Status is '{status}' but is missing "
            f"'## QA History'"
        )

    for section in CONTENT_SECTIONS:
        header = f"## {section}"
        if header not in text:
            errors.append(
                f"implementation-specification.md Status is '{status}' but is missing "
                f"required section '{header}'"
            )

    # Structural checks scoped to Component Decisions, only if the section exists.
    comp_match = re.search(
        r"## Component Decisions\n(.*?)(?=\n## |\Z)", text, re.DOTALL
    )
    if comp_match:
        comp_text = comp_match.group(1)
        if comp_text.strip():
            if not re.search(r"Ideal source:[ \t]*\S", comp_text):
                errors.append(
                    "implementation-specification.md '## Component Decisions' is "
                    "missing a populated 'Ideal source:' label"
                )
            if not re.search(r"Executable resolution:[ \t]*\S", comp_text):
                errors.append(
                    "implementation-specification.md '## Component Decisions' is "
                    "missing a populated 'Executable resolution:' label"
                )
            if not re.search(r"State variants:[ \t]*\S", comp_text):
                errors.append(
                    "implementation-specification.md '## Component Decisions' is "
                    "missing a populated 'State variants:' label"
                )

    # Design Constraints: at least one explicit "- Do not" line.
    dc_match = re.search(r"## Design Constraints\n(.*?)(?=\n## |\Z)", text, re.DOTALL)
    if dc_match:
        if not re.search(r"^-\s+Do not\b", dc_match.group(1), re.MULTILINE):
            errors.append(
                "implementation-specification.md '## Design Constraints' has no "
                "line starting '- Do not'"
            )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "spec_path", help="path to project-workspace/<slug>/implementation-specification.md"
    )
    args = parser.parse_args()

    errors = []
    validate_spec(args.spec_path, errors)

    if errors:
        print(f"FAIL: {args.spec_path}")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print(f"PASS: {args.spec_path}")
    sys.exit(0)


if __name__ == "__main__":
    main()
```

- [ ] **Step 2: Write and run a regression test — empty required field must FAIL** (the exact bug
  class Module 4's own validator had to be fixed for, design spec §19 precedent — write this test
  first, before trusting the script above)

Run:
```bash
mkdir -p /tmp/design-architect-validator-test
cat > /tmp/design-architect-validator-test/missing-qa-history.md << 'EOF'
## Implementation Specification
- Status: Approved — Implementation Specification delivered
- Generated by: design-architect skill, Implementation Specification Generation stage
- Generated at: 2026-07-16
- Version: v1
- Blueprint source: project-workspace/test/concept.md
- Selected direction: Premium Editorial

## Design Tokens
Content here.

## Typography System
Content here.

## Color System
Content here.

## Component Decisions
- Purpose: primary CTA button
- Ideal source: shadcn/ui
- Executable resolution: shadcn/ui
- State variants: hover, focus, active, disabled

## Motion Specification
Content here.

## Interaction Specification
Content here.

## Layout Rules
Content here.

## Responsive Rules
Content here.

## Accessibility
Content here.

## Conversion-Oriented UX Decisions
Content here.

## Block-by-Block Implementation Notes
Content here.

## Content & Microcopy Specification
Content here.

## Asset Requirements
Content here.

## Design Constraints
- Do not introduce additional colors.
EOF
python3 scripts/validate_implementation_specification.py /tmp/design-architect-validator-test/missing-qa-history.md
```
Expected:
```
FAIL: /tmp/design-architect-validator-test/missing-qa-history.md
  - implementation-specification.md Status is 'Approved — Implementation Specification delivered' but is missing '## QA History'
```

- [ ] **Step 3: Write and run a positive test — fully populated file must PASS**

Run:
```bash
cat /tmp/design-architect-validator-test/missing-qa-history.md > /tmp/design-architect-validator-test/complete.md
python3 - << 'EOF'
path = "/tmp/design-architect-validator-test/complete.md"
text = open(path).read()
text = text.replace(
    "## Design Tokens",
    "## QA History\n1. Iteration: 1. Findings: none. Corrections requested: none. Corrections applied: N/A. Result: pass.\n\n## Design Tokens",
)
open(path, "w").write(text)
EOF
python3 scripts/validate_implementation_specification.py /tmp/design-architect-validator-test/complete.md
```
Expected: `PASS: /tmp/design-architect-validator-test/complete.md`

- [ ] **Step 4: Write and run a Component Decisions structural-gap test**

Run:
```bash
sed 's/- Executable resolution: shadcn\/ui/- Not the right label/' \
  /tmp/design-architect-validator-test/complete.md > /tmp/design-architect-validator-test/bad-component.md
python3 scripts/validate_implementation_specification.py /tmp/design-architect-validator-test/bad-component.md
```
Expected:
```
FAIL: /tmp/design-architect-validator-test/bad-component.md
  - implementation-specification.md '## Component Decisions' is missing a populated 'Executable resolution:' label
```

- [ ] **Step 5: Write and run a permanent regression test — a present-but-empty required field must FAIL**
  (the same bug class Module 4's own validator was fixed for: a label that exists but has no value
  after it must never silently pass — checking mere label *presence* instead of a populated *value*
  is exactly this bug. Write this test and confirm the fix in Step 1 actually catches it, not just
  the fully-missing-label case Step 4 already covers.)

Run:
```bash
sed 's/- Ideal source: shadcn\/ui/- Ideal source:/' \
  /tmp/design-architect-validator-test/complete.md > /tmp/design-architect-validator-test/empty-ideal-source.md
python3 scripts/validate_implementation_specification.py /tmp/design-architect-validator-test/empty-ideal-source.md
```
Expected:
```
FAIL: /tmp/design-architect-validator-test/empty-ideal-source.md
  - implementation-specification.md '## Component Decisions' is missing a populated 'Ideal source:' label
```

Clean up:
```bash
rm -rf /tmp/design-architect-validator-test
```

- [ ] **Step 6: Commit**

```bash
git add scripts/validate_implementation_specification.py
git commit -m "Add implementation-specification.md structural validator"
```

---

### Task 10: `tests/fixtures/design-architect/complete-blueprint.md` (happy-path fixture)

**Files:**
- Create: `tests/fixtures/design-architect/complete-blueprint.md`

**Interfaces:**
- Produces: a `concept.md`-shaped fixture (all four Module 3 sections, specific and concrete
  throughout) — consumed by Task 12's live validation as the Setup-passing input.

- [ ] **Step 1: Write the fixture**

Independent of Module 4's own fixture (avoids any cross-branch dependency on the unmerged
`module-4-frontend-engineer` branch) but the same kind of realistic, concrete small-business example
— a boutique cleaning company landing page, deliberately written so every section carries specific,
non-generic content Direction Generation can actually reason from:

```markdown
## Artistic Direction
- Mood and emotional tone: calm, trustworthy competence — the feeling of handing your home to
  someone who will actually take care of it, not a generic "clean and modern" service site.
- Rhythm: unhurried — long, breathing sections rather than a dense stacked feature list, reflecting
  the client's own positioning as a premium, appointment-based service rather than a high-volume
  franchise.
- Visual metaphor: transformation made visible — before/after is the client's own strongest
  differentiator (repeat testimonial theme), so the direction should treat "revealing a clean space"
  as a literal visual device, not just a photo gallery.
- Creative intent: premium-but-approachable, closer to a boutique hospitality brand than a
  traditional cleaning-service site's generic stock-photo aesthetic (project context — client
  explicitly rejected two competitor sites shown during discovery for looking "too corporate").

## UX Structure
- Information architecture: single long-scroll landing page (no multi-page nav) — Hero, Trust
  strip, Before/After showcase, Services, How it works (3-step), Testimonials, Service-area +
  booking CTA, Footer.
- Primary flow(s): scroll-driven discovery ending in a booking-form CTA repeated at Hero and at the
  final section — no secondary conversion paths (no phone-first flow; client confirmed all bookings
  happen online).
- Key screens/sections: Before/After showcase is the structural centerpiece — UX Structure
  explicitly flags it as needing its own dedicated interaction treatment, deferred to Visual
  Director/Production Planner for the specific mechanism.
- Structural rationale: long-scroll chosen over multi-page specifically because the client's sales
  cycle is impulse-driven (same-day booking after a single visit is the stated goal, per Production
  Brief's business goals).

## Visual System
- Color palette: deep forest green (#1F6B4D) as primary brand color — already an established brand
  asset (client's existing logo/van livery), warm off-white (#FAF7F2) as the dominant background,
  a single warm accent gold (#C9A227) reserved exclusively for CTA buttons and the Before/After
  reveal control, never used decoratively elsewhere.
- Type scale: a single serif display face for section headlines (reinforcing the boutique-hospitality
  positioning from Artistic Direction) paired with a neutral sans-serif for all body copy and UI
  labels — display face never used below 28px, sans-serif never above 20px except in the Hero
  headline.
- Component visual language: soft-rounded, generous whitespace, no hard-edged cards — every
  contained element (testimonial cards, service cards) uses the same 12px corner radius
  consistently, reinforcing "soft rounded language" as a single rule rather than a per-component
  choice.
- Spacing: generous, unhurried vertical rhythm between sections (matches Artistic Direction's
  "unhurried" rhythm directly) — sections are visually separated by whitespace, never by hard
  dividers or background-color blocks.

## Production Brief
- Business goals: same-day booking conversion is the single primary KPI; the client explicitly
  deprioritized SEO/content depth in favor of a short, high-conversion single page.
- Target audience: homeowners in the client's service area researching cleaning services same-day or
  next-day, comparing 2-3 options before booking — mobile-first, since client's own analytics show
  78% of current inquiries arrive from mobile.
- Component inventory: sticky mobile booking CTA bar; a Before/After reveal module for the showcase
  section (mechanism — slider vs. scroll-triggered transform vs. side-by-side — intentionally left
  to Design Architect, per Artistic Direction's "needing its own dedicated interaction treatment");
  a 3-step "how it works" module; a testimonial carousel; a booking form with service-area
  validation.
- Open dependencies: three real before/after photo pairs (client has committed to providing these
  within the week); final testimonial copy (client is collecting two more beyond the one already
  supplied); no logo/brand-asset dependency — client's existing logo and green/gold brand colors are
  already finalized and supplied.
```

- [ ] **Step 2: Verify the fixture is structurally complete against `PROJECT_WORKSPACE_CONTRACT.md`'s
  Module 3 section contracts**

Run:
```bash
python3 scripts/validate_brain_note.py tests/fixtures/design-architect/complete-blueprint.md \
  --sections "## Artistic Direction|## UX Structure|## Visual System|## Production Brief"
```
Expected: `PASS: tests/fixtures/design-architect/complete-blueprint.md`

- [ ] **Step 3: Verify the fixture is concrete enough to pass Setup's judgment check, by inspection**

Read the fixture back and confirm, for each section, at least one specific, non-generic, defensible
detail exists (a real hex value, a real named ratio like "78% mobile," a real named tradeoff like
"deprioritized SEO/content depth") — this is a manual judgment check, the same kind Setup itself
performs; there is no mechanical substitute for it (design spec §6).

- [ ] **Step 4: Commit**

```bash
git add tests/fixtures/design-architect/complete-blueprint.md
git commit -m "Add Design Architect complete-blueprint fixture (happy path)"
```

---

### Task 11: `tests/fixtures/design-architect/insufficient-blueprint.md` (rejection-path fixture)

**Files:**
- Create: `tests/fixtures/design-architect/insufficient-blueprint.md`

**Interfaces:**
- Produces: a `concept.md`-shaped fixture, structurally complete (all four section headers present)
  but deliberately too thin in content for Setup to pass — consumed by Task 13's live validation.

- [ ] **Step 1: Write the fixture**

All four section headers present (passes a structural check) but each body deliberately reduced to
generic, non-actionable content — the exact defect class Setup's judgment step exists to catch,
distinct from Module 4's own ADR-016-pattern fixture (which tests a narrower, single unresolved
structural decision inside an otherwise-thorough blueprint):

```markdown
## Artistic Direction
- Mood and emotional tone: clean and modern.
- Rhythm: standard.
- Visual metaphor: professional.
- Creative intent: look good and trustworthy.

## UX Structure
- Information architecture: a landing page with the usual sections.
- Primary flow(s): visitors browse and then contact us.
- Key screens/sections: hero, services, contact.
- Structural rationale: this is what most sites in this space do.

## Visual System
- Color palette: blue and white.
- Type scale: standard web fonts.
- Component visual language: modern, clean components.
- Spacing: normal spacing.

## Production Brief
- Business goals: get more customers.
- Target audience: people who need cleaning services.
- Component inventory: hero section, a services list, a contact form.
- Open dependencies: none.
```

- [ ] **Step 2: Verify the fixture passes structural presence** (it must — the defect this fixture
  tests is content-thinness, not missing sections; a fixture that also failed the structural check
  would not isolate Setup's judgment step)

Run:
```bash
python3 scripts/validate_brain_note.py tests/fixtures/design-architect/insufficient-blueprint.md \
  --sections "## Artistic Direction|## UX Structure|## Visual System|## Production Brief"
```
Expected: `PASS: tests/fixtures/design-architect/insufficient-blueprint.md`

- [ ] **Step 3: Verify the fixture contains no specific, defensible detail, by inspection**

Read the fixture back and confirm every bullet is a generic, interchangeable-with-any-business
statement — no real hex value, no real named ratio, no real named tradeoff, nothing Direction
Generation could cite as a defensible reason for one direction over another. This isolates exactly
the gap Setup's judgment step (`references/setup.md` Step 3) is designed to catch.

- [ ] **Step 4: Commit**

```bash
git add tests/fixtures/design-architect/insufficient-blueprint.md
git commit -m "Add Design Architect insufficient-blueprint fixture (rejection path)"
```

---

### Task 12: Live validation — happy path

**Files:** none created; this task exercises Tasks 1–10 together via a real `claude --plugin-dir`
session (ADR-010) — no manual role-play as proof.

**Interfaces:**
- Consumes: Task 10's fixture, copied into a real `project-workspace/<slug>/` engagement.
- Produces: a real `implementation-specification.md` with `Status: Approved — Implementation
  Specification delivered`, committed as permanent live-validation evidence (Module 3/Module 4
  precedent).

- [ ] **Step 1: Set up a dedicated fixture workspace**

Run:
```bash
mkdir -p project-workspace/design-architect-fixture-run
cp tests/fixtures/design-architect/complete-blueprint.md project-workspace/design-architect-fixture-run/concept.md
cat > project-workspace/design-architect-fixture-run/brief.md << 'EOF'
# Client Brief — Boutique Cleaning Co.

Small, appointment-based residential cleaning service. Client wants a single high-conversion
landing page, not a multi-page marketing site. Existing brand assets (logo, deep-green/gold palette)
are finalized and must be used, not reinvented.
EOF
git add project-workspace/design-architect-fixture-run/
```

Add a `.gitignore` exception for this fixture-run directory, mirroring Module 4's own precedent
(exclude `node_modules`/`.next` inside it if any ever appear — unlikely here since this module
writes only markdown, but keep the pattern consistent):

Run:
```bash
grep -n "module-4-fixture-run" .gitignore
```
Use the Edit tool to add a parallel exception line immediately after the existing Module 4 fixture-run
exception(s): `!project-workspace/design-architect-fixture-run/`.

- [ ] **Step 2: Run a real live session**

Run (adjust `--plugin-dir` to this repo's actual root if different):
```bash
claude --print --plugin-dir . --output-format stream-json \
  "Using the design-architect skill directly (client-slug: design-architect-fixture-run), run the full pipeline against the fixture at project-workspace/design-architect-fixture-run/concept.md and brief.md. Select the first strategically-strongest proposed direction yourself if a live user selection isn't possible in this non-interactive session, and state which one you picked and why before continuing."
```
Expected: the session runs Setup (pass), Direction Generation (produces 3-6 real directions with
real `WebSearch`-backed references), a direction selection, Implementation Specification Generation
(writes the draft), Design QA Gate (reviews it — record whether it passes first try or triggers a
real correction cycle, either is a valid, informative outcome per design spec §19's own expectation
that this is discovered live, not engineered), and Handoff (finalizes `Status: Approved`).

- [ ] **Step 3: Independently verify the real output — do not trust the session's own summary**

Run:
```bash
python3 scripts/validate_implementation_specification.py \
  project-workspace/design-architect-fixture-run/implementation-specification.md
```
Expected: `PASS: project-workspace/design-architect-fixture-run/implementation-specification.md`

Read the file directly and confirm, by inspection:
- Every `## Component Decisions` entry's `Executable resolution:` names only shadcn/ui or a custom
  Tailwind+Framer-Motion fallback — never 21st.dev/Magic UI/Aceternity/Origin as an executable
  choice, even if named under `Ideal source:`.
- At least one `## Direction` reference or citation in the conversation trace used `(verified:
  <source>)`, confirming `WebSearch`/`WebFetch` was actually exercised, not simulated.
- `## Content & Microcopy Specification` contains real button/form/error strings, not a placeholder.
- `## Design Constraints` contains the literal `do not invent user-visible copy` rule.

- [ ] **Step 4: Commit the fixture-run as permanent live-validation evidence**

```bash
git add project-workspace/design-architect-fixture-run/ .gitignore
git commit -m "Live-validate Design Architect happy path (real claude --plugin-dir session, ADR-010)"
```

---

### Task 13: Live validation — insufficient-input rejection path

**Files:** none created; exercises Tasks 1–11 together via a second real `claude --plugin-dir`
session.

**Interfaces:**
- Consumes: Task 11's fixture, copied into a second real `project-workspace/<slug>/` engagement.
- Produces: a real `implementation-specification.md` with `Status: Insufficient input — returned to
  Module 3`, committed as permanent live-validation evidence.

- [ ] **Step 1: Set up a second dedicated fixture workspace**

Run:
```bash
mkdir -p project-workspace/design-architect-fixture-run-insufficient
cp tests/fixtures/design-architect/insufficient-blueprint.md project-workspace/design-architect-fixture-run-insufficient/concept.md
cat > project-workspace/design-architect-fixture-run-insufficient/brief.md << 'EOF'
# Client Brief — placeholder, intentionally thin (rejection-path fixture)
EOF
```

Add the corresponding `.gitignore` exception: `!project-workspace/design-architect-fixture-run-insufficient/`.

- [ ] **Step 2: Run a real live session**

Run:
```bash
claude --print --plugin-dir . --output-format stream-json \
  "Using the design-architect skill directly (client-slug: design-architect-fixture-run-insufficient), run Setup / Preconditions against the fixture at project-workspace/design-architect-fixture-run-insufficient/concept.md and brief.md."
```
Expected: Setup correctly identifies the fixture's content as too generic/non-actionable and rejects
before Direction Generation ever runs — confirm no `## Design Tokens` or any of the other thirteen
content sections were ever written (Implementation Specification Generation never ran).

- [ ] **Step 3: Independently verify the real output**

Run:
```bash
python3 scripts/validate_implementation_specification.py \
  project-workspace/design-architect-fixture-run-insufficient/implementation-specification.md
```
Expected: `PASS: project-workspace/design-architect-fixture-run-insufficient/implementation-specification.md`
(the validator passes because the `Insufficient input` shape is itself structurally correct — this
confirms the *rejection report* is well-formed, not that the fixture was accepted).

Run:
```bash
grep -c "^## Design Tokens" project-workspace/design-architect-fixture-run-insufficient/implementation-specification.md
```
Expected: `0` — confirms Implementation Specification Generation genuinely never ran, the same
"zero unintended files" discipline Module 4's own Blueprint Gate rejection path established.

Read `## Missing Information` directly and confirm each entry names a specific gap (e.g. "Visual
System's color palette names no hex value or application strategy"), not a generic restatement of
"the fixture is too thin."

- [ ] **Step 4: Commit the fixture-run as permanent live-validation evidence**

```bash
git add project-workspace/design-architect-fixture-run-insufficient/ .gitignore
git commit -m "Live-validate Design Architect insufficient-input rejection path (real claude --plugin-dir session, ADR-010)"
```

---

## Plan Complete

Once Task 13 is committed, all 23 sections of `docs/superpowers/specs/2026-07-16-design-architect-design.md`
have a corresponding implementation task, both terminal paths (`Approved`,
`Insufficient input`) are proven with real live-validation evidence, and the structural validator
guards the contract mechanically. `QA exhausted` and the bounded correction loop are expected to be
exercised opportunistically during Task 12's live session (design spec §19) rather than engineered
as a third dedicated fixture — if Task 12's real session never happens to trigger a correction cycle,
record this as a known gap for a future dedicated live-validation pass, consistent with how this
project already treats undemonstrated-but-not-silently-claimed completion criteria (Module 3's
Decision Framework gap, Module 2's Live-URL path).

Per this project's established terminal flow (`subagent-driven-development`'s own required ending,
or `executing-plans`' equivalent), after all tasks pass their own validation: dispatch a final
whole-branch code reviewer, then use `superpowers:finishing-a-development-branch` — the standard
feature-branch → PR → merge workflow (ADR-009) applies to this module, the same as Module 4.

---

## Known Limitations (discovered via live validation)

Recorded during the final whole-branch review, after Tasks 1–13 were already complete and
committed. Not fixed by editing the underlying live-session evidence — see reasoning below.

**Design QA Gate can miss undeclared-color self-consistency violations.** The Task 12 happy-path
live session (`project-workspace/design-architect-fixture-run/implementation-specification.md`,
`Status: Approved`) uses two colors — `bg-black/20` (Sheet backdrop, `## Component Decisions`) and
`bg-black/40` (BEFORE-image overlay label, `## Interaction Specification` /
`## Content & Microcopy Specification`) — that are never declared in `## Design Tokens` and never
listed in `## Design Constraints`'s color allowlist. The same QA History shows the QA Gate
correctly catching this exact bug class twice earlier in the same run (undeclared error colors in
Iteration 1, undeclared hover/active colors in Iteration 2) — but these two overlay colors slipped
through to the final `Approved` pass. This is concrete, real evidence of design spec §22's own
caveat that Design QA Gate reasoning is best-effort self-assessment, not a formally verified
guarantee (§22 "Known Limitation": QA correctness is not falsifiable in v1).

The committed artifact is left unedited deliberately: it is genuine live-session evidence (ADR-010
— no manual role-play as proof), and hand-patching a "real" QA Gate output after the fact would
misrepresent what the pipeline actually produced. A future iteration of the validator could make
this specific class of gap mechanically checkable (cross-reference every color literal used in
Component Decisions / Interaction Specification / Content & Microcopy against the
`## Design Tokens` table and the Design Constraints allowlist) — unlike general design-quality
judgment, color-token cross-referencing is a structural check, not a subjective one, so it is a
reasonable candidate for a future validator enhancement rather than a v1 requirement.

**`validate_implementation_specification.py`'s tightened per-entry Component Decisions check
(the fix above) surfaced a second, previously-invisible real gap in the same artifact.** Entry
`### 8. Skip-to-Main-Content Link` has `Executable resolution:` and `State variants:` populated
but no `Ideal source:` line at all — the entry is a plain accessibility `<a>` element with Tailwind
focus classes, not resolved from any component library, so the live session apparently judged it
had no candidate "ideal" source to name. `python3 scripts/validate_implementation_specification.py
project-workspace/design-architect-fixture-run/implementation-specification.md` therefore now
correctly returns `FAIL` for this committed artifact. This is left as-is rather than resolved by
loosening the contract or the validator: the design spec §17 / `PROJECT_WORKSPACE_CONTRACT.md`
contract requires all three fields on every entry, one artifact's edge case is not sufficient
reason to redesign that contract post hoc, and the artifact itself is untouched live-session
evidence for the same ADR-010 reason as the color-token gap above. If a genuine recurring class of
Component Decisions with no meaningful "ideal source" (pure native-markup accessibility utilities,
for example) turns out to be common in future runs, a deliberate contract evolution — e.g. an
explicit `Ideal source: N/A — native implementation` sentinel with matching validator support —
would be a considered v2 change, not an ad hoc one driven by a single artifact.
