# Module 4 — Frontend Engineer: Design Spec

Status: draft, pending user review
Date: 2026-07-15
Scope: full design for Module 4 (architecture spec §13 scoped it only at a high level as "Frontend
Engineer + QA subagents, gated by Design Critique / Accessibility Review / Performance Review
subagents before delivery" — this document is its own spec → plan → implementation cycle, per that
section's own note, and corrects that original sketch's scope explicitly — see §1 and §13).
Depends on: Module 3, frozen at `v0.3.0`. Reads Module 3's output; does not modify it.
Companions:
[2026-07-09-ai-design-studio-architecture-design.md](./2026-07-09-ai-design-studio-architecture-design.md)
§3, §13, §14;
[2026-07-10-module-2-website-audit-design.md](./2026-07-10-module-2-website-audit-design.md) —
closest structural precedent (separate skill, subagent + Orchestrator reasoning-stage split), reused
throughout rather than re-derived;
[PROJECT_WORKSPACE_CONTRACT.md](../../PROJECT_WORKSPACE_CONTRACT.md);
[DECISIONS.md](../../DECISIONS.md) ADR-013, ADR-014, ADR-016.

## 1. Purpose & Scope

Turn an approved Module 3 blueprint (`concept.md`'s `## Production Brief`, `## Visual System`,
`## UX Structure`, `## Artistic Direction`, with `brief.md` as business/voice context) into a
working, build-verified codebase — **without making UX, visual, or product decisions of its own.**
Every implementation-critical decision must already exist in the blueprint; Module 4's job is
faithful, verified translation, not design.

**Scope correction relative to the original architecture-spec sketch (§13):** the original roadmap
text described Module 4 as "Frontend Engineer + QA subagents, gated by Design Critique /
Accessibility Review / Performance Review before delivery." Real-usage evidence gathered before
this spec was written (`PROJECT_STATUS.md`, Module 3 § Real-Usage Feedback; formalized in ADR-016)
showed that the more urgent, better-understood problem is verifying the blueprint is actually
implementable at all — browser-based QA (visual, accessibility, performance, interaction) is a
separate, later concern with its own tooling requirements. This spec narrows Module 4 to
**generation, build verification, and code-level fidelity review**; browser-based QA is deferred to
a future module (§13), the same way Module 3's own design spec corrected its stated Design DNA
dependency after real evidence.

**In scope for v1:**
- Generating a complete frontend project from the blueprint.
- Verifying the project actually builds (dependency install + build, not just syntactically
  plausible code).
- A code-level review that the build matches the blueprint (components present, structure order,
  design tokens, required interactions) — reading files, not a browser.
- Detecting, before any code is generated, blueprint ambiguities the module cannot implement
  without inventing a decision — and refusing to proceed, handing the project back to Module 3.

**Out of scope for v1** (§13 has the full list with reasoning):
- Browser-based QA of any kind (visual regression, responsiveness, accessibility audits,
  Lighthouse, interaction testing).
- Deployment or hosting.
- Any output stack other than Next.js + Tailwind + shadcn/ui + Framer Motion.
- Fixing Module 3's own completion-criteria gap (ADR-016) — that fix, if and when designed, lives
  inside Module 3. See §9.

## 2. Module Shape & Entry Point

Unlike Module 1 and Module 3 (thinking modes inside `studio-orchestrator`'s one continuous
conversation), Module 4 is **a new, standalone skill**, `frontend-engineer` — the same relationship
Module 2's `website-audit` has to Module 1: it reuses the reasoning voice and Studio Brain access
Module 1 established, but does not require the originating Orchestrator conversation to still be
open. This matches real agency workflow directly: there is normally a real gap between a client
approving a blueprint and implementation starting (client sign-off, scheduling), often a new
session entirely. Module 4 is invoked from the project's files on disk, not from conversation
memory — fully reproducible regardless of when it runs (§7).

**Entry point:** the user provides (or the skill resolves) a `client-slug` under
`project-workspace/`. The skill requires `concept.md` to already contain a completed
`## Production Brief` section.

