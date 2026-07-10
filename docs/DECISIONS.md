# Architecture Decision Records

Historical memory of the Studio. Every significant decision — architectural, methodological, or a
correction discovered during implementation — gets an entry here, even after it's superseded.
Newest first.

---

## ADR-010 — Require real live-plugin validation before merging Module 1

**Date:** 2026-07-10

**Context:** Module 1's Task 16 ("end-to-end dry run") was implemented as a manual role-play — the
main session simulated the orchestrator's behavior by reading files and reasoning about them, but
never actually invoked the plugin through Claude Code's real discovery/dispatch mechanism. A task
reviewer flagged this as an Important, plan-mandated gap.

**Decision:** Before merging to `master`, run the plugin in a completely fresh `claude
--plugin-dir` session — the same mechanism a real installed plugin uses — driving the full
workflow non-interactively, and inspect the resulting tool-call trace directly rather than trusting
a summary.

**Alternatives considered:**
- Accept the manual role-play as sufficient (rejected — a role-play cannot catch bugs in the
  plugin's actual discovery/dispatch/path-resolution mechanics, only in the *content's* reasoning).
- Have the reviewing subagent re-run the role-play more rigorously (rejected — same fundamental
  blind spot, still not exercising real Claude Code plugin loading).

**Consequences:** Directly caught ADR-008 (the `${CLAUDE_PLUGIN_ROOT}` path bug) — a defect the
role-play structurally could not have found, since it never resolved a real relative path against
a real skill directory. Cost: significantly more session time and two full live-plugin runs before
merge.

**Future implications:** Every future module's "dry run" or "verify end to end" task must include
at least one real `claude --plugin-dir` invocation before being considered done, not just a
reasoning walkthrough.

---

## ADR-009 — Merge Module 1 to `master` only after full implementation + review

**Date:** 2026-07-09

**Context:** Needed a branching strategy for implementing a 16-task plan without risking `master`'s
status as the stable, spec-only baseline.

**Decision:** Dedicated feature branch `module-1-studio-orchestrator` in a git worktree
(`.worktrees/module-1-studio-orchestrator`), isolated from the main checkout. All implementation,
review, and subagent iteration happens there. `master` stays spec-only until the branch is fully
implemented, validated, and reviewed, then merges via fast-forward.

**Alternatives considered:**
- Implement directly on `master` (rejected — no clean rollback point, no stable branch to point
  collaborators/CI at during multi-day implementation).
- Feature branch without a worktree (rejected — worktree isolation meant the main checkout stayed
  untouched and usable throughout implementation, at negligible extra cost).

**Consequences:** Clean 24-commit history on `master` after merge, each commit independently
reviewable. Required extra discipline to never work directly in the main checkout during
implementation.

**Future implications:** Same pattern (worktree + feature branch + review-then-merge) should be the
default for every future module.

---

## ADR-008 — Prefix all Studio Brain / project-workspace paths with `${CLAUDE_PLUGIN_ROOT}`

**Date:** 2026-07-10

**Context:** Live-plugin testing (ADR-010) revealed that Claude Code resolves a bare relative path
written in skill/reference content (e.g. `studio-brain/manifesto.md`) against the *individual
skill's own directory* (`skills/studio-orchestrator/`), not the plugin root. Every reference to
`studio-brain/` and `project-workspace/` across `SKILL.md` and all 7 reference files was written as
a bare path, so the first live run failed to find `studio-brain/manifesto.md` entirely and silently
substituted unrelated documents for the rest of the session instead of erroring loudly.

**Decision:** Prefix every `studio-brain/` and `project-workspace/` reference in skill content with
`${CLAUDE_PLUGIN_ROOT}/`, the official Claude Code token for plugin-root-relative paths — except
inside the one literal output template (`decision-framework.md`'s `## Output` block) that gets
copied verbatim into a client-facing `concept.md` file, where the unexpanded token would otherwise
leak into the deliverable as human-readable text.

**Alternatives considered:**
- Restructure the Brain to live inside the skill's own directory (rejected — breaks the
  architecture's Studio Brain vs. project-workspace separation, and Obsidian's expectation of a
  stable vault root).
- Pass the Brain path as a runtime parameter instead of a hardcoded token (rejected — adds
  configuration surface for zero benefit; `${CLAUDE_PLUGIN_ROOT}` already solves this natively).

