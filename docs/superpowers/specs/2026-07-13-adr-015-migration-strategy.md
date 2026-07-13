# ADR-015 Migration Strategy — Relocating Client Project Artifacts

**Date:** 2026-07-13
**Status:** Proposed — awaiting project owner approval
**Depends on:** [`DECISIONS.md`](../DECISIONS.md) ADR-015 (approved 2026-07-13)
**Precedes:** A future implementation plan (`docs/superpowers/plans/`), not yet written

## Purpose and Non-Goals

ADR-015 decided *that* client project artifacts move out of the plugin repository. This document
decides *how to approach* that move safely — sequencing, risk containment, and the fate of existing
data. It intentionally contains no task breakdown, no file-by-file edit list, and no line-level
implementation detail; those belong in the implementation plan that follows once this strategy is
approved, per the project owner's explicit instruction.

This document answers exactly six questions, each as its own section: migration shape
(one-shot vs. incremental), backward compatibility, temporary coexistence, the `acme-plumbing`
example, the transition path for validators/contracts/docs, and rollback. A governing invariant,
added at the project owner's explicit request, constrains all six.

## Migration Invariant

At every point in time, during and after the migration, exactly one workspace root is active for a
given session — never two, never "whichever exists," never a merge of both. This invariant is
stricter than, and takes precedence over, any convenience the sections below might otherwise gain
from relaxing it.

Concretely, this rules out:

- **Automatic fallback** between the old (`${CLAUDE_PLUGIN_ROOT}/project-workspace/`) and new
  (client-cwd-anchored) layouts — a skill must never try the new location and silently fall back to
  the old one if not found, or vice versa.
- **Runtime detection of "whichever exists"** — no logic that inspects both candidate locations and
  picks whichever happens to contain a `brief.md`/`concept.md`/`report.md`. Two engagements with the
  same slug could plausibly exist in both locations at once; a "pick whichever exists" rule has no
  principled way to choose, and could silently interleave reads from one location with writes to the
  other without either operation being wrong on its own.
- **Dual-write** — a skill must never write the same artifact to both locations "to be safe" during
  the transition. This defeats the purpose of the migration (a single, cwd-anchored source of
  truth), reintroduces exactly the plugin-repository coupling ADR-015 exists to remove, and creates
  two artifacts that can drift out of sync with no mechanism to reconcile them.
- **Mixed workspace state** — a session must never resolve some artifacts of one engagement (e.g.
  `brief.md`) against one root and others (e.g. `concept.md`, `report.md`) against a different root.

**Failure mode:** if the active workspace root cannot be resolved — by whatever single, explicit
mechanism the eventual implementation settles on (determined by §1's validation spike) — the skill
fails immediately and visibly. It does not fall back to a default, does not guess, and does not
attempt to self-correct. This mirrors the fail-fast discipline this project already applies
elsewhere: `agents/references/acquisition-procedure.md`'s Degradation Rules forbid a capability
failure from producing partial output or a silent substitute, and ADR-014 concluded the Orchestrator
must never second-guess a subagent's own fail-fast report. The same discipline applies here — a
skill must never second-guess its own resolved workspace root, either.

**How this constrains the six sections below:** this invariant is why §1 rejects per-module
incremental migration (the shape most likely to require detecting "whichever layout exists"), why
§2 rejects backward-compatible dual-path reads, and why §3 places coexistence at the git-branch
level rather than inside running skill content — a branch is either entirely on the old convention
or entirely on the new one, never both at once within a single running session. No recommendation
below needs to change to comply with this invariant; it makes explicit a constraint the
recommendations already assumed.

## 1. One-shot or incremental migration?

**Recommendation: neither pure one-shot nor per-module incremental — validate the new path
mechanism narrowly first, then apply it atomically across every affected file in one coordinated
change.**

Three shapes were considered:

- **(A) Pure one-shot** — rewrite every reference in every affected file in a single pass, then
  live-validate the whole result. This repeats the *shape* of ADR-008's fix (one coordinated
  commit, 8 files, 34 occurrences) but not its risk profile. ADR-008 could move fast in one shot
  because `${CLAUDE_PLUGIN_ROOT}` was already a known, documented, officially-supported token by
  the time it was applied broadly — the mechanism itself was never in question, only its
  application. This migration does not have that luxury yet: ADR-015 explicitly leaves two
  mechanism-level questions open (does `${CLAUDE_PROJECT_DIR}` actually resolve inside real
  skill/reference content against a client directory with no `.git`; do the plugin-namespaced
  acquisition MCP tools actually work when invoked, not just listed, from a separate cwd). Rewriting
  nine-plus files against an unproven mechanism risks discovering a failure only after every file
  has already changed.
- **(B) Validate-first, then one-shot apply** — resolve the two open questions with a small,
  narrowly-scoped spike (a throwaway skill or a two-file test, not the real reference files),
  confirm which anchor mechanism actually works, and only then rewrite every real affected file
  (Module 1's six reference files + `SKILL.md`, Module 2's `SKILL.md` + two reference files,
  `PROJECT_WORKSPACE_CONTRACT.md`, `ARCHITECTURE.md`) in one coordinated change, on one feature
  branch, validated live end-to-end (ADR-010) before merge. This preserves ADR-008's proven
  benefit — internal consistency, no file left on a stale convention — while removing its
  precondition failure mode (this migration's mechanism genuinely isn't proven yet, unlike
  `${CLAUDE_PLUGIN_ROOT}` was).
