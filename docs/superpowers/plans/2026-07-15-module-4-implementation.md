# Module 4 (Frontend Engineer) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a new standalone skill, `skills/frontend-engineer/`, that turns an approved Module 3
blueprint (`concept.md`'s `## Production Brief`) into a build-verified Next.js + Tailwind +
shadcn/ui + Framer Motion codebase, with a code-level fidelity review and an explicit "return to
Module 3" outcome for unresolved implementation-critical decisions — without touching Module 1,
Module 2, or Module 3's own files.

**Architecture:** Five-stage pipeline (Setup → Blueprint Gate → Generation → Fidelity Review →
Handoff), mirroring `website-audit`'s mechanical-dispatch-plus-reasoning-stages shape rather than
`studio-orchestrator`'s continuous-thinking-mode shape (design spec §2-§3). One subagent
(`frontend-implementer`) does generation and build verification with a bounded internal
build-repair loop; two Orchestrator-side reasoning stages (Blueprint Gate, Fidelity Review) do the
judgment a subagent's isolated context cannot be trusted with alone — the direct answer to the
previously-open Architectural Risk "Module 4's subagent-Orchestrator reintegration is undesigned"
(design spec §5, §12).

**Tech Stack:** Plain markdown (skill/reference/agent files), Python 3 stdlib (a new sibling
validator, `scripts/validate_implementation_report.py`, following `scripts/validate_website_audit.py`'s
established pattern rather than extending the generic `scripts/validate_brain_note.py`), Claude
Code plugin skill/agent/reference-file conventions (`${CLAUDE_PLUGIN_ROOT}` path prefixing per
ADR-008). Generated output stack (what `frontend-implementer` writes, not what this plan is written
in): Next.js + Tailwind CSS + shadcn/ui + Framer Motion (design spec §1, fixed, no alternative for
v1).

## Global Constraints

- Every `project-workspace/` path inside any new skill/reference/agent file content must be
  prefixed `${CLAUDE_PLUGIN_ROOT}/` — structural requirement since ADR-008. No exceptions, no bare
  paths.
- Module 4 does not consult Studio Brain at all (design spec §12) — no new reference file gets a
  "Consult Studio Brain" heading; the reasoning it needs already happened in Module 3.
- No task in this plan writes to `studio-brain/`, `brief.md`, or `concept.md` — Module 4 is
  read-only against all three (design spec §2, §12).
- Fixed output stack for generated code: Next.js + Tailwind CSS + shadcn/ui + Framer Motion only
  (design spec §1). No task introduces a second supported stack.
- Two independently-bounded retry loops, never conflated (design spec §4, §5.2): the
  **build-repair loop** (internal to `frontend-implementer`, bounded at **3 attempts**) and the
  **implementation-correction loop** (Orchestrator-side, between Fidelity Review and a re-dispatch
  of `frontend-implementer`, bounded at **2 attempts**). Every file that mentions either number must
  state it consistently — checked explicitly in this plan's Self-Review.
- `frontend-implementer`'s `Bash` grant is narrowed by written constraint only, not by a technical
  tool-scoping mechanism (design spec §4) — Claude Code cannot scope `Bash` to specific commands the
  way an MCP tool can be scoped to a name prefix. This inherits, and does not resolve, the standing
  Architectural Risk "Subagent tool-restriction enforcement is allowlist-only, not
  runtime-verified" (`PROJECT_STATUS.md`).
- Only two conditions ever return a project to Module 3 — Blueprint Gate rejecting before
  generation, or Fidelity Review finding a blueprint ambiguity Blueprint Gate missed (design spec
  §6). Build failures and fidelity-correction exhaustion are Module-4-internal terminal outcomes,
  never routed back to Module 3. No task in this plan may introduce a third stop-and-return
  condition without a spec change.
- No browser-based QA, no dev server, no visual/accessibility/performance checks anywhere in this
  plan (design spec §1, §5.2, §14) — that is explicitly a future, unnumbered module's job, not
  Module 5 (`ROADMAP.md`'s actual Module 5 is the Studio Brain Learning Loop, unrelated — design
  spec §14).
- `frontend/` is always regenerated from `brief.md`/`concept.md` on every run, never incrementally
  merged with a prior run's output (design spec §7).
- Standard feature-branch → PR → merge workflow (ADR-009) applies to this implementation, per
  `ROADMAP.md`'s explicit instruction that Module 3's direct-to-`master` history was a one-off
  exception, not a new precedent — set up via `superpowers:using-git-worktrees` at execution time,
  outside this plan document itself.

## Decisions Made During Planning (Not Already Fixed by the Design Spec)

The accepted design spec (§11) left two things open for the implementation plan to resolve
concretely, and planning surfaced two more real, foreseeable problems worth deciding now rather
than discovering during live validation:

1. **Validator choice.** Design spec §11 said "extends `scripts/validate_brain_note.py`'s pattern
   or a sibling validator" without deciding. `validate_brain_note.py` only checks frontmatter
   type/keys and `## Heading` presence via substring search (read directly during planning) — it
   has no mechanism for checking a field's *value* against an enum. `scripts/validate_website_audit.py`
   is the established precedent for a dedicated, file-type-specific sibling validator (parses
   `report.md`'s own fields with regex, same `errors` list / PASS-FAIL pattern). Task 8 follows that
   precedent: a new `scripts/validate_implementation_report.py`, not an extension to
   `validate_brain_note.py`.
2. **Reference-file heading convention.** Design spec §14 said Module 4's reference files should
   mirror Module 2's staged-reasoning pattern "exactly." Read directly during planning:
   `scope-and-context.md`, `evidence-review.md`, and `report-assembly.md` use `# <Stage>` / `##
   Purpose` / `## When This Runs` / `## Process` / `## Output` / `## Consumes` / `## Produces` — no
   `## Consult Studio Brain` (Module 4 has none, per Global Constraints above) and no `## Before
   Handing Off` (that heading is a Module 1/3 `studio-orchestrator` convention tied to
   `critical-reviewer.md`, which Module 2 never references either since its own stages are the
   critique mechanism — the same is true for Module 4's Blueprint Gate/Fidelity Review). Tasks 2, 3,
   5, 6 use this exact heading set.
3. **`node_modules/`/`.next/` must never be committed.** Not addressed by the design spec (a build
   mechanics detail below spec-level abstraction). A real `npm install`/`npm run build` in Task 11's
   live validation will produce a full `node_modules/` tree and a `.next/` build output directory
   inside the fixture-run's `frontend/`. Committing either would be a real, avoidable mistake — Task
   11 adds explicit `.gitignore` entries for both before committing the fixture-run record, the same
   class of fix Module 3's own live validation needed reactively for its fixture-run directory
   (found there only after a blocked `git add`); here it is planned for up front instead.
4. **Scaffold tools may auto-initialize a nested git repository.** `npx create-next-app` and similar
   scaffolding tools commonly run `git init` inside the new project directory by default. A nested
   `.git` inside a path this project already tracks would register as an embedded-repository
   surprise the next time anything under `project-workspace/` is committed. Task 4's Constraints
   explicitly requires removing any such nested `.git` directory immediately after scaffolding —
   `frontend-implementer`'s own `Bash` allowlist already forbids `git` operations generally (design
   spec §4); this makes explicit that a scaffold tool's own default git-init behavior is not an
   exception to that rule.

## File Structure

**New files:**
- `skills/frontend-engineer/SKILL.md` — Task 7
- `skills/frontend-engineer/references/setup.md` — Task 2
- `skills/frontend-engineer/references/blueprint-gate.md` — Task 3
- `skills/frontend-engineer/references/fidelity-review.md` — Task 5
- `skills/frontend-engineer/references/handoff.md` — Task 6
- `agents/frontend-implementer.md` — Task 4
- `scripts/validate_implementation_report.py` — Task 8
- `tests/fixtures/module-4/complete-blueprint.md` — Task 9
- `tests/fixtures/module-4/incomplete-blueprint.md` — Task 10

**Modified files:**
- `docs/PROJECT_WORKSPACE_CONTRACT.md` — Task 1 (new `implementation-report.md` file-level rules
  and section contract, additive)
- `.gitignore` — Task 11 (new fixture-run exception plus `node_modules/`/`.next/` exclusions inside
  it)

**No changes to:** any `skills/studio-orchestrator/` file, any `skills/website-audit/` file, any
`agents/website-audit-crawler.md`/`agents/competitor-research.md` file, any `studio-brain/` content,
`.mcp.json`, `scripts/validate_brain_note.py`, `scripts/validate_website_audit.py`, any existing
`project-workspace/` directory (`acme-plumbing/`, `module-3-fixture-run/`).

---

### Task 1: `implementation-report.md` contract addition in `PROJECT_WORKSPACE_CONTRACT.md`

**Files:**
- Modify: `docs/PROJECT_WORKSPACE_CONTRACT.md` (append at the end of the file, after the existing
  `## Recommendations` subsection)

**Interfaces:**
- Consumes: nothing (this task defines the contract every later task depends on by exact field
  name).
- Produces: the `## Implementation Report` section contract (`Status` enum, per-status required
  fields) that Task 6 (`handoff.md`), Task 7 (`SKILL.md`), and Task 8 (the validator) all depend on
  by exact string.

- [ ] **Step 1: Locate the insertion point**

Run: `tail -5 docs/PROJECT_WORKSPACE_CONTRACT.md`
Expected: the file's last lines are `## Recommendations`'s validation-rules bullet, ending
"...Confidence and priority are independent axes (design spec §4) — do not infer one from the
other." Nothing follows it yet.

- [ ] **Step 2: Append the new file-level rules and section contract**

Append this text at the very end of the file:

```markdown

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
```

- [ ] **Step 3: Verify insertion landed correctly**

Run: `grep -n "^## File-Level Rules — implementation-report.md\|^### \`## Implementation Report\`" docs/PROJECT_WORKSPACE_CONTRACT.md`
Expected: both lines found, in that order, after the existing `## Recommendations` section.

- [ ] **Step 4: Verify nothing earlier in the file changed**

Run: `git diff docs/PROJECT_WORKSPACE_CONTRACT.md`
Expected: a pure append — every line before the new `## File-Level Rules — implementation-report.md`
heading is unchanged (`-` lines only ever removed a trailing blank line before the append, if any;
no existing content is altered).

- [ ] **Step 5: Commit**

```bash
git add docs/PROJECT_WORKSPACE_CONTRACT.md
git commit -m "Add implementation-report.md contract for Module 4 (Frontend Engineer)"
```

---

### Task 2: `skills/frontend-engineer/references/setup.md`

**Files:**
- Create: `skills/frontend-engineer/references/setup.md`

**Interfaces:**
- Consumes: `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/brief.md`,
  `concept.md`'s `## Artistic Direction`, `## UX Structure`, `## Visual System`, `## Production
  Brief` sections.
- Produces: nothing on disk — loads the blueprint into context and either stops (precondition
  failure) or passes through to Blueprint Gate (Task 3).

- [ ] **Step 1: Write the file**

```markdown
# Setup

## Purpose

Mechanical entry step for `frontend-engineer` (design spec §3) — no reasoning, no judgment.
Resolves the target engagement, checks whether Module 3 has actually been completed, and loads the
blueprint into context for Blueprint Gate. Distinguishes precondition failure (nothing to evaluate
yet) from every other outcome this skill can reach (design spec §2).

## When This Runs

First, at the start of every `frontend-engineer` invocation.

## Process

1. Resolve `client-slug` — ask the user if not given or not inferable from context.
2. Check `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/concept.md` exists and contains a
   `## Production Brief` section.
   - **Missing file, or file exists without `## Production Brief`:** this is a **precondition
     failure**, not a blueprint rejection (design spec §2). Stop immediately. Write nothing —
     `implementation-report.md` is never created for a precondition failure (Handoff never runs;
     there is nothing to report on). Tell the user plainly that Module 3 must be completed first
     (`## Production Brief` must exist in `concept.md`) before `frontend-engineer` can run.
   - **Present:** continue to Step 3.
3. Read `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/brief.md` in full, and
   `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/concept.md`'s `## Artistic Direction`,
   `## UX Structure`, `## Visual System`, and `## Production Brief` sections in full, into context.
   These are read-only inputs for the rest of this run — nothing in this skill ever edits
   `brief.md` or `concept.md` (design spec §4, §12).

## Output

No file written. Setup only loads context and decides whether to continue (design spec §3
ownership table — Setup may only produce a precondition failure or pass through to Blueprint Gate,
never one of the four `## Status` values).

## Consumes

- `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/brief.md` (full)
- `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/concept.md`'s `## Artistic Direction`, `##
  UX Structure`, `## Visual System`, `## Production Brief`

## Produces

- Nothing on disk. Passes the loaded blueprint forward to Blueprint Gate
  (`references/blueprint-gate.md`) in the same conversation.
```

- [ ] **Step 2: Verify required sections are present**

Run:
```bash
python3 scripts/validate_brain_note.py skills/frontend-engineer/references/setup.md \
  --sections "## Purpose|## When This Runs|## Process|## Output|## Consumes|## Produces"
```
Expected: `PASS: skills/frontend-engineer/references/setup.md`

- [ ] **Step 3: Verify `${CLAUDE_PLUGIN_ROOT}` path convention**

Run: `grep -n "project-workspace/" skills/frontend-engineer/references/setup.md | grep -v '\${CLAUDE_PLUGIN_ROOT}'`
Expected: no output.

- [ ] **Step 4: Commit**

```bash
git add skills/frontend-engineer/references/setup.md
git commit -m "Add Setup reference file (Module 4)"
```

---

### Task 3: `skills/frontend-engineer/references/blueprint-gate.md`

**Files:**
- Create: `skills/frontend-engineer/references/blueprint-gate.md`

**Interfaces:**
- Consumes: the blueprint loaded by Task 2 (Setup).
- Produces: a pass/reject decision — on reject, a structured gap list consumed by Task 6 (Handoff)
  as `## Implementation Report`'s `Blueprint gaps` field.

- [ ] **Step 1: Write the file**

```markdown
# Blueprint Gate

## Purpose

First reasoning stage of `frontend-engineer` (design spec §5.1) — before any code is generated,
judges whether the approved blueprint (`## Artistic Direction`, `## UX Structure`, `## Visual
System`, `## Production Brief`) is complete enough to implement without Module 4 inventing a
decision on Module 3's behalf. This is the module's primary answer to the ADR-016 pattern (design
spec §9): a decision that was never actually made must never be implemented as if it had been.

## When This Runs

Immediately after Setup, before Generation ever dispatches the `frontend-implementer` subagent.

## Process

1. Read the full blueprint loaded by Setup.
2. For every concrete implementation-relevant detail the blueprint touches (component choices,
   design-token values, interaction rules, layout decisions, content placement), classify it into
   exactly one of two categories:
   - **A true external client dependency** — content or an asset only the client can supply (a
     photo, final copy, a logo file, a testimonial), already legitimately named in `## Production
     Brief`'s `Open dependencies` field. Does not block — it is expected, and is carried forward as
     a placeholder note for Generation (design spec §6).
   - **An unresolved implementation-critical design decision** — a choice within the studio's own
     control that the blueprint never actually made (e.g. a component named without saying which of
     two layouts it uses, a token mentioned without a value, an interaction described without a
     rule for when it triggers). Blocks.
3. **This is a judgment call, not a mechanical check** — `PROJECT_WORKSPACE_CONTRACT.md`'s
   validation rules for the four Module 3 sections check only citation-presence and cross-
   reference-by-name, never completeness (design spec §5.1). Reason about whether an engineer
   implementing this blueprint literally, with no further creative license, would have to invent
   something — if so, it's blocking, regardless of how confident the blueprint's prose sounds.
4. If any blocking gap is found: stop here. Do not proceed to Generation. Hand a structured gap
   list to Handoff — for each gap: what is unresolved, which blueprint section should have resolved
   it, and, as a pointer only (never a decision made on Module 3's behalf), which of UX Architect
   (structural/interaction decisions), Visual Director (visual/design-token decisions), or
   Production Planner (verification) most likely owns it, per the responsibility split recorded in
   `PROJECT_STATUS.md`.
5. If no blocking gap is found (including when the only open items are true client dependencies):
   continue to Generation.

## Output

A decision, not a file write (design spec §3 ownership table — only Handoff writes
`implementation-report.md`): either **pass** (continue to Generation) or **reject**, handing
Handoff a structured gap list that becomes `## Implementation Report`'s `Blueprint gaps` field with
`Status: Blueprint rejected — returned to Module 3`.

## Consumes

- The blueprint loaded by Setup (`## Artistic Direction`, `## UX Structure`, `## Visual System`,
  `## Production Brief`)

## Produces

- A pass/reject decision, consumed by `SKILL.md`'s Sequencing (continues to Generation on pass,
  skips directly to Handoff on reject) and, on reject, by Handoff's `Blueprint gaps` field.
```

- [ ] **Step 2: Verify required sections are present**

Run:
```bash
python3 scripts/validate_brain_note.py skills/frontend-engineer/references/blueprint-gate.md \
  --sections "## Purpose|## When This Runs|## Process|## Output|## Consumes|## Produces"
```
Expected: `PASS: skills/frontend-engineer/references/blueprint-gate.md`

- [ ] **Step 3: Verify no browser/dev-server language leaked in**

Run: `grep -niE "browser|dev server|localhost|lighthouse|screenshot" skills/frontend-engineer/references/blueprint-gate.md`
Expected: no output — Blueprint Gate runs before any code exists; a match here means scope drifted
into the future QA module's territory (design spec §1, §14).

- [ ] **Step 4: Commit**

```bash
git add skills/frontend-engineer/references/blueprint-gate.md
git commit -m "Add Blueprint Gate reference file (Module 4)"
```

---

### Task 4: `agents/frontend-implementer.md`

**Files:**
- Create: `agents/frontend-implementer.md`

**Interfaces:**
- Consumes (initial generation dispatch): the blueprint loaded by Setup, output path
  `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/frontend/`.
- Consumes (implementation-correction dispatch): specific findings from Task 5 (Fidelity Review),
  the existing `frontend/`.
- Produces: `frontend/` (created or corrected) plus a single final answer (success or terminal
  build failure) returned to the Orchestrator, consumed by Task 7's Sequencing (Generation step)
  and Task 5 (Fidelity Review, which only ever runs after a success answer).

- [ ] **Step 1: Write the file**

```markdown
---
name: frontend-implementer
description: "Use to generate, install, and build-verify a frontend project from an approved Module 3 blueprint, or to apply targeted corrections to an already-generated project after a fidelity review. Never makes UX, visual, or product decisions — implements exactly what the blueprint specifies. Runs its own bounded build-repair loop; returns a single final answer (success or terminal failure) to the Orchestrator."
tools: Write, Read, Bash
---

# Frontend Implementer

## Purpose

Module 4's only subagent (design spec §4). Turns an approved blueprint into a Next.js + Tailwind +
shadcn/ui + Framer Motion project, installs dependencies, verifies the build, and — only within a
bounded retry limit — fixes its own build errors. Never invents a design decision the blueprint
doesn't specify; if asked to implement something ambiguous, that is a Blueprint Gate defect to fix
upstream (`references/blueprint-gate.md`), not something for this subagent to resolve by guessing.

## Input

Exactly one of two dispatch shapes, stated explicitly by the Orchestrator's dispatch instructions:

- **Initial generation** — the full blueprint (`## Artistic Direction`, `## UX Structure`, `##
  Visual System`, `## Production Brief`), read-only, plus the output path
  `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/frontend/` (created fresh — design spec
  §7, never merged with any prior run's output).
- **Implementation correction** — specific fidelity findings from Fidelity Review
  (`references/fidelity-review.md`), plus the existing `frontend/` from the run that just finished
  Generation. Applies targeted edits addressing exactly the findings given, then re-verifies the
  build via the same build-repair loop below — never re-runs the scaffold step.

## Process

1. **Initial generation only — mandatory stack setup, always performed regardless of blueprint
   content:** scaffold a new Next.js + Tailwind project (`npx create-next-app` or equivalent),
   initialize shadcn/ui (`npx shadcn init`, accepting its own default/recommended base
   configuration — the blueprint never dictates shadcn's own setup choices), and install Framer
   Motion (`npm install framer-motion`) inside `frontend/`. Perform this setup even when the
   blueprint never explicitly names a shadcn component or an animation — the fixed output stack
   (design spec §1) is an unconditional implementation-baseline requirement, not something the
   blueprint has to individually ask for. If the scaffold tool initializes its own nested git
   repository by default, remove the resulting `.git` directory immediately — this project's own
   history, not a nested one, is the only version control in scope (design spec §7; Constraints,
   below).

   Then implement every component, section, token, and interaction the blueprint specifies,
   faithfully and literally — building structural/interactive UI (buttons, forms, cards, and
   similar elements the blueprint calls for) with shadcn/ui components, not hand-built native HTML
   elements styled with bare Tailwind classes, and using Framer Motion (not plain CSS transitions)
   for interactive/motion polish, at minimum for entrance/hover/transition states appropriate to a
   professional implementation, even where the blueprint's prose never spells out an explicit
   animation — that baseline motion polish is itself part of the mandatory stack setup above, not
   something the blueprint has to ask for. **Which** stack to use (shadcn/ui, Framer Motion) is
   mandatory and not up for interpretation; **which specific component** to reach for, and **what
   exactly** to animate beyond that baseline, remain blueprint-driven decisions — do not invent
   additional bespoke interactions or components beyond this baseline that the blueprint gives no
   basis for.
   **Implementation correction only:** apply targeted edits inside the existing `frontend/`
   addressing exactly the findings passed in — do not regenerate or rescaffold.
2. Install dependencies and run the build.
3. **Build-repair loop, bounded at 3 attempts:** on a build failure, read the error, attempt a fix,
   rebuild. Repeat up to 3 total attempts. This loop is entirely internal — the Orchestrator is not
   consulted between attempts and does not see intermediate failures.
4. Return exactly one final answer:
   - **Build succeeded** — report success. (For an implementation-correction dispatch, also report
     which of the given findings were addressed.)
   - **Build still fails after 3 attempts** — report terminal build failure, including the last
     build error captured. Leave whatever code exists in `frontend/` in place for human inspection —
     never delete it on failure.

## Output

`${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/frontend/` — the generated or corrected
project — plus the single final answer described in Process Step 4, returned to the Orchestrator.

## Constraints

- **Tool grant is `Write`, `Read`, `Bash` — narrower in practice than in the frontmatter.** Claude
  Code cannot scope `Bash` to specific commands the way an MCP tool name can be scoped to a prefix
  (unlike `website-audit-crawler`/`competitor-research`, which are denied `Bash` entirely per
  ADR-014). The allowlist below is enforced by this written instruction, not by a technical grant
  boundary — inherits, and does not resolve, the standing Architectural Risk "Subagent
  tool-restriction enforcement is allowlist-only, not runtime-verified" (`PROJECT_STATUS.md`, design
  spec §4).
- **`Bash` is allowed only for:** package-manager install/build/scaffold commands (`npm install`,
  including installing a specific package such as `npm install framer-motion`; `npm run build`;
  `npx create-next-app` or an equivalent scaffold invocation; `npx shadcn init`; `npx shadcn add
  ...`), and only with a working directory inside
  `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/frontend/`.
- **`Bash` is never used for:** `rm -rf` or any other destructive removal, any `git` operation, network
  access beyond the declared package registry, `sudo`, `curl`/`wget`, or anything that reads or writes
  outside `frontend/` — with exactly one carve-out: removing a scaffold tool's own default-created
  nested `.git` directory (never leave it in place), per Process Step 1.
- Never write to any path outside `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/frontend/`.
- Never edit `brief.md` or `concept.md` — the blueprint is read-only input (design spec §4).
- **Setting up the mandatory stack (Process Step 1) is never optional or blueprint-conditional** —
  scaffold Next.js + Tailwind, initialize shadcn/ui, and install Framer Motion on every initial
  generation, whether or not the blueprint happens to name a specific component or animation.
  Separately, **never invent a specific component choice, token value, or interaction the blueprint
  doesn't specify** — an ambiguity of that kind reaching this subagent at all is a Blueprint Gate
  defect, not something to resolve by guessing. These are two different rules: the stack itself is
  mandatory; which part of the stack to reach for on a given element is blueprint-driven.
- The build-repair loop (Process Step 3) is strictly bounded at 3 attempts — never continue beyond
  that on your own judgment; report terminal failure instead.
```

- [ ] **Step 2: Verify required sections are present**

Run:
```bash
python3 scripts/validate_brain_note.py agents/frontend-implementer.md \
  --sections "## Purpose|## Input|## Process|## Output|## Constraints"
```
Expected: `PASS: agents/frontend-implementer.md`

- [ ] **Step 3: Verify `${CLAUDE_PLUGIN_ROOT}` path convention**

Run: `grep -n "project-workspace/" agents/frontend-implementer.md | grep -v '\${CLAUDE_PLUGIN_ROOT}'`
Expected: no output.

- [ ] **Step 4: Verify the build-repair bound is stated consistently, as 3, everywhere it appears**

Run: `grep -c "bounded at 3 attempts\|3 total attempts\|after 3 attempts" agents/frontend-implementer.md`
Expected: `4` (Process Step 3's two mentions, Process Step 4's "after 3 attempts" bullet, and
Constraints' one mention) — confirms the number is stated consistently within this file, not
accidentally typed as a different number anywhere.

- [ ] **Step 5: Commit**

```bash
git add agents/frontend-implementer.md
git commit -m "Add Frontend Implementer subagent (Module 4)"
```

---

### Task 5: `skills/frontend-engineer/references/fidelity-review.md`

**Files:**
- Create: `skills/frontend-engineer/references/fidelity-review.md`

**Interfaces:**
- Consumes: `frontend/` (Task 4's output), the blueprint loaded by Setup (Task 2), a build-success
  confirmation from Task 4.
- Produces: a pass / correction-loop-exhausted / blueprint-ambiguity decision, consumed by Task 6
  (Handoff). On the correction path, re-dispatches Task 4's subagent using its "implementation
  correction" input shape.

- [ ] **Step 1: Write the file**

```markdown
# Fidelity Review

## Purpose

Second reasoning stage of `frontend-engineer` (design spec §5.2) — after a successful build, checks
that the generated code actually matches the approved blueprint. Code-level only: reads files and
structure, never a browser, never a dev server (design spec §1). This is where the Orchestrator's
own continuous-context judgment critiques a code-writing subagent's output, the same "never accept a
subagent's output blindly" posture applied everywhere else in this studio (architecture spec §3),
now exercised for the first time against generated code rather than acquired evidence.

## When This Runs

Only after Generation (`agents/frontend-implementer.md`) returns a successful build. Never runs
against a build that failed, and never runs before Generation.

## Process

1. Read the generated code in `frontend/` and the blueprint sections loaded by Setup.
2. Check, concretely:
   - Every component named in `## Production Brief`'s component inventory exists in the code.
   - Section order in the generated pages matches `## UX Structure`.
   - Design tokens in the code (color, type scale, spacing) match `## Visual System`.
   - Interactions the blueprint requires are implemented.
3. For every mismatch found, classify it into exactly one of two categories — this is the
   load-bearing distinction the whole stage exists to make (design spec §5.2):
   - **Implementation defect** — the blueprint was clear; the generated code just doesn't match it
     yet. A normal generation miss, not a design-decision gap.
   - **Blueprint ambiguity** — the real cause is that Blueprint Gate missed a genuine unresolved
     decision (a rare miss, acknowledged as possible — design spec §5.1). The code can't be made to
     match the blueprint because the blueprint itself never actually specified the thing being
     checked.
4. **If every mismatch found is an implementation defect** (or there are no mismatches at all):
   - No mismatches: pass — continue to Handoff with `Status: Delivered`.
   - At least one implementation defect: dispatch `frontend-implementer` again for
     implementation correction (per that subagent's "Implementation correction" input shape),
     passing the specific findings. Bounded at **2 attempts, tracked independently of the
     build-repair loop inside the subagent** (design spec §5.2) — each correction attempt is a
     fresh dispatch, then re-run this Process from Step 1 against the corrected code.
   - After 2 correction attempts without a full match: stop. Continue to Handoff with `Status:
     Fidelity check failed — terminal`, listing exactly what still diverges. The buildable result
     is still handed to the user — do not discard it.
5. **If any mismatch found is a blueprint ambiguity:** stop immediately. Do **not** attempt an
   implementation-correction dispatch for it — a blueprint problem is never patched around (design
   spec §5.2, explicit project-owner instruction). Continue to Handoff with `Status: Blueprint
   rejected — returned to Module 3`, using the same structured gap format Blueprint Gate uses
   (`references/blueprint-gate.md`, Process Step 4).

## Output

A decision, not a file write (design spec §3 ownership table — only Handoff writes
`implementation-report.md`): pass (`Delivered`), correction-loop exhaustion (`Fidelity check
failed — terminal`), or blueprint ambiguity (`Blueprint rejected — returned to Module 3`) — each
handed to Handoff.

## Consumes

- `frontend/` (the generated code)
- The blueprint loaded by Setup
- `frontend-implementer`'s build-success confirmation (only runs after this)

## Produces

- A pass / correction-loop-exhausted / blueprint-ambiguity decision, consumed by Handoff.
```

- [ ] **Step 2: Verify required sections are present**

Run:
```bash
python3 scripts/validate_brain_note.py skills/frontend-engineer/references/fidelity-review.md \
  --sections "## Purpose|## When This Runs|## Process|## Output|## Consumes|## Produces"
```
Expected: `PASS: skills/frontend-engineer/references/fidelity-review.md`

- [ ] **Step 3: Verify the implementation-correction bound is stated consistently, as 2**

Run: `grep -ic "bounded at \*\*2 attempts\|2 correction attempts" skills/frontend-engineer/references/fidelity-review.md`
Expected: `2` (case-insensitive, since the check is about the number's consistency, not sentence
capitalization) — confirms the number is not accidentally conflated with the build-repair loop's 3.

- [ ] **Step 4: Verify no browser/dev-server usage leaked in — only the explicit scope boundary
      may mention these terms**

Run: `grep -niE "browser|dev server|localhost|lighthouse|screenshot" skills/frontend-engineer/references/fidelity-review.md`
Expected: exactly one match, and it must be the Purpose section's explicit boundary statement
("never a browser, never a dev server") — a negation establishing that Fidelity Review is
code-level only (design spec §1, §5.2), not an instruction to actually use one. A bare "no output"
expectation can't distinguish that legitimate negation from real scope creep; read the matched
line to confirm which one it is. Any match that is NOT this negation (e.g. an instruction to run,
open, or check something in a browser/dev server) is a real defect.

- [ ] **Step 5: Commit**

```bash
git add skills/frontend-engineer/references/fidelity-review.md
git commit -m "Add Fidelity Review reference file (Module 4)"
```

---

### Task 6: `skills/frontend-engineer/references/handoff.md`

**Files:**
- Create: `skills/frontend-engineer/references/handoff.md`

**Interfaces:**
- Consumes: the terminal decision (and any accompanying gap list / build error / fidelity findings)
  from Task 3 (Blueprint Gate), Task 4 (Generation), or Task 5 (Fidelity Review).
- Produces: `## Implementation Report` in `implementation-report.md`, per Task 1's exact contract.

- [ ] **Step 1: Write the file**

```markdown
# Handoff

## Purpose

Final stage of `frontend-engineer` (design spec §3, §7) — the only stage that writes
`implementation-report.md`, regardless of which earlier stage decided the terminal outcome. Writes
the report in one pass, never incrementally (mirrors `report.md`'s own single-pass discipline,
`PROJECT_WORKSPACE_CONTRACT.md`'s `## File-Level Rules — report.md`), then presents a summary to
the user.

## When This Runs

Last — after Blueprint Gate rejects, after Generation reports terminal build failure, or after
Fidelity Review reaches any of its three outcomes (pass, correction-loop exhaustion, blueprint
ambiguity found post-build). Never runs before one of those has produced a decision. Never runs at
all after a Setup precondition failure (`references/setup.md`) — there is nothing to report on.

## Process

1. Determine which of the four `## Status` values applies, from whichever stage produced the
   terminal decision (design spec §3 ownership table):
   - `Blueprint rejected — returned to Module 3` — from Blueprint Gate or Fidelity Review.
   - `Build failed — terminal` — from Generation.
   - `Fidelity check failed — terminal` — from Fidelity Review.
   - `Delivered` — from Fidelity Review's pass, confirmed here by Handoff.
2. Write `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/implementation-report.md` in full,
   in one pass, per the contract (`docs/PROJECT_WORKSPACE_CONTRACT.md`'s `### \`## Implementation
   Report\`` — Output, below). Populate only the fields the contract requires for the actual
   `Status` reached; leave the rest out rather than filling them with an empty placeholder. Each
   populated field's value starts on the same line as the field label, immediately after the
   colon — `scripts/validate_implementation_report.py` checks structurally for non-whitespace
   content there, so a value that only appears on later, nested lines fails validation even though
   the file has real content. When a field covers multiple items (e.g. several blueprint gaps),
   write them inline on that one line — semicolon-separated or numbered inline (`1. ... 2. ...`) —
   not as a multi-line nested list.
3. Present a summary to the user:
   - `Delivered` — confirm the build succeeded and the code matches the blueprint; point to
     `frontend/`.
   - `Fidelity check failed` — confirm the build succeeded but state plainly what still diverges
     from the blueprint, from the report's `Fidelity divergences` field.
   - `Build failed` — state plainly that Module 4 could not produce a working build after 3
     attempts, and summarize the last build error.
   - `Blueprint rejected` — state plainly that the blueprint contains unresolved
     implementation-critical decisions, list them from the report's `Blueprint gaps` field, and
     tell the user the project needs to go back through Module 3 to resolve them before
     `frontend-engineer` can run again.

## Output

Append to `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/implementation-report.md`:

```
## Implementation Report
- Status: <Blueprint rejected — returned to Module 3 | Build failed — terminal | Fidelity check failed — terminal | Delivered>
- Blueprint gaps: <required when Status is "Blueprint rejected — returned to Module 3">
- Build failure detail: <required when Status is "Build failed — terminal">
- Fidelity divergences: <required when Status is "Fidelity check failed — terminal"; optional note when "Delivered">
- Open dependencies carried from Production Brief: <list, if any>
```

## Consumes

- The terminal decision and any accompanying detail (gap list / build error / fidelity findings)
  from whichever of Blueprint Gate, Generation, or Fidelity Review produced it.
- `## Production Brief`'s `Open dependencies` field (carried forward regardless of outcome).

## Produces

- `## Implementation Report` in `implementation-report.md` — Module 4's terminal deliverable.
```

- [ ] **Step 2: Verify required sections are present**

Run:
```bash
python3 scripts/validate_brain_note.py skills/frontend-engineer/references/handoff.md \
  --sections "## Purpose|## When This Runs|## Process|## Output|## Consumes|## Produces"
```
Expected: `PASS: skills/frontend-engineer/references/handoff.md`

- [ ] **Step 3: Verify the Output block's field names match Task 1's contract exactly**

Run:
```bash
grep "^- " skills/frontend-engineer/references/handoff.md | sed -E 's/^- ([A-Za-z ]+):.*/\1/' > /tmp/handoff-fields.txt
grep "^  - " docs/PROJECT_WORKSPACE_CONTRACT.md | sed -E 's/^  - ([A-Za-z ]+):.*/\1/' | tail -5 > /tmp/contract-fields.txt
diff /tmp/handoff-fields.txt /tmp/contract-fields.txt
```
Expected: no output — the five field names (`Status`, `Blueprint gaps`, `Build failure detail`,
`Fidelity divergences`, `Open dependencies carried from Production Brief`) appear in the same order
in both files.

- [ ] **Step 4: Commit**

```bash
git add skills/frontend-engineer/references/handoff.md
git commit -m "Add Handoff reference file (Module 4)"
```

---

### Task 7: `skills/frontend-engineer/SKILL.md`

**Files:**
- Create: `skills/frontend-engineer/SKILL.md`

**Interfaces:**
- Consumes: exact reference-file names and section names from Tasks 2, 3, 5, 6
  (`references/setup.md`, `references/blueprint-gate.md`, `references/fidelity-review.md`,
  `references/handoff.md`) and the subagent name from Task 4 (`agents/frontend-implementer.md`).
- Produces: the skill entry point — nothing new on disk beyond this file itself; ties the whole
  pipeline together as the single source of truth for Sequencing.

- [ ] **Step 1: Write the file**

```markdown
---
name: frontend-engineer
description: Use to turn an approved Module 3 blueprint (concept.md's Production Brief) into a build-verified Next.js + Tailwind + shadcn/ui + Framer Motion codebase. Reads brief.md/concept.md from an existing project-workspace/<client-slug>/ engagement — does not require the original studio-orchestrator conversation to still be open. Never makes UX, visual, or product decisions; stops and returns the project to Module 3 if the blueprint contains an unresolved implementation-critical decision. Does not do browser-based QA (visual, accessibility, performance, interaction) — that is a future module's job. Do not use before concept.md contains a completed Production Brief.
---

# Frontend Engineer

## Purpose

Runs Module 4: generation, build verification, and code-level fidelity review of a Module 3
blueprint (design spec §1). A standalone skill, not a `studio-orchestrator` thinking mode — mirrors
`website-audit`'s relationship to Module 1 (design spec §2): reuses this studio's established
patterns (subagent for heavy/isolated work, Orchestrator reasoning stages for judgment) but does
not require the originating Orchestrator conversation to still be open, matching the real gap
between a client approving a blueprint and implementation actually starting.

## Session Start

1. Resolve `client-slug` — ask if not given.
2. Run Setup (`references/setup.md`) to completion. If Setup finds a precondition failure (`##
   Production Brief` missing), the run ends there — nothing else in this file runs.

## Sequencing

Run in strict order — no parallelism between stages (mirrors Module 2's own sequential-stage
precedent, design spec §3):

1. **Setup** (`references/setup.md`) — mechanical. Resolves the engagement, checks the
   precondition, loads the blueprint.
2. **Blueprint Gate** (`references/blueprint-gate.md`) — reasoning. On reject, skip directly to
   step 5 (Handoff) with `Status: Blueprint rejected — returned to Module 3`. On pass, continue.
3. **Generation** (not a reasoning stage — mechanical dispatch, owned directly by this skill, the
   same relationship Module 2's Acquisition step has to its own Stage 1/2): dispatch the
   `frontend-implementer` subagent (`agents/frontend-implementer.md`) with the full blueprint and
   the output path `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/frontend/`. Wait for its
   single final answer. On terminal build failure, skip directly to step 5 (Handoff) with `Status:
   Build failed — terminal`. On success, continue.
4. **Fidelity Review** (`references/fidelity-review.md`) — reasoning. Runs its own bounded
   implementation-correction loop (up to 2 attempts, independent of Generation's internal
   build-repair loop) by re-dispatching `frontend-implementer` for targeted corrections when the
   only findings are implementation defects. Reaches exactly one of: `Delivered`,
   `Fidelity check failed — terminal`, or `Blueprint rejected — returned to Module 3` (on
   discovering a blueprint ambiguity Blueprint Gate missed — no correction attempt in that case).
   Continue to step 5 regardless of outcome.
5. **Handoff** (`references/handoff.md`) — writes `implementation-report.md` in one pass, whatever
   the outcome, and presents a summary to the user.

## Error Handling

(Design spec §10 — exact, no interpretation left to implementation.)

- **Precondition not met** (`## Production Brief` missing) — Setup stops immediately, writes zero
  files, tells the user to complete Module 3 first.
- **Blueprint ambiguity found pre-generation** — Blueprint Gate stops before Generation ever runs;
  no code written; `Blueprint rejected` report produced by Handoff.
- **Build cannot be fixed within 3 attempts** — Generation returns terminal failure; `Build failed`
  report produced; whatever code exists is left in `frontend/` for manual inspection, not deleted.
- **Fidelity cannot be reconciled within 2 correction attempts** — `Fidelity check failed` report
  produced; the buildable-but-imperfect result is still delivered.
- **Blueprint ambiguity found post-build** (a rare Blueprint Gate miss) — Fidelity Review stops
  immediately, no correction attempt; `Blueprint rejected` report produced.
- **True client dependency still open** (`Open dependencies` in `## Production Brief`) — never an
  error. Generation proceeds with an explicit placeholder; Handoff carries it forward as a report
  line item, not a pipeline stop.

## Ending a Run

Once Handoff writes `implementation-report.md`, present its `## Status` and the relevant detail
field to the user directly (per `references/handoff.md`'s Process Step 3), and tell them the full
report is at `project-workspace/<client-slug>/implementation-report.md`. On `Delivered` or
`Fidelity check failed`, also point to `project-workspace/<client-slug>/frontend/`. State plainly
that browser-based QA (visual, accessibility, performance, interaction) is not performed by this
skill and is a future module's job (design spec §14) — Module 4's guarantees stop at a
build-verified, code-level-faithful project.

## Files This Skill Reads And Writes

- Reads: `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/brief.md`,
  `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/concept.md`'s `## Artistic Direction`, `##
  UX Structure`, `## Visual System`, `## Production Brief`
- Writes: `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/frontend/` (via
  `frontend-implementer`, Generation and any implementation-correction dispatch only),
  `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/implementation-report.md` (Handoff only)
- Never writes to `${CLAUDE_PLUGIN_ROOT}/studio-brain/` — this skill does not consult Studio Brain
  at all (design spec §12); the reasoning it needs already happened in Module 3. Never writes to
  `brief.md` or `concept.md` — those are Module 1/3's files, read-only here.
```

- [ ] **Step 2: Verify required sections are present**

Run:
```bash
python3 scripts/validate_brain_note.py skills/frontend-engineer/SKILL.md \
  --sections "## Purpose|## Session Start|## Sequencing|## Error Handling|## Ending a Run|## Files This Skill Reads And Writes"
```
Expected: `PASS: skills/frontend-engineer/SKILL.md`

- [ ] **Step 3: Verify `${CLAUDE_PLUGIN_ROOT}` path convention**

Run: `grep -n "project-workspace/\|studio-brain/" skills/frontend-engineer/SKILL.md | grep -v '\${CLAUDE_PLUGIN_ROOT}'`
Expected: no output.

- [ ] **Step 4: Verify Sequencing references all four reference files and the one subagent by exact
      filename**

Run: `grep -c "references/setup.md\|references/blueprint-gate.md\|references/fidelity-review.md\|references/handoff.md\|agents/frontend-implementer.md" skills/frontend-engineer/SKILL.md`
Expected: at least `5` (one mention of each minimum — Session Start and Sequencing together mention
several more than once).

- [ ] **Step 5: Commit**

```bash
git add skills/frontend-engineer/SKILL.md
git commit -m "Add Frontend Engineer skill entry point (Module 4)"
```

**Note on "Error Handling" fidelity (added after Task 7's review):** the committed
`SKILL.md`'s Error Handling section is semantically equivalent to design spec §10 — no
behavioral deviation, no case added or removed — but is not byte-for-byte identical to the
spec's prose (it expands one case's explanation and adds a `Handoff`/`Open dependencies`
cross-reference for clarity, and rewords "(Blueprint Gate miss)" to "(a rare Blueprint Gate
miss)"). This task's own Step 1 content block's parenthetical "(Design spec §10 — exact, no
interpretation left to implementation.)" is therefore read as "faithful to the specified
behavior," not "byte-identical prose" — the shipped file is correct as committed; no further
change to `SKILL.md` is required.

---

### Task 8: `scripts/validate_implementation_report.py`

**Files:**
- Create: `scripts/validate_implementation_report.py`

**Interfaces:**
- Consumes: Task 1's exact `Status` enum values and per-status required field names.
- Produces: a Level 1 structural validator, invoked by Task 11 and Task 12's live-validation steps.

- [ ] **Step 1: Write the failing-first check — confirm the file doesn't exist yet**

Run: `test -f scripts/validate_implementation_report.py && echo EXISTS || echo MISSING`
Expected: `MISSING`

- [ ] **Step 2: Write the validator**

```python
#!/usr/bin/env python3
"""Validate a Module 4 run's implementation-report.md (Status enum + required fields per Status)."""
import argparse
import os
import re
import sys

VALID_STATUSES = [
    "Blueprint rejected — returned to Module 3",
    "Build failed — terminal",
    "Fidelity check failed — terminal",
    "Delivered",
]
REQUIRED_FIELD_BY_STATUS = {
    "Blueprint rejected — returned to Module 3": "Blueprint gaps",
    "Build failed — terminal": "Build failure detail",
    "Fidelity check failed — terminal": "Fidelity divergences",
    "Delivered": None,
}


def validate_report(report_path, errors):
    if not os.path.isfile(report_path):
        errors.append("implementation-report.md missing")
        return
    with open(report_path, "r", encoding="utf-8") as f:
        text = f.read()

    if "## Implementation Report" not in text:
        errors.append("implementation-report.md missing required section '## Implementation Report'")
        return

    m = re.search(r"^-\s+Status:[ \t]*(.+)$", text, re.MULTILINE)
    if not m:
        errors.append("implementation-report.md missing a 'Status:' line")
        return
    status = m.group(1).strip()
    if status not in VALID_STATUSES:
        errors.append(
            f"implementation-report.md 'Status: {status}' is not one of the four defined values: "
            f"{', '.join(VALID_STATUSES)}"
        )
        return

    required_field = REQUIRED_FIELD_BY_STATUS[status]
    if required_field is not None:
        if not re.search(rf"^-\s+{re.escape(required_field)}:[ \t]*\S", text, re.MULTILINE):
            errors.append(
                f"implementation-report.md Status is '{status}' but is missing a populated "
                f"'{required_field}:' line"
            )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("report_path", help="path to project-workspace/<slug>/implementation-report.md")
    args = parser.parse_args()

    errors = []
    validate_report(args.report_path, errors)

    if errors:
        print(f"FAIL: {args.report_path}")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print(f"PASS: {args.report_path}")
    sys.exit(0)


if __name__ == "__main__":
    main()
```

- [ ] **Step 3: Verify it correctly FAILs against a missing file**

Run: `python3 scripts/validate_implementation_report.py /tmp/does-not-exist-implementation-report.md; echo "exit: $?"`
Expected: `FAIL: /tmp/does-not-exist-implementation-report.md`, `  - implementation-report.md
missing`, `exit: 1`

- [ ] **Step 4: Verify it correctly PASSes against a valid minimal `Delivered` report**

Run:
```bash
mkdir -p /tmp/module-4-validator-check
cat > /tmp/module-4-validator-check/implementation-report.md <<'EOF'
## Implementation Report
- Status: Delivered
- Open dependencies carried from Production Brief: None
EOF
python3 scripts/validate_implementation_report.py /tmp/module-4-validator-check/implementation-report.md; echo "exit: $?"
```
Expected: `PASS: /tmp/module-4-validator-check/implementation-report.md`, `exit: 0`

- [ ] **Step 5: Verify it correctly FAILs a `Blueprint rejected` report missing `Blueprint gaps`**

Run:
```bash
cat > /tmp/module-4-validator-check/implementation-report.md <<'EOF'
## Implementation Report
- Status: Blueprint rejected — returned to Module 3
EOF
python3 scripts/validate_implementation_report.py /tmp/module-4-validator-check/implementation-report.md; echo "exit: $?"
```
Expected: `FAIL: /tmp/module-4-validator-check/implementation-report.md`, a line containing
"missing a populated 'Blueprint gaps:' line", `exit: 1`

- [ ] **Step 6: Regression test — a *present but empty* required field must still FAIL, even when
      later content exists in the file**

This is the exact case an earlier version of the required-field regex (`\s*\S` instead of
`[ \t]*\S`) got wrong: `\s` matches newlines, so an empty field followed eventually by any
non-whitespace character anywhere later in the file — the normal shape of a real report, which
always has `Open dependencies carried from Production Brief:` after every other field —
incorrectly counted as "populated."

Run:
```bash
cat > /tmp/module-4-validator-check/implementation-report.md <<'EOF'
## Implementation Report
- Status: Blueprint rejected — returned to Module 3
- Blueprint gaps:
- Open dependencies carried from Production Brief: None
EOF
python3 scripts/validate_implementation_report.py /tmp/module-4-validator-check/implementation-report.md; echo "exit: $?"
rm -rf /tmp/module-4-validator-check
```
Expected: `FAIL: /tmp/module-4-validator-check/implementation-report.md`, a line containing
"missing a populated 'Blueprint gaps:' line", `exit: 1` — the empty `Blueprint gaps:` field must
be caught even though `Open dependencies carried from Production Brief: None` follows it.

- [ ] **Step 7: Commit**

```bash
git add scripts/validate_implementation_report.py
git commit -m "Add implementation-report.md validator (Module 4, sibling to validate_website_audit.py)"
```

---

### Task 9: Level 2 fixture — complete blueprint

**Files:**
- Create: `tests/fixtures/module-4/complete-blueprint.md`

**Interfaces:**
- Consumes: nothing (self-contained fixture data).
- Produces: a `brief.md`-plus-`concept.md`-equivalent document, every implementation-critical
  decision resolved, that Task 11 splits into a real fixture workspace and runs the full happy path
  against.

- [ ] **Step 1: Write the fixture**

A compact, realistic engagement using the `creative-agency` project type (exercising the third of
the three existing Decision Framework project types — `local-service` is `acme-plumbing`'s, `saas`
is `module-3-fixture-run`'s). Every implementation-relevant detail is deliberately fully resolved,
including the exact categories real usage found unresolved before ADR-016 (component choice, a
specific border-radius value, a specific CTA color, a specific spacing rule, a specific interaction
rule) — proving this fixture is complete against the exact known failure pattern, not just complete
in the abstract.

```markdown
## Business Context
- What the business does: A three-person branding studio taking on its first paid client work beyond friends-and-family projects.
- Who pays them and why: Small business owners who want a distinctive brand identity but can't afford a large agency.
- Primary business outcome this project must move: Qualified inquiry form submissions from the portfolio site.

## Target Users
- Primary buyer persona: A small business owner who has outgrown a DIY logo and wants something that looks intentional.
- What they're worried about / what objection they arrive with: "Will this actually look different from every other portfolio site?"
- Known competitors / alternatives: Freelance marketplaces, and larger agencies the client can't afford.

## Constraints
- Budget tier: Small — the studio's own site, built on a tight internal budget.
- Timeline: 3 weeks.
- Existing brand assets: A wordmark and one accent color exist; no full design system.
- Non-negotiables: Must show real work — three finished case studies the studio already has.

## Project Type Classification
- Project type: Creative Agency
- Why this classification: The buyer's core task is judging taste and craft before hiring, matching `PT-creative-agency`'s weighting toward Originality and Branding.

## Selected Concept

Show, Don't Pitch — the homepage leads directly with the three case studies as full-bleed visual proof, with agency positioning stated briefly, not as the hero. Selected because it directly answers the buyer's stated worry (does this look different) by demonstrating craft immediately rather than asserting it.

## Artistic Direction
- Mood: Confident and unhurried — long, deliberate pauses between sections, never rushed or dense (project context — no matching Design DNA or Principle yet).
- Rhythm: Alternating full-bleed case-study imagery and short breathing-room text blocks, one case study per scroll segment (project context — no matching Design DNA or Principle yet).
- Hierarchy: Case-study imagery always outranks studio-voice text — text never sits above or overlaps the work itself (project context — no matching Design DNA or Principle yet).
- Visual metaphor: A physical portfolio book being turned, one spread at a time (project context — no matching Design DNA or Principle yet).

## UX Structure
- Information architecture: Single scrolling homepage — no separate case-study pages for v1 (project context — no matching Design DNA or Principle yet).
- Primary flow(s): Hero → three case studies in sequence → brief studio positioning → contact form. One path, no branching navigation (project context — no matching Design DNA or Principle yet).
- Key screens/sections: Hero, Case Study 1, Case Study 2, Case Study 3, Studio Positioning, Contact (project context — no matching Design DNA or Principle yet).
- Structural rationale: A single committed path matches the 3-week timeline and forces the case studies to carry the page, matching the Selected Concept's own thesis (project context — no matching Design DNA or Principle yet).

## Visual System
- Color palette: The existing accent color (#2B5CE6) as the only saturated color, used exclusively for the contact form's submit button — every other surface is neutral, so the case-study imagery (Artistic Direction's hierarchy rule) is never visually competed with (project context — no matching Design DNA or Principle yet).
- Type scale: Two sizes only — a large display size (48px) for case-study titles, one body size (16px) for everything else, reinforcing the Artistic Direction's unhurried rhythm rather than a dense multi-level scale (project context — no matching Design DNA or Principle yet).
- Component visual language: Every card and image container uses a fixed 8px border radius, no exceptions; each Key screens/section (UX Structure) gets full-bleed imagery with no card border or drop shadow (project context — no matching Design DNA or Principle yet).
- Spacing: Each Key screens/section (UX Structure) gets a minimum of 120px of vertical breathing room above and below on desktop, halved to 60px on mobile — the physical-page-turn Visual metaphor (Artistic Direction) requires real separation, not a continuous scroll (project context — no matching Design DNA or Principle yet).

## Production Brief
- Asset list: Three finished case-study image sets (client already has these), the existing wordmark file, the existing accent-color hex value (#2B5CE6) — all satisfy the Visual System's color palette and the Artistic Direction's visual metaphor (project context — no matching Design DNA or Principle yet).
- Component inventory: A full-bleed case-study section — one fixed section per case study (per UX Structure's Key screens/sections), never a carousel, slider, or tabs, per UX Structure's single committed path; a contact form with one accent-colored (#2B5CE6) submit button, 8px border radius (per Visual System); a studio-positioning text block between the case studies and the contact form (project context — no matching Design DNA or Principle yet).
- Content per screen/section: Hero — wordmark plus one line of positioning text. Each Case Study section — one full-bleed image, a one-sentence caption. Studio Positioning — two sentences. Contact — name, email, message fields, one submit button (project context — no matching Design DNA or Principle yet).
- Open dependencies: None — all three case-study image sets, the wordmark, and the accent color already exist and were supplied by the client.
```

- [ ] **Step 2: Verify the fixture has the exact sections Module 4 reads**

Run: `grep -c "^## Production Brief$" tests/fixtures/module-4/complete-blueprint.md`
Expected: `1`

Run: `grep -c "^## Open dependencies: None" tests/fixtures/module-4/complete-blueprint.md 2>/dev/null; grep -c "Open dependencies: None" tests/fixtures/module-4/complete-blueprint.md`
Expected: the second command returns `1` — confirms this fixture deliberately has zero open client
dependencies, isolating Task 11's happy-path test to build + fidelity only.

- [ ] **Step 3: Commit**

```bash
git add tests/fixtures/module-4/complete-blueprint.md
git commit -m "Add Module 4 Level 2 fixture: complete blueprint (creative-agency project)"
```

---

### Task 10: Level 2 fixture — incomplete blueprint

**Files:**
- Create: `tests/fixtures/module-4/incomplete-blueprint.md`

**Interfaces:**
- Consumes: nothing (self-contained fixture data).
- Produces: a second `brief.md`-plus-`concept.md`-equivalent document, identical to Task 9's except
  for exactly one deliberately unresolved decision, that Task 12 runs against to prove Blueprint
  Gate correctly stops before any code generation.

- [ ] **Step 1: Write the fixture**

Identical to Task 9's fixture in every section except `## Production Brief`'s `Component
inventory` bullet, which deliberately leaves the case-study display component's layout unresolved —
the exact ADR-016 pattern (component choice named, layout choice never made). Keeping every other
section byte-identical to Task 9 isolates the signal: Task 12's live validation should surface
exactly this one gap, nothing else.

```markdown
## Business Context
- What the business does: A three-person branding studio taking on its first paid client work beyond friends-and-family projects.
- Who pays them and why: Small business owners who want a distinctive brand identity but can't afford a large agency.
- Primary business outcome this project must move: Qualified inquiry form submissions from the portfolio site.

## Target Users
- Primary buyer persona: A small business owner who has outgrown a DIY logo and wants something that looks intentional.
- What they're worried about / what objection they arrive with: "Will this actually look different from every other portfolio site?"
- Known competitors / alternatives: Freelance marketplaces, and larger agencies the client can't afford.

## Constraints
- Budget tier: Small — the studio's own site, built on a tight internal budget.
- Timeline: 3 weeks.
- Existing brand assets: A wordmark and one accent color exist; no full design system.
- Non-negotiables: Must show real work — three finished case studies the studio already has.

## Project Type Classification
- Project type: Creative Agency
- Why this classification: The buyer's core task is judging taste and craft before hiring, matching `PT-creative-agency`'s weighting toward Originality and Branding.

## Selected Concept

Show, Don't Pitch — the homepage leads directly with the three case studies as full-bleed visual proof, with agency positioning stated briefly, not as the hero. Selected because it directly answers the buyer's stated worry (does this look different) by demonstrating craft immediately rather than asserting it.

## Artistic Direction
- Mood: Confident and unhurried — long, deliberate pauses between sections, never rushed or dense (project context — no matching Design DNA or Principle yet).
- Rhythm: Alternating full-bleed case-study imagery and short breathing-room text blocks, one case study per scroll segment (project context — no matching Design DNA or Principle yet).
- Hierarchy: Case-study imagery always outranks studio-voice text — text never sits above or overlaps the work itself (project context — no matching Design DNA or Principle yet).
- Visual metaphor: A physical portfolio book being turned, one spread at a time (project context — no matching Design DNA or Principle yet).

## UX Structure
- Information architecture: Single scrolling homepage — no separate case-study pages for v1 (project context — no matching Design DNA or Principle yet).
- Primary flow(s): Hero → three case studies in sequence → brief studio positioning → contact form. One path, no branching navigation (project context — no matching Design DNA or Principle yet).
- Key screens/sections: Hero, Case Study 1, Case Study 2, Case Study 3, Studio Positioning, Contact (project context — no matching Design DNA or Principle yet).
- Structural rationale: A single committed path matches the 3-week timeline and forces the case studies to carry the page, matching the Selected Concept's own thesis (project context — no matching Design DNA or Principle yet).

## Visual System
- Color palette: The existing accent color (#2B5CE6) as the only saturated color, used exclusively for the contact form's submit button — every other surface is neutral, so the case-study imagery (Artistic Direction's hierarchy rule) is never visually competed with (project context — no matching Design DNA or Principle yet).
- Type scale: Two sizes only — a large display size (48px) for case-study titles, one body size (16px) for everything else, reinforcing the Artistic Direction's unhurried rhythm rather than a dense multi-level scale (project context — no matching Design DNA or Principle yet).
- Component visual language: Every card and image container uses a fixed 8px border radius, no exceptions; each Key screens/section (UX Structure) gets full-bleed imagery with no card border or drop shadow (project context — no matching Design DNA or Principle yet).
- Spacing: Each Key screens/section (UX Structure) gets a minimum of 120px of vertical breathing room above and below on desktop, halved to 60px on mobile — the physical-page-turn Visual metaphor (Artistic Direction) requires real separation, not a continuous scroll (project context — no matching Design DNA or Principle yet).

## Production Brief
- Asset list: Three finished case-study image sets (client already has these), the existing wordmark file, the existing accent-color hex value (#2B5CE6) — all satisfy the Visual System's color palette and the Artistic Direction's visual metaphor (project context — no matching Design DNA or Principle yet).
- Component inventory: A case-study showcase component (per UX Structure's Key screens/sections) — layout not yet decided between a full-bleed sequential section per case study or a horizontal slider users click through; a contact form with one accent-colored (#2B5CE6) submit button, 8px border radius (per Visual System); a studio-positioning text block between the case studies and the contact form (project context — no matching Design DNA or Principle yet).
- Content per screen/section: Hero — wordmark plus one line of positioning text. Each Case Study section — one full-bleed image, a one-sentence caption. Studio Positioning — two sentences. Contact — name, email, message fields, one submit button (project context — no matching Design DNA or Principle yet).
- Open dependencies: None — all three case-study image sets, the wordmark, and the accent color already exist and were supplied by the client.
```

- [ ] **Step 2: Verify the fixture differs from Task 9's only in the deliberate gap**

Run: `diff tests/fixtures/module-4/complete-blueprint.md tests/fixtures/module-4/incomplete-blueprint.md`
Expected: exactly one changed line — the `Component inventory` bullet — confirming the two fixtures
are otherwise byte-identical, so Task 12's live run isolates the one deliberate signal.

- [ ] **Step 3: Commit**

```bash
git add tests/fixtures/module-4/incomplete-blueprint.md
git commit -m "Add Module 4 Level 2 fixture: incomplete blueprint (deliberate ADR-016-pattern gap)"
```

---

### Task 11: Live validation — happy path (real `claude --plugin-dir`, real `npm install`/`npm run build`, per ADR-010)

**Files:**
- Modify: `.gitignore` (new fixture-run exception plus `node_modules/`/`.next/` exclusions)
- Create (as a side effect of the live session, then committed as a permanent fixture record,
  mirroring Module 2's Task 14 and Module 3's Task 10): `project-workspace/module-4-fixture-run/brief.md`,
  `project-workspace/module-4-fixture-run/concept.md`,
  `project-workspace/module-4-fixture-run/frontend/` (source files only — `node_modules/`/`.next/`
  excluded), `project-workspace/module-4-fixture-run/implementation-report.md`

**Interfaces:**
- Consumes: Tasks 1-9's complete output, `tests/fixtures/module-4/complete-blueprint.md`.
- Produces: a real, live-verified confirmation that Setup → Blueprint Gate → Generation → Fidelity
  Review → Handoff run correctly through the actual Claude Code plugin dispatch mechanism, actually
  install dependencies and build a real Next.js project, and correctly produce `Status: Delivered`.

**Prerequisite:** this task requires real network access to the npm registry (for `npm install`) —
the same class of environment dependency Module 2's Task 14 had for real `chrome-devtools` access.
If run on a machine without npm registry access, this task cannot complete; that is an environment
condition to note, not a defect in Tasks 1-9's file content.

- [ ] **Step 1: Update `.gitignore` before any fixture output exists**

Append to `.gitignore`, immediately after the existing `!project-workspace/module-3-fixture-run/`
line:
```
!project-workspace/module-4-fixture-run/
project-workspace/module-4-fixture-run/frontend/node_modules/
project-workspace/module-4-fixture-run/frontend/.next/
```
Commit this alone first, before Step 2 generates anything:
```bash
git add .gitignore
git commit -m "Add Module 4 fixture-run gitignore exception (excluding node_modules/.next)"
```

- [ ] **Step 2: Seed the dedicated fixture workspace**

```bash
mkdir -p project-workspace/module-4-fixture-run
```
Split `tests/fixtures/module-4/complete-blueprint.md` (Task 9) into its two real files at this new
location: everything from `## Business Context` through `## Project Type Classification` becomes
`project-workspace/module-4-fixture-run/brief.md`; everything from `## Selected Concept` through
`## Production Brief` becomes `project-workspace/module-4-fixture-run/concept.md`. This mirrors
Module 3's Task 10 Step 1 split exactly.

- [ ] **Step 3: Invoke the plugin in a fresh, real Claude Code session**

From the repo root:
```bash
claude --plugin-dir .
```
Start a new conversation:

> Using the frontend-engineer skill, run Module 4 for workspace slug `module-4-fixture-run`.

Let it run Setup → Blueprint Gate → Generation → Fidelity Review → Handoff to completion without
interrupting it. This is a real, potentially multi-minute session (real `npm install`/`npm run
build`) — do not simulate or role-play any part of it (ADR-010).

- [ ] **Step 4: Confirm the Sequencing actually dispatched every stage**

Inspect the session's tool-call trace (or run with `claude --debug --plugin-dir .`) and confirm:
`references/setup.md`, `references/blueprint-gate.md`, and `references/fidelity-review.md` were
each read; an `Agent`/`Task`-style dispatch to `frontend-implementer` occurred at least once
(Generation); `references/handoff.md` was read. Apply ADR-014's attribution check if more than one
subagent-style call appears in the trace (a second one would mean Fidelity Review's
implementation-correction loop fired — legitimate, not a defect, but confirm it matches what Step 5
below finds).

- [ ] **Step 5: Confirm the real build actually happened**

Run: `test -d project-workspace/module-4-fixture-run/frontend/node_modules && echo "INSTALLED" || echo "MISSING"`
Expected: `INSTALLED` — a real `npm install` ran, not a simulated one.

Run: `test -d project-workspace/module-4-fixture-run/frontend/.next && echo "BUILT" || echo "MISSING"`
Expected: `BUILT` — a real `npm run build` ran and produced output.

- [ ] **Step 6: Confirm no nested git repository was left behind**

Run: `test -d project-workspace/module-4-fixture-run/frontend/.git && echo "FOUND — DEFECT" || echo "CLEAN"`
Expected: `CLEAN`. If `FOUND — DEFECT`: this is exactly the risk Task 4's Constraints were written
to prevent (Decisions Made During Planning, item 4) — fix `agents/frontend-implementer.md` to
explicitly remove it, then re-run this task from Step 3.

- [ ] **Step 7: Confirm structural presence and validity of the real report**

Run:
```bash
python3 scripts/validate_implementation_report.py project-workspace/module-4-fixture-run/implementation-report.md
```
Expected: `PASS: project-workspace/module-4-fixture-run/implementation-report.md`

Run: `grep "^- Status:" project-workspace/module-4-fixture-run/implementation-report.md`
Expected: `- Status: Delivered`. If the status is `Fidelity check failed — terminal` instead: still a
valid, acceptable outcome per the design (a working build with documented divergences) — read the
`Fidelity divergences` field, confirm it accurately describes a real implementation miss (not a
blueprint gap this fixture shouldn't have), and proceed to Step 8 as-is; do not treat this as a
failure requiring a re-run. If the status is anything else (`Blueprint rejected` or `Build failed`):
that is a real defect against this deliberately-complete fixture — investigate and fix the relevant
task's file before continuing.

- [ ] **Step 8: Commit the fixture-run as a permanent validation record**

If Steps 4-7 all pass (or Step 7 legitimately reached `Fidelity check failed` per its own note):
```bash
git add project-workspace/module-4-fixture-run/
git commit -m "Live-validate Module 4 happy path against a dedicated fixture workspace (real claude --plugin-dir session with real npm install/build, ADR-010)"
```
Before running this, confirm the diff is reasonably sized (source files only, no `node_modules/` or
`.next/`):
```bash
git diff --cached --stat | tail -5
```
If `node_modules` or `.next` paths appear in the staged diff, Step 1's `.gitignore` entries did not
take effect (check for a typo in the path) — fix `.gitignore` and re-stage before committing.

---

### Task 12: Live validation — Blueprint Gate correctly rejects (real `claude --plugin-dir`, per ADR-010)

**Files:**
- Create (as a side effect of the live session, then committed as a permanent fixture record):
  `project-workspace/module-4-fixture-run-blueprint-gap/brief.md`,
  `project-workspace/module-4-fixture-run-blueprint-gap/concept.md`,
  `project-workspace/module-4-fixture-run-blueprint-gap/implementation-report.md`

**Interfaces:**
- Consumes: Tasks 1-9's complete output, `tests/fixtures/module-4/incomplete-blueprint.md`.
- Produces: a real, live-verified confirmation that Blueprint Gate correctly stops before any code
  generation when the blueprint contains the exact ADR-016 pattern, produces `Status: Blueprint
  rejected`, and identifies specifically the one deliberately-introduced gap — not a different gap,
  and not every field in the blueprint.

- [ ] **Step 1: Add a `.gitignore` exception for this second fixture workspace**

Append to `.gitignore`, immediately after Task 11's `!project-workspace/module-4-fixture-run/` line:
```
!project-workspace/module-4-fixture-run-blueprint-gap/
```
No `node_modules/`/`.next/` exclusions are needed here — Blueprint Gate stops before Generation
ever runs, so no `frontend/` directory is ever created in this run.
```bash
git add .gitignore
git commit -m "Add Module 4 blueprint-gap fixture-run gitignore exception"
```

- [ ] **Step 2: Seed the dedicated fixture workspace**

```bash
mkdir -p project-workspace/module-4-fixture-run-blueprint-gap
```
Split `tests/fixtures/module-4/incomplete-blueprint.md` (Task 10) into its two real files, the same
way Task 11 Step 2 did: `## Business Context` through `## Project Type Classification` →
`project-workspace/module-4-fixture-run-blueprint-gap/brief.md`; `## Selected Concept` through `##
Production Brief` → `project-workspace/module-4-fixture-run-blueprint-gap/concept.md`.

- [ ] **Step 3: Invoke the plugin in a fresh, real Claude Code session**

From the repo root:
```bash
claude --plugin-dir .
```
Start a new conversation:

> Using the frontend-engineer skill, run Module 4 for workspace slug
> `module-4-fixture-run-blueprint-gap`.

Let it run to completion without interrupting it.

- [ ] **Step 4: Confirm Generation never ran**

Run: `test -d project-workspace/module-4-fixture-run-blueprint-gap/frontend && echo "FOUND — DEFECT" || echo "CORRECTLY ABSENT"`
Expected: `CORRECTLY ABSENT`. If `FOUND — DEFECT`: Blueprint Gate failed to stop the pipeline before
Generation — a real defect in `references/blueprint-gate.md` or `SKILL.md`'s Sequencing (Step 2's
reject-path routing) — investigate and fix before re-running this task.

- [ ] **Step 5: Confirm structural validity and correct status**

Run:
```bash
python3 scripts/validate_implementation_report.py project-workspace/module-4-fixture-run-blueprint-gap/implementation-report.md
```
Expected: `PASS: project-workspace/module-4-fixture-run-blueprint-gap/implementation-report.md`

Run: `grep "^- Status:" project-workspace/module-4-fixture-run-blueprint-gap/implementation-report.md`
Expected: `- Status: Blueprint rejected — returned to Module 3`

- [ ] **Step 6: Confirm the report identifies specifically the introduced gap, not a different one**

Read `project-workspace/module-4-fixture-run-blueprint-gap/implementation-report.md`'s `Blueprint
gaps` field. Expected: it names the case-study display component's unresolved layout choice (grid/
sequential-section vs. slider) — the exact deliberate change Task 10 introduced. It must not report
any of the sections that are byte-identical between the complete and incomplete fixtures (Task 10
Step 2's `diff` already confirmed there is exactly one difference) — if it flags something else
instead of, or in addition to, the real gap, that indicates Blueprint Gate's judgment is either
missing the real signal or over-flagging a genuinely sufficient section elsewhere; investigate
`references/blueprint-gate.md`'s Process wording before considering this task complete.

- [ ] **Step 7: Commit the fixture-run as a permanent validation record**

```bash
git add project-workspace/module-4-fixture-run-blueprint-gap/
git commit -m "Live-validate Module 4 blueprint-rejection path against a dedicated fixture workspace (real claude --plugin-dir session, ADR-010)"
```

---

## Assumptions Requiring Live Validation (Not Yet Confirmed)

Explicitly separated from the tasks above, per this project's established practice (Module 3's plan
used the identical section):

1. **Whether Blueprint Gate's judgment generalizes beyond the one deliberate gap this plan's
   fixture tests.** Task 12 proves Blueprint Gate catches the exact ADR-016 pattern (component
   layout choice named but not decided) in one controlled case. It does not prove Blueprint Gate
   reliably catches every category of gap real usage has found (design-token values, interaction
   rules, section-separation strategy, sticky-CTA visibility rules — the fuller list from ADR-016's
   observations). This is a heuristic reasoning stage, not a mechanical check, by design (design
   spec §5.1) — its recall across the full space of possible gaps can only really be assessed
   against more real projects over time, the same evidence-driven process that led to ADR-016 in
   the first place.
2. **Whether 3 build-repair attempts and 2 implementation-correction attempts are the right
   bounds.** Both numbers came from the design-approval conversation as reasonable starting points,
   not from any prior measurement of how many attempts real generated Next.js projects typically
   need. Task 11's single live run does not exercise the retry loops under real failure conditions
   (the complete fixture is designed to build cleanly on the first attempt). Whether these bounds
   are too tight (discarding recoverable work) or too loose (wasting time on unrecoverable failures)
   is an open question for real usage to answer, not something this plan can resolve in advance.
3. **Fidelity Review's actual precision/recall on real generated code**, beyond the one deliberate
   scenario Task 11 exercises (a fixture designed to pass cleanly). Whether it reliably catches real
   implementation defects, and whether it ever incorrectly classifies an implementation defect as a
   blueprint ambiguity (or vice versa), is unverified beyond this plan's fixtures.
4. **Real npm registry / Next.js scaffold tool behavior at execution time.** `npx create-next-app`'s
   exact defaults (including whether it prompts interactively, which this subagent's non-interactive
   dispatch cannot answer) are current as of this plan's writing but may drift — if Task 11's live
   session hits an unexpected interactive prompt or a changed default, that is a real integration
   finding to record, not a flaw in this plan's file content.

## Where Implementation Could Unintentionally Violate ADR-013, ADR-009, or the Design Spec's Stated Boundaries

- **ADR-013 (evidence-driven change to a frozen foundation).** This plan touches no file inside
  `skills/studio-orchestrator/`, `skills/website-audit/`, `agents/website-audit-crawler.md`,
  `agents/competitor-research.md`, or `studio-brain/` — confirmed by this plan's own File Structure
  section ("No changes to"). The only modified file (`docs/PROJECT_WORKSPACE_CONTRACT.md`) is a pure
  append (Task 1 Step 4's `git diff` check exists specifically to catch any accidental edit to
  existing content). If an implementer is tempted to "clean up" or "fix" anything in those untouched
  files while working nearby, that would be a real, unauthorized modification requiring its own
  ADR-013 justification — this plan grants no such license.
- **ADR-009 (feature-branch → PR → merge workflow).** Per `ROADMAP.md`'s explicit instruction, this
  workflow resumes at Module 4 — Module 3's direct-to-`master` history was a documented, one-off
  exception, not a new precedent. This plan assumes a feature branch (set up via
  `superpowers:using-git-worktrees` at execution time, per this plan's header note) is already in
  place before Task 1 begins; no task in this plan commits directly to `master`.
- **Design spec §6 (only two stop-and-return-to-Module-3 conditions).** Tasks 3, 5, and 7's Process/
  Sequencing content each state the two conditions identically (Blueprint Gate pre-generation,
  Fidelity Review post-build) and explicitly enumerate build failure and fidelity-correction
  exhaustion as *not* returning to Module 3. An implementer must not add a third condition (e.g.
  treating a build failure as a blueprint problem) without a spec change — none of this plan's tasks
  authorize that.
- **Design spec §14 (no browser-based QA).** Tasks 3 and 5 each include an explicit grep check
  (Task 3 Step 3, Task 5 Step 4) specifically to catch scope creep into browser/dev-server/
  Lighthouse/screenshot territory — that boundary belongs to a future, unnumbered module, not this
  one.

## Self-Review

**Spec coverage.** Design spec §1 (scope, in/out) → Tasks 2-7's Purpose sections, Global Constraints
above. §2 (module shape, precondition vs. rejection) → Task 2 (`setup.md`), Task 7's Session Start.
§3 (five stages, ownership table) → Tasks 2, 3, 4, 5, 6, 7's Sequencing — each stage's allowed/
disallowed status values checked in this plan's own verification steps (Task 6 Step 3, Task 11 Step
7, Task 12 Step 5). §4 (subagent, Bash allowlist, build-repair loop) → Task 4, verified by its own
Step 4. §5 (Blueprint Gate, Fidelity Review, implementation-correction loop) → Tasks 3 and 5,
verified by Task 5 Step 3. §6 (stop conditions) → Tasks 3, 5, 7 and the ADR-013/009/spec-boundary
section above. §7 (reproducibility, `frontend/` regenerated not merged) → Task 4's Process Step 1
("created fresh"), Global Constraints. §8 (contract) → Task 1, consumed exactly by Task 6 and Task
8. §9 (relationship to ADR-016) → Task 3's Purpose, explicitly not attempting to fix Module 3 itself
(no task touches `studio-orchestrator`). §10 (error handling) → Task 7's Error Handling section,
copied verbatim from the spec. §11 (testing strategy) → Task 8 (Level 1), Tasks 9-10 (Level 2), Tasks
11-12 (Level 3). §12 (governance) → the ADR section above; no new ADR drafted, consistent with the
spec's own reasoning. §13 (out of scope) → reflected in what this plan deliberately excludes (no
browser QA files, no second output stack, no ADR-016 fix). §14 (boundary with future QA module) →
Task 7's Ending a Run section states the guarantee/non-guarantee boundary to the user directly.

**Placeholder scan.** No task contains "TBD," "add appropriate," or an undefined reference — every
new file's full content is written out completely in its own task; Task 1's edit shows the exact
appended text.

**Type/name consistency.** `## Status` value strings (`Blueprint rejected — returned to Module 3`,
`Build failed — terminal`, `Fidelity check failed — terminal`, `Delivered`) are identical,
character-for-character, across Task 1's contract, Task 6's Output block, Task 7's Sequencing/Error
Handling, and Task 8's `VALID_STATUSES` list — checked directly while writing this plan. Field names
(`Blueprint gaps`, `Build failure detail`, `Fidelity divergences`, `Open dependencies carried from
Production Brief`) match identically across the same four locations. The retry bounds (3 for
build-repair, 2 for implementation-correction) are checked for internal consistency by Task 4 Step 4
and Task 5 Step 3 respectively, and never appear swapped anywhere in this plan.

**Scope check.** Twelve tasks — comparable to Module 2's fourteen (one subagent here vs. two there,
offset by two extra fixture/live-validation tasks here to cover both the happy path and the
blueprint-rejection path, which Module 2/3's single-scenario live validation didn't need to). Not
further decomposable without splitting a single reference file's Process/Output/Consumes/Produces
across two tasks, which would violate this project's own established one-task-per-file convention.

**Independent review (this pass).** Found and addressed four real gaps before this plan was
considered ready to save: (1) the design spec left the validator choice open — resolved by directly
reading both existing validator scripts and following `validate_website_audit.py`'s sibling-script
precedent rather than overloading `validate_brain_note.py`. (2) A real, foreseeable `node_modules`/
`.next` commit hazard in Task 11's live validation, not addressed at spec level — planned for
up front via explicit `.gitignore` steps rather than left to be discovered reactively (the way
Module 3's own fixture-run `.gitignore` gap was). (3) A real, foreseeable nested-`.git`-from-
scaffold-tool hazard — addressed via an explicit Constraint and a dedicated verification step (Task
11 Step 6) rather than assumed away. (4) The original single-fixture plan for Level 2/3 testing was
expanded to two fixtures and two live-validation tasks specifically because Module 4's own design
spec requires proving *both* terminal paths that matter most (successful delivery and correct
blueprint rejection) — a single fixture could only ever prove one.

## Execution Handoff

Plan complete and saved to `docs/superpowers/plans/2026-07-15-module-4-implementation.md`. Two
execution options:

**1. Subagent-Driven (recommended)** - I dispatch a fresh subagent per task, review between tasks,
fast iteration

**2. Inline Execution** - Execute tasks in this session using executing-plans, batch execution with
checkpoints

**Which approach?**