**Consequences:** Fixed across 8 files, 34 occurrences (commit `6b5aaa9`). A whole-branch reviewer
caught one over-application into the literal output template (reverted in `cbb1c0a`). A near-final
validation sweep after merge caught two inspiration notes still missing an unrelated tag (see
ADR-004) — unrelated to this fix, but found in the same validation pass.

**Future implications:** Every new reference file or skill added in any future module must use
`${CLAUDE_PLUGIN_ROOT}/` for any Brain or project-workspace path from the start — this is now a
structural requirement, not a style preference. A pre-commit or CI grep check for bare
`studio-brain/`/`project-workspace/` references (excluding literal output templates) would catch
regressions automatically; not yet built.

---

## ADR-007 — Studio Brain content is read-only in Module 1

**Date:** 2026-07-09

**Context:** The architecture defines a full write/promotion path (Knowledge Extraction subagent +
`brain-review` skill, Module 5) for how new knowledge enters the Brain. Module 1 has no completed
real project yet, so there is nothing genuine to extract.

**Decision:** Module 1's thinking modes only ever read Studio Brain content. `SKILL.md` explicitly
states: "Never writes to `${CLAUDE_PLUGIN_ROOT}/studio-brain/` — Module 1 is read-only against the
Brain. Writing/promotion is Module 5."

**Alternatives considered:** Let Module 1 write ad hoc notes directly into the Brain when a
thinking mode notices something reusable (rejected — bypasses the experimental → approved
lifecycle and human-approval gate the whole Brain design depends on; would let one module's
untested judgment silently shape permanent knowledge).

**Consequences:** Module 1 cannot demonstrate the learning loop at all — that's deferred entirely
to Module 5, by design, not as a shortcut.

**Future implications:** No module before Module 5 should write to `studio-brain/` outside its
`experimental/` staging folders, and nothing should ever write directly into an approved folder
without going through `brain-review`.

---

## ADR-006 — Decision Framework produces a recommendation, not an automatic winner

**Date:** 2026-07-09

**Context:** A purely mechanical "highest weighted score wins" rule is simple to implement but can
override a qualitative concern a reviewer already raised (e.g., a close second that resolves a
named risk better than the top-scoring option).

**Decision:** The Decision Framework's Step 6 requires stating a recommendation with reasoning: the
highest weighted sum is a strong default, but a close second that better resolves a concern raised
elsewhere in review can be recommended instead — explicitly, not silently.

**Alternatives considered:** Mechanical highest-score-wins with no override (rejected — makes the
framework a black box that can't incorporate qualitative judgment the studio already produced
elsewhere in the same review).

**Consequences:** Both live-test runs (Acme Plumbing, Loopwise Analytics) picked the mechanically
highest-scoring candidate both times — the override path exists but hasn't been exercised by real
usage yet.

**Future implications:** Module 3's granular decisions (Hero A/B, etc.) inherit this same
mechanism and the same override discipline.

---

## ADR-005 — One Orchestrator, four thinking modes, strictly sequential in Module 1

**Date:** 2026-07-09

**Context:** Companion decision to ADR-001 (one Orchestrator, not 8 agents). Within that
Orchestrator, thinking modes could in principle run in parallel (e.g., Business Consultant and
Discovery exploring independent questions at once).

**Decision:** Module 1 assumes strictly sequential mode execution: Business Consultant → Discovery
→ Strategy → Creative Director, each fully completing (through Critical Reviewer L1) before the
next begins.

**Alternatives considered:** Parallel exploration of independent questions (deferred, not
rejected — architecture spec §14 explicitly leaves this open for later reconsideration once real
usage exists to evaluate against).

**Consequences:** Simpler to implement, test, and reason about for a first module; no
context-merging logic needed between modes.

**Future implications:** Explicitly an open question (architecture spec §14), not a closed
decision — revisit only with real usage data, not speculatively.

---

## ADR-004 — Frontmatter is the source of truth; tags must mirror it exactly

**Date:** 2026-07-09 (spec), recurring implementation defect through 2026-07-10

**Context:** Studio Brain spec §3 defines five tag namespaces (`#domain/*`, `#axis/*`, `#stage/*`,
`#project-type/*`, `#status/*`) that must mirror specific frontmatter fields so Obsidian's tag pane
and graph view stay useful. This rule was violated four separate times during Module 1
implementation: principle `P-006` (missing `#project-type` tag), both inspiration notes (missing
`#project-type` tags, then later missing `#status/approved`).