**Precondition failure vs. blueprint rejection — an explicit distinction, not two names for the
same thing:**
- **Precondition failure** — Module 3 has not been completed (`## Production Brief` missing, or
  `concept.md`/`brief.md` absent entirely). Module 4 stops immediately, writes zero files, and
  tells the user to complete Module 3 first. This is an unmet precondition, the same class as
  Module 2 requiring a URL before Stage 1 can run — nothing is wrong with an existing blueprint,
  because there isn't one to evaluate yet.
- **Blueprint rejection** — Module 4 starts successfully, reads a complete-looking blueprint, but
  Blueprint Gate (§5) or, more rarely, Fidelity Review (§5) determines it contains unresolved
  implementation-critical decisions. Module 4 stops **before or after generation** (never mid-way)
  and returns the project to Module 3 with a structured report (§6, §8). This is a real, evaluated
  finding about an existing blueprint, not a missing-input error.

## 3. Pipeline — Five Stages

Five stages, run in strict order, split by *reasoning responsibility* the same way Module 2's four
stages are (design spec §4) — mechanical dispatch kept separate from judgment:

```
Setup → Blueprint Gate → Generation → Fidelity Review → Handoff
```

1. **Setup** (mechanical, owned directly by the skill, no reference-file reasoning) — resolves
   `client-slug`, checks the precondition (§2), reads `brief.md` and all of `concept.md`'s Module 3
   sections into context.
2. **Blueprint Gate** (reasoning stage) — judges whether the blueprint is complete enough to
   implement without inventing decisions. Full detail in §5.
3. **Generation** (mechanical dispatch, not a reasoning stage — same relationship Module 2's
   Acquisition step has to Stage 1/2) — dispatches the `frontend-implementer` subagent with the
   full blueprint and the output path. Full detail in §4.
4. **Fidelity Review** (reasoning stage) — after a successful build, checks the generated code
   against the blueprint. Full detail in §5.
5. **Handoff** — the only stage that writes `implementation-report.md` (§7, §8), regardless of
   which earlier stage decided the terminal outcome. Presents a summary to the user.

### Terminal-status ownership

Four possible values for `implementation-report.md`'s `## Status` field (§8), each producible by
exactly one stage — this is a closed state machine, not an open set additional stages may extend
later without a spec change:

| Stage | May decide | May NOT decide |
|---|---|---|
| Setup | precondition failure (no report file — outside this enum entirely) → stop, or pass to Blueprint Gate | none of the 4 `## Status` values |
| Blueprint Gate | `Blueprint rejected — returned to Module 3`, or pass to Generation | `Build failed`, `Fidelity check failed`, `Delivered` |
| Generation | `Build failed — terminal`, or pass to Fidelity Review | `Blueprint rejected`, `Fidelity check failed`, `Delivered` |
| Fidelity Review | `Blueprint rejected — returned to Module 3` (rare miss by Blueprint Gate), `Fidelity check failed — terminal` (implementation-correction loop exhausted, §5), or pass to Handoff | `Build failed`, `Delivered` |
| Handoff | `Delivered` — the only stage that may produce this value | — terminal by definition |

Handoff is the sole writer of `implementation-report.md` in every case (even `Blueprint rejected`
or `Build failed`) — mirrors `report.md` being written entirely by Module 2's Stage 4 in one pass,
never incrementally by earlier stages (`PROJECT_WORKSPACE_CONTRACT.md`'s
`## File-Level Rules — report.md`).

## 4. Frontend Implementer Subagent

`agents/frontend-implementer.md` — the module's only subagent, dispatched once per run by the
Generation stage.

**Tools:** `Write`, `Read`, `Bash`. Unlike Module 2's acquisition subagents (which are denied `Bash`
entirely, by design, per ADR-014's two real self-substitution incidents), this subagent genuinely
needs to run install/build commands. Claude Code's `tools:` frontmatter cannot scope `Bash` to
specific commands the way it can scope an MCP tool to a name prefix — so the narrowness the user
required is enforced by **written constraint, not by a technical grant boundary**:

- **Allowed:** package-manager install/build/scaffold commands only (`npm install`, `npm run
  build`, `npx create-next-app` or equivalent scaffold invocation, `npx shadcn add ...`), and only
  inside `project-workspace/<slug>/frontend/`.
- **Forbidden, explicitly:** `rm -rf`, any `git` operation, network access beyond the declared
  package registry, `sudo`, `curl`/`wget`, and any read or write outside the assigned `frontend/`
  directory.

This inherits, and does not resolve, the already-flagged Architectural Risk
(`PROJECT_STATUS.md`): *"Subagent tool-restriction enforcement is allowlist-only, not
runtime-verified."* Module 4 operates inside that known limitation rather than solving it —
documented here so a future reader does not mistake the written allowlist for a technical
guarantee.

**Build-repair loop (internal, bounded independently of §5's loop):** install → build; on failure,
read the error, attempt a fix, rebuild. Bounded at **3 attempts**. Exhausting the bound returns a
single final answer to the Orchestrator: either build success, or terminal build failure with the
last error captured. The subagent never reports intermediate attempts as if they were the final
answer — same "one final answer per dispatch" discipline Module 2's subagents already follow.

**Immutable input:** the subagent receives the blueprint as read-only context; it never edits
`brief.md` or `concept.md`. Only `project-workspace/<slug>/frontend/` is writable.

## 5. Orchestrator Reasoning Stages

Both of these run in the Orchestrator's own context, reading files rather than delegating
judgment to an isolated subagent — the same reintegration pattern Module 2 already proved works
for acquired evidence (Stage 2/3 reading `acquisition/`), now applied to a code-writing subagent's
output for the first time. This is the direct answer to the previously-flagged Architectural Risk:
*"Module 4's subagent-Orchestrator reintegration is undesigned."*

### 5.1 Blueprint Gate (before any code generation)

**Input:** the full blueprint — `## Artistic Direction`, `## UX Structure`, `## Visual System`,
`## Production Brief`.

**Task:** distinguish two categories that can look similar on the page but require opposite
handling:
- **A true external client dependency** (photos, copy, logo assets, testimonials — already
  legitimately flagged via `## Production Brief`'s `Open dependencies` field). Does not block —
  generation proceeds with an explicit placeholder (§6).
- **An unresolved implementation-critical design decision** (component choice — e.g. grid vs.
  slider, a specific design-token value, an interaction rule) that the blueprint never actually
  made — the exact pattern ADR-016 documents from three independent real projects. Blocks —
  Blueprint Gate stops the pipeline before writing any code.

**This is a judgment call, not a script.** `PROJECT_WORKSPACE_CONTRACT.md`'s validation rules for
the four Module 3 sections check only citation-presence and cross-reference-by-name (ADR-016,
confirmed observation 4) — completeness is not mechanically checkable today, which is precisely why
Blueprint Gate has to be a reasoning stage. It is a heuristic, not a guarantee: it can miss a real
gap (handled by §5.2's fallback) and, in principle, could over-flag a genuinely sufficient
blueprint. Both failure directions are acknowledged here rather than assumed away.

**On finding a blocking gap:** stop immediately, before Generation ever runs. No code is written.
Produces `Blueprint rejected — returned to Module 3` (§3 ownership table), with the structured
report content defined in §6.

### 5.2 Fidelity Review (after a successful build)

**Input:** the generated code in `frontend/`, plus the same blueprint sections.

**Task:** verify the *implementation* matches what the blueprint actually specified — every
component in `## Production Brief`'s component inventory exists, section order matches
`## UX Structure`, design tokens match `## Visual System`, required interactions are implemented.
Code-level only: reading files and structure, never a browser, never a dev server (§1).

**Two different findings lead to two different paths — this is the load-bearing distinction the
user asked to make explicit:**

- **Implementation defect** (the blueprint was clear; the generated code just doesn't match it
  yet — a normal generation miss, not a design-decision gap). Returns to the Frontend Implementer
  subagent with the specific findings for correction, via the **implementation-correction loop**:
  bounded at **2 attempts**, tracked completely independently of §4's build-repair loop (a
  correction round only asks for targeted edits plus a rebuild, not a fresh install/scaffold).
  Exhausting 2 attempts without a full match does not discard the work — it produces
  `Fidelity check failed — terminal`: a working, buildable result is still handed to the user, with
  the report stating exactly what still diverges from the blueprint.
- **Blueprint ambiguity** (Fidelity Review discovers the real cause is that Blueprint Gate missed a
  genuine unresolved decision — a rare miss, acknowledged as possible in §5.1). Stops **immediately**
  — `Blueprint rejected — returned to Module 3`, with **no** implementation-correction attempt. Per
  the user's explicit instruction, a blueprint problem is never treated as something the Frontend
  Implementer should try to patch around.

## 6. Stop Conditions — Full List

Only two conditions return the project to Module 3. Every other terminal outcome is Module
4's own, reported to the user, but not routed back to Module 3, because the cause is not a missing
design decision:

- **Blueprint Gate** finds an implementation-critical ambiguity before generation begins.
- **Fidelity Review** finds a blueprint ambiguity Blueprint Gate missed.

Not stop conditions:
- **Build failure** (§4) — a Module 4 implementation problem, not a blueprint problem.
  `Build failed — terminal`.
- **Fidelity check exhaustion** (§5.2) — likewise Module 4's own limitation; a usable result is
  still delivered. `Fidelity check failed — terminal`.
- **True client dependencies** (`Open dependencies` in `## Production Brief`) — expected and
  already legitimate. Generation proceeds with an explicitly marked placeholder (a clearly labeled
  TODO/placeholder asset in the code, plus a line item under `implementation-report.md`'s "Open
  dependencies carried from Production Brief," §8) — never a silent gap, never a pipeline stop.

## 7. Output Structure & Reproducibility

`project-workspace/<slug>/frontend/` is the generated codebase. Unlike Module 2's `audits/
<audit-id>/` (a new, versioned folder per run, because each audit is a point-in-time snapshot of an
external site worth comparing over time), `frontend/` is **the single canonical implementation of
the project**, not a version history.

**Reproducibility rule:** `frontend/` is treated as a disposable, deterministic build artifact
derived from `brief.md` and `concept.md` — never incremental state.
- Every successful run must be able to recreate the implementation entirely from the current
  blueprint, without relying on any previously generated code.
- Re-running Module 4 (for example, after a `Blueprint rejected` round-trip through Module 3)
  **regenerates `frontend/` from scratch** rather than attempting to preserve, diff, or merge the
  previous output.
- The blueprint (`brief.md` + `concept.md`) is the single source of truth; `frontend/` is its
  reproducible projection, not a second source of truth that could drift from it.
- Versioning the generated code itself (e.g. its own git history) is out of scope for this spec —
  a concern for `frontend/`'s own tooling or a future ADR-015 migration, not for
  `project-workspace/`.

`implementation-report.md` is written once per run, in full, only by Handoff (§3) — same
non-incremental, single-pass discipline `report.md` already follows
(`PROJECT_WORKSPACE_CONTRACT.md`'s `## File-Level Rules — report.md`).

## 8. `implementation-report.md` Contract Addition

New `## File-Level Rules — implementation-report.md` entry for
`docs/PROJECT_WORKSPACE_CONTRACT.md`, alongside the existing `report.md` rules:

- **Owner:** Handoff stage of the `frontend-engineer` skill.
- **Path:** `project-workspace/<slug>/implementation-report.md` — sibling to `brief.md`/
  `concept.md`, not nested under a run-id folder (§7).
- **Consumers:** the user (final artifact); a future QA module would consume `frontend/` itself,
  not this report.
- **Required:** yes, exactly one report per run, regardless of outcome.
- **Expected format:**
  ```
  ## Implementation Report
  - Status: <Blueprint rejected — returned to Module 3 | Build failed — terminal | Fidelity check failed — terminal | Delivered>
  - Blueprint gaps: <required when Status is "Blueprint rejected — returned to Module 3" — each gap: what is unresolved, which blueprint section should have resolved it, and which of UX Architect / Visual Director / Production Planner most likely owns it (per the responsibility split recorded in PROJECT_STATUS.md), offered as a pointer, not a decision made on Module 3's behalf>
  - Build failure detail: <required when Status is "Build failed — terminal">
  - Fidelity divergences: <required when Status is "Fidelity check failed — terminal"; optional notes when "Delivered">
  - Open dependencies carried from Production Brief: <list, if any>
  ```
- **Validation rule:** `Status` must be exactly one of the four defined values — a closed enum,
  checked structurally. This is deliberately the one field in the whole contract validated for more
  than citation-presence: ADR-016 exists because "implementation-ready" was an unchecked claim
  elsewhere in the system; Module 4's own completion claim about itself should not repeat that.

## 9. Relationship to ADR-016

Module 4 is **not** ADR-016's fix. That fix, if and when designed, lives inside Module 3 (UX
Architect, Visual Director, Production Planner, the contract, and/or Critical Reviewer, per
ADR-016's own Scope of Impact) — this spec does not decide, redesign, or presume that solution.

Module 4 is, however, the concrete place an unresolved decision first becomes visible during real
work — literally how the ADR-016 evidence itself was produced, via a simulated Frontend Engineer.
Blueprint Gate and Fidelity Review's "blueprint ambiguity" path (§5, §6) formalize that same
detection as a first-class, reported outcome instead of an ad hoc simulation. This is deliberate
defense-in-depth, not a substitute: it is the necessary safety net for as long as ADR-016's own fix
doesn't exist, and remains good practice afterward, since no upstream check can be proven complete
(the same "never accept a subagent's output blindly" posture the Orchestrator already applies
everywhere else, architecture spec §3).

## 10. Error Handling

- **Precondition not met** (`## Production Brief` missing) — Setup stops immediately, writes zero
  files, tells the user to complete Module 3 first (§2).
- **Blueprint ambiguity found pre-generation** — Blueprint Gate stops before Generation ever runs;
  no code written; `Blueprint rejected` report produced (§5.1, §8).
- **Build cannot be fixed within 3 attempts** — Generation returns terminal failure;
  `Build failed` report produced, whatever code exists is left in `frontend/` for manual
  inspection, not deleted (useful debugging context, consistent with not silently discarding
  work).
- **Fidelity cannot be reconciled within 2 correction attempts** — `Fidelity check failed` report
  produced; the buildable-but-imperfect result is still delivered (§5.2).
- **Blueprint ambiguity found post-build** (Blueprint Gate miss) — Fidelity Review stops
  immediately, no correction attempt; `Blueprint rejected` report produced (§5.2).
- **True client dependency still open** — never an error; placeholder + report line item (§6).

## 11. Testing & Validation Strategy

Three-level pyramid, mirroring Module 2 design spec §8 — each level catches a class of failure the
others cannot:

**Level 1 — Structural validation.** `implementation-report.md` section presence and `## Status`
enum-membership check (script, extends `scripts/validate_brain_note.py`'s pattern or a sibling
validator). Fast, deterministic.

**Level 2 — Deterministic fixtures.** At least two fixture blueprints checked into
`tests/fixtures/module-4/`:
- A deliberately **complete** blueprint (all decisions resolved, only legitimate client
  dependencies open) — exercises the full happy path: Setup → Blueprint Gate (pass) → Generation
  (success) → Fidelity Review (pass) → Handoff (`Delivered`).
- A deliberately **incomplete** blueprint, seeded with the exact ADR-016 pattern (e.g. an
  unspecified component choice) — exercises Blueprint Gate correctly stopping before any code
  generation, producing `Blueprint rejected` with an accurate, specific gap description.

**Level 3 — Live smoke test.** Run manually before release (`claude --plugin-dir`, ADR-010): a
real dispatch of `frontend-implementer` that actually runs `npm install`/`npm run build` against
the fixture blueprint, proving the build-repair loop and the Bash allowlist behave as designed
against the real tool, not simulated output. Validates integration; Level 2 validates logic.

## 12. Relationship to Module 1-3 & Governance

Module 4 does not modify Module 1, Module 2, or Module 3's own files. It is additive:

- `docs/PROJECT_WORKSPACE_CONTRACT.md` gains one new file-level rule (§8) — a new file type, not a
  change to how `brief.md`/`concept.md` are read or written by any earlier module.
- Studio Brain is not touched — Module 4 doesn't consult Design DNA or Principles directly; that
  reasoning already happened in Module 3, and Module 4's job is faithful translation of its output,
  not independent design judgment.
- `docs/ROADMAP.md`'s Module 4 entry needs updating to reflect this spec's actual scope (§1) and
  completion criteria — a real client blueprint either reaches `Delivered`, or is correctly and
  informatively rejected back to Module 3; both are valid, demonstrable outcomes of the module, not
  just the happy path. Deferred to the implementation plan / freeze pass, not done by this spec.
- This spec is the designed answer to the previously-open Architectural Risk (`PROJECT_STATUS.md`):
  *"Module 4's subagent-Orchestrator reintegration is undesigned... Design this explicitly before
  Module 4 implementation starts, not during it."* §5 is that design. Marking the risk resolved is
  freeze-pass work, not done by this spec.
- No ADR is required for Module 4 itself, per the same reasoning Module 2's design spec gives (§9
  there): none of ADR-013's four evidence-driven-change conditions are triggered by anything in
  this design, since nothing here changes a frozen module's existing behavior.
- Standard feature-branch → PR → merge workflow (ADR-009) applies to Module 4's implementation, per
  `ROADMAP.md`'s explicit instruction that Module 3's direct-to-`master` history was a one-off
  exception, not a new precedent.

## 13. Out of Scope for v1

Explicitly deferred — not because any of these are unimportant, but because none is needed for a
working first version:

- **Browser-based QA** (visual regression, responsiveness, accessibility audits, Lighthouse,
  interaction testing) — a future module, once its own tooling requirements (a running dev server,
  a browser backend) are worth designing for. The original architecture-spec sketch's "Design
  Critique / Accessibility Review / Performance Review subagents" belong here, not in this spec.
- **Deployment or hosting** of the generated project.
- **Configurable output stack** — fixed to Next.js + Tailwind + shadcn/ui + Framer Motion; no real
  usage evidence yet demands otherwise (§1). Treat a future need as a separate architectural
  extension, per ADR-013's own evidence bar, not something to build speculatively now.
- **ADR-016's actual fix** — Module 3-side, not this spec's to design (§9).
- **Versioned history of `frontend/`** across runs — always regenerated, never diffed/merged (§7).
- **Runtime-verified Bash restriction** for the Frontend Implementer subagent — inherits the
  existing allowlist-only limitation (§4), does not solve it.

## 14. Boundary With the Future Browser-Based QA Module

Documentation only — this section makes explicit what §1, §5.2, §6, and §13 already imply about
the boundary between Module 4 and whatever browser-based QA work comes after it. It changes nothing
about the design itself.

**Naming note:** "the future QA module" below refers to the browser-based QA capability deferred in
§13 (visual, accessibility, performance, interaction) — it is deliberately **not** called "Module
5." `ROADMAP.md`'s actual Module 5 is the Studio Brain Learning Loop (Knowledge Extraction +
`brain-review`), an unrelated future module with a different responsibility. The QA capability has
no assigned roadmap number today; this spec does not assign it one.

### What Module 4 guarantees

Only when `## Status` (§8) is `Delivered` or `Fidelity check failed` — both require a successful
build (§3 ownership table: Fidelity Review only ever runs after Generation succeeds):

- **A successful build.** The code in `frontend/` installs and compiles cleanly (§4) — verified
  mechanically, not asserted.
- **Deterministic project structure.** Fixed output stack (Next.js + Tailwind + shadcn/ui + Framer
  Motion, §1), the same scaffold approach every run — no structural guesswork for a downstream
  consumer to account for.
- **A reproducible artifact.** `frontend/` is regenerated from the current `brief.md`/`concept.md`
  on every run, never incrementally patched (§7) — a downstream consumer always sees a fresh
  projection of the current blueprint, never stale merged state.
- **Code-level fidelity to the approved blueprint — full, only when `Delivered`.** Every component
  in `## Production Brief`'s inventory exists, section order matches `## UX Structure`, tokens match
  `## Visual System`, required interactions are implemented in code (§5.2). When `## Status` is
  `Fidelity check failed` instead, this guarantee is **partial** — the report's "Fidelity
  divergences" field (§8) states exactly what still diverges; it must be read before assuming
  structural completeness.

### What Module 4 does not guarantee

Never checked by this module, by design (§1, §5.2 — code-level review only, "never a browser, never
a dev server"):

- Visual correctness as rendered in a browser.
- Accessibility compliance.
- Performance/Lighthouse scores.
- Responsive behavior across viewports.
- Animation quality or smoothness (Framer Motion code exists per the blueprint; its runtime
  behavior is never observed).
- Runtime interaction correctness (a build/compile pass never executes interactive code paths).

### What the future QA module may assume

- **Must check `## Status` before touching `frontend/` at all.** Only `Delivered` and
  `Fidelity check failed` ever leave a build-verified artifact behind. `Build failed` may leave
  partial code in `frontend/` for human debugging (§10) but it is explicitly **not** proven to
  build — a QA module must not attempt to run or audit it. `Blueprint rejected` leaves no code at
  all (§5.1).
- On `Delivered`: may assume the build succeeds and the code structurally matches the blueprint —
  may proceed straight to browser-based checks.
- On `Fidelity check failed`: may assume the build succeeds, but must read "Fidelity divergences"
  first — some blueprint-specified elements may be absent or different from spec.
- May **not** assume that build success implies runtime correctness, rendering correctness, or
  accessibility compliance — none of those are evaluated by Module 4 at all.
- May **not** assume placeholder assets (for `Open dependencies` carried from the blueprint, §6)
  are final content.

### Responsibilities that stop at Module 4

Compile-time and structural correctness — verified, and Module 4's responsibility ends there.
Everything observable only by actually running and rendering the application (visual, accessible,
performant, responsive, animated, interactive) is explicitly out of scope here (§13) and starts
fresh with the future QA module — Module 4 does not partially cover this ground, so there is no
overlap to reconcile later.

## 15. New Plugin Surface Area

For the implementation plan: this design adds

- `skills/frontend-engineer/SKILL.md` — the skill entry point, Session Start, Sequencing (§3),
  Error Handling (§10).
- `skills/frontend-engineer/references/setup.md`, `blueprint-gate.md`, `fidelity-review.md`,
  `handoff.md` — one reference file per reasoning/writing stage, mirroring Module 2's
  `scope-and-context.md` / `evidence-review.md` / `synthesis-and-recommendations.md` /
  `report-assembly.md` pattern exactly. Generation (§3, §4) stays inline in `SKILL.md`'s Sequencing
  text, not its own reference file — the same treatment Module 2 gives its mechanical Acquisition
  dispatch step, for the same reason (it is not a reasoning stage).
- `agents/frontend-implementer.md` — the new subagent (§4), first addition to the existing
  `agents/` directory since Module 2.
- A new `## File-Level Rules — implementation-report.md` section in
  `docs/PROJECT_WORKSPACE_CONTRACT.md` (§8).
- `tests/fixtures/module-4/` — the two fixture blueprints described in §11.

Detailed task breakdown is for the implementation plan, not this spec.