- **(C) Per-module incremental** (e.g., migrate Module 2 first, leave Module 1 on the old
  convention for a period, migrate it later) — rejected. The two modules share one path convention
  today, not two independent ones. A single client engagement that touches both Orchestrator output
  (`brief.md`/`concept.md`) and a Website Audit (`report.md`) in the same session would see
  inconsistent behavior mid-migration — some artifacts landing in the client directory, others
  still landing in the plugin repo, with no technical reason a real user could infer for the split.
  This is the same class of silent inconsistency this project has already been bitten by
  (ADR-004's tag-mirroring defects, ADR-012's contract-drift risk) and a longer incremental rollout
  only extends the window where two conventions must both be understood and maintained
  simultaneously — directly working against the goal of preserving Module 1/2 stability.

Recommendation **(B)** is the answer to this section: prove the mechanism cheaply and in isolation,
then apply it everywhere at once.

## 2. Is backward compatibility with the current layout required?

**Recommendation: no.**

Module 1's entire resume mechanism is stateless and purely file-existence-based — `SKILL.md`'s
Session Start checks whether `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/brief.md`
exists and resumes at the first missing section if so. There is no separate pointer file, index, or
database entry anywhere that would need dual-reading or a migration script. Module 2's audits are
similarly self-contained per `<audit-id>` folder, never referenced from outside their own directory.

More directly: this project has no real, in-flight client engagement depending on the old layout
today. `acme-plumbing` (see §4) is a worked example, not live client work, and the project is
explicitly at "today's single-user scale" (`PROJECT_STATUS.md`) with Module 3 not yet approved to
start. Building dual-path read support (check new location, fall back to old) would add real
surface area — another thing to test, another place path-resolution bugs can hide — to defend data
that does not exist. That directly contradicts this migration's own stated goal of minimizing risk.
If a genuine backward-compatibility need ever materializes (e.g., a real client engagement exists
under the old layout at the moment this ships), it should be handled then, as a one-time manual
directory move, not as permanent dual-path logic in the skills themselves.

## 3. Should both layouts temporarily coexist during migration?

**Recommendation: yes, but at the git-branch level, not the running-code level.**

This is a different question from §2. §2 asks whether *old data* must remain readable long-term;
this asks whether the *migration process* needs a transitional safety window. It does — but this
project already has the exact mechanism for it, used by every prior module (ADR-009): a dedicated
feature branch in its own worktree. `master` keeps the current, frozen, fully-working
`${CLAUDE_PLUGIN_ROOT}`-anchored convention completely untouched and mergeable-from at any time
until the new convention is fully rewritten, live-validated, and reviewed on the branch. The two
layouts "coexist" as two different git refs, never as two simultaneously-active code paths inside
the same skill content — which is both simpler and directly avoids the split-behavior risk
identified in §1(C). No new coexistence mechanism needs to be invented for this migration.

## 4. How should `acme-plumbing` be handled?

**Recommendation: leave it in place under `project-workspace/acme-plumbing/`, explicitly
re-labeled as a frozen, pre-ADR-015 historical reference — do not migrate it, do not delete it.**

`acme-plumbing` is named directly in `PROJECT_WORKSPACE_CONTRACT.md` and `ARCHITECTURE.md` as
Module 1's canonical worked example, and is cited for a specific purpose — demonstrating the
expected level of arithmetic transparency in `## Decision Framework Scoring` and the general shape
of a correctly-formatted `brief.md`/`concept.md`. That documentation value survives the migration
untouched; deleting it would lose a real reference for no benefit.

Relocating it to demonstrate the *new* layout was considered and rejected: under the new
architecture, a client engagement's artifacts do not belong inside the plugin repository at all —
manufacturing a "new-style" example client directory and keeping it inside `AIStudio` would
directly contradict the architecture the migration exists to establish. If a live demonstration of
the new Engine/Client Project split is wanted later, it belongs with the already-filed "Plugin
Installation & Developer Quickstart" backlog item (`PROJECT_STATUS.md` Technical Debt, Medium) as
onboarding material in an actual separate directory — not as part of this migration.

Action required in the migration itself: update the citations in `PROJECT_WORKSPACE_CONTRACT.md`
and `ARCHITECTURE.md` to note `acme-plumbing` is a pre-migration, format-only reference (path
convention predates ADR-015), so a future reader isn't misled into treating its location as the
current convention.

## 5. How do validators, contracts, and documentation transition without breaking workflows?

Three different transition profiles, by actual coupling:

- **Validators (`scripts/validate_brain_note.py`, `scripts/validate_website_audit.py`) — already
  decoupled, effectively unaffected.** Both take the target path as a CLI argument rather than
  hardcoding `${CLAUDE_PLUGIN_ROOT}` internally (confirmed by inspection during ADR-015's drafting).
  They will validate a client-directory `report.md` exactly as they validate today's
  plugin-repo-relative one. Only cosmetic updates are needed (help text / examples mentioning
  `project-workspace/<slug>/...`), and these can happen independently of the main migration, at any
  time, with no coordination risk.
- **`docs/PROJECT_WORKSPACE_CONTRACT.md` and `docs/ARCHITECTURE.md` — must change in the same
  commit as the reference files, never after.** ADR-012 already established this project's standing
  rule that the contract and the reference files it governs must never drift apart; this migration
  is not an exception. The implementation plan (once written) should treat "update the contract and
  architecture doc" as part of the same atomic change identified in §1(B), not a follow-up.
- **`docs/DECISIONS.md`, `docs/ROADMAP.md`, `docs/PROJECT_STATUS.md` — updated only once
  implementation actually starts**, consistent with ADR-015's own `Consequences` section, which
  left these untouched deliberately. This strategy document does not change that.

"Without breaking existing workflows" in concrete terms means: the Orchestrator's Session-Start
resume check (§2) must be re-exercised live, post-migration, against the new location before the
branch merges — not assumed to keep working because the old logic "should" transfer. This is a
live-validation item for the eventual implementation plan, not a design commitment made here.

## 6. Rollback strategy

Rollback has two different triggers, with two different costs, by design:

- **If the narrow validation spike (§1(B)'s first step) shows the primary candidate mechanism
  doesn't work** (e.g. `${CLAUDE_PROJECT_DIR}` fails to resolve inside real skill content) — this
  is cheap. No real reference file has been touched yet at that point. The fallback candidate
  already has partial evidence behind it: ADR-015's own spike confirmed bare cwd-relative paths
  resolve correctly for `Write`/`Bash` tool calls (though not yet proven from *inside* real
  skill/reference content the way the primary candidate needs to be) — try that path next, still
  before touching any real file.
- **If an unexpected platform limitation surfaces later, during the full atomic rewrite's own
  live-validation pass (post-rewrite, pre-merge)** — rollback is simply not merging. Per §3, `master`
  is never touched until the branch is fully validated and reviewed, so "rollback" costs nothing
  more than deleting the feature branch and worktree, exactly as any prior module's failed live
  validation would. Module 1 and Module 2 remain exactly as frozen as they are today.
- **Worst case — the migration turns out not to be achievable as designed at all** (both candidate
  mechanisms fail from inside real skill content) — this is not a code rollback but an architectural
  one: record a new ADR (following this project's own precedent of correcting itself via a new
  entry rather than editing history, as ADR-014 did) that either narrows ADR-015's scope to what
  actually works, or falls back to ADR-013's default of preserving the current foundation. This
  would itself be new evidence, handled the same evidence-driven way every decision in this project
  has been.

In all three cases, the cost of rollback is bounded by how early the failure is caught — which is
exactly why §1 recommends validating the mechanism narrowly before touching any real file, rather
than discovering a platform limitation only after a full rewrite.

## Gating conditions before an implementation plan can be written

Per ADR-015, these two questions are non-blocking for the *architectural decision* but are
directly load-bearing for *this migration's first step* (§1(B)'s spike) and should be resolved
there, not assumed:

1. Does `${CLAUDE_PROJECT_DIR}` resolve correctly when substituted inside real skill/reference
   `.md` content, pointed at a client directory with no `.git` marker?
2. Do the plugin-namespaced `mcp__plugin_ai-design-studio_chrome-devtools__*` tools function
   correctly when actually invoked (not just listed) from a session whose cwd is a separate client
   directory?

The implementation plan's first task should be exactly this narrow spike — not a rewrite of any
real file — with the rest of the plan sequenced behind its result, per §1(B). The spike must itself
resolve to a single, deterministic mechanism (per the Migration Invariant above) — it is not
license to design a "try candidate A, fall back to candidate B" runtime check; if a candidate fails,
the spike simply moves to evaluating the next candidate before any real file is touched, never both
at once in the shipped mechanism.

## Summary of Recommendations

| Question | Recommendation |
|---|---|
| Migration invariant | Exactly one active workspace root at any time — no fallback, no "whichever exists" detection, no dual-write, no mixed state; unresolved root fails immediately |
| Migration shape | Validate mechanism narrowly first, then one coordinated atomic rewrite (not pure one-shot, not per-module incremental) |
| Backward compatibility with old layout | Not required — no dual-path logic in skill content |
| Temporary coexistence | Yes, at the git-branch level only (ADR-009's existing worktree pattern), never as simultaneous code paths |
| `acme-plumbing` | Leave in place, re-labeled as a frozen pre-ADR-015 format reference; do not migrate or delete |
| Validators/contracts/docs | Validators effectively unaffected (path is a CLI arg); contract + architecture doc updated in the same commit as reference files; status docs updated only once implementation starts |
| Rollback | Branch-isolated (ADR-009) — early spike failure is cheap and pre-rewrite; late failure means simply not merging; total failure means a new ADR, not a silent revert |