**Decision:** Treat every tag-mirroring gap as a mechanical, unambiguous defect against an
already-approved spec rule — fix immediately via a small, targeted change, not a design
discussion. The last instance (both inspiration notes missing `#status/approved`) was caught by a
post-merge validation sweep on `master` and fixed directly (commit `9fb6767`).

**Alternatives considered:** Relax the rule to make tags optional/best-effort (rejected — defeats
the entire purpose of the tagging system, which exists specifically so Obsidian's graph/tag views
reflect frontmatter without manual duplication effort).

**Consequences:** Four fix commits across Module 1. No structural change to the rule itself — it
was correct throughout; the defects were all authoring mistakes, not spec problems.

**Future implications:** `scripts/validate_brain_note.py` checks frontmatter keys exist and body
sections exist, but does **not** currently check tag-mirroring. A dedicated tag-mirroring check
(similar to the ad hoc Python sweep used during Module 1's post-merge validation) is real, known
technical debt — worth adding to the validator before Module 2 seeds more Brain content.

---

## ADR-003 — Design DNA and Website Audit explicitly out of Module 1 scope

**Date:** 2026-07-09

**Context:** The original architecture brief could be read as including these in an MVP. Both
require either manual creative-taste seeding (Design DNA) or a whole separate subagent-based
subsystem (Website Audit) that Module 1's orchestrator-only design doesn't need.

**Decision:** `studio-brain/design-dna/` ships empty in Module 1; Idea Generation Engine and
Creative Director must treat an empty folder as normal, not an error. Website Audit is deferred
entirely to Module 2.

**Alternatives considered:** Seed a handful of placeholder Design DNA notes to avoid the empty-
folder code path (rejected — placeholder taste notes would be fabricated, violating the Brain's
"genuine curated knowledge, not invented precision" principle).

**Consequences:** Verified working correctly in both live-test runs — the empty-folder path was
exercised for real, not just asserted, and handled without error both times.

**Future implications:** Design DNA seeding is a real manual prerequisite for Module 3 (see
`ROADMAP.md`), not automatic or optional.

---

## ADR-002 — Studio Brain stored as plain markdown + frontmatter, Obsidian as an optional viewer

**Date:** 2026-07-09

**Context:** Needed a storage format for permanent, cross-project studio knowledge that supports
rich cross-linking and browsing without introducing a hard runtime dependency.

**Decision:** Plain markdown files with YAML frontmatter and Obsidian-style wikilinks. Storage,
access, and visualization are three independent layers — Claude Code agents read/write via normal
filesystem operations regardless of whether Obsidian is ever opened.

**Alternatives considered:**
- A database (SQLite, etc.) — rejected: no meaningful query needs yet, adds a dependency and a
  migration surface for no current benefit, and loses git-diffability.
- Requiring an Obsidian Local REST API MCP bridge as the primary access path — rejected: makes a
  visualization tool a hard runtime dependency, which the architecture explicitly refuses.

**Consequences:** Every Brain note is a plain file `scripts/validate_brain_note.py` can check
structurally; git history is a full audit trail of the studio's evolving philosophy.

**Future implications:** An MCP bridge to Obsidian remains a valid optional future enhancement
(architecture spec §11) but must never become required.

---

## ADR-001 — One Orchestrator skill instead of one subagent per thinking-mode role

**Date:** 2026-07-09

**Context:** The original product brief implicitly proposed one subagent per role (Business
Consultant, Discovery, Strategy, Creative Director, etc. — 8 roles total).

**Decision:** A single Orchestrator skill runs all thinking modes in the main conversation thread,
sharing full context, switching "posture" rather than switching agents.

**Alternatives considered:** One subagent per role (rejected — subagents get an isolated context
window and return a single final answer; a Business Consultant subagent has no visibility into
what a Discovery subagent learned five minutes earlier, breaking the studio's core requirement that
business, discovery, strategy, and creative decisions visibly build on each other and can
self-challenge earlier assumptions as the project progresses).

**Consequences:** Subagents are reserved for genuinely self-contained, heavy, or parallelizable
work (crawling, code generation, narrow audits, knowledge extraction) — none of which needs the
Orchestrator's conversational context. Module 1 correctly has zero subagents, confirmed structurally
by both the plan (line 20: "any subagent (Module 2/4/5)" is explicitly out of scope) and by the
final live-test validation.

**Future implications:** Every future module must justify a new subagent against this same test —
does the work need isolation/heaviness/parallelism, or does it need the Orchestrator's shared
context? If the latter, it's a thinking mode or an engine, not a subagent.
