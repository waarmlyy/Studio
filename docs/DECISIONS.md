# Architecture Decision Records

Historical memory of the Studio. Every significant decision — architectural, methodological, or a
correction discovered during implementation — gets an entry here, even after it's superseded.
Newest first.

> **Change policy in effect since the Module 1 freeze (ADR-013):** the frozen foundation changes on
> evidence, not on ideas. Before proposing any change to Module 1, check it against the four
> qualifying conditions in ADR-013. If none apply, the default is to leave it alone.

---

## ADR-014 — Subagent tool calls are interleaved in `--output-format json` traces; attribute by position, not presence

**Date:** 2026-07-12

**Context:** During Module 2's Task 14 live validation (real `claude --plugin-dir` runs, per
ADR-010), a browser/MCP tool call (`mcp__plugin_ai-design-studio_chrome-devtools__navigate`) was
observed in a session's `--output-format json` trace immediately after an `Agent` dispatch to
`website-audit-crawler`. This was read as the Orchestrator itself calling a browser tool directly —
a real architecture violation, since `skills/website-audit/SKILL.md` explicitly forbids exactly
that. The finding was raised with the project owner and led to a defensive hardening commit
(`de9a2fb`, "Make subagent capability-failure reports final; forbid Orchestrator self-check")
strengthening the Orchestrator's Error Handling contract.

A subsequent live run reproduced what looked like the same pattern
(`mcp__plugin_ai-design-studio_chrome-devtools__get_accessibility_tree`, called with a probe-style
argument immediately after another `Agent` dispatch). Closer inspection this time — checking the
call's array index relative to the enclosing `Agent` tool_use and its own tool_result, and cross-
referencing the dispatched subagent's own `usage.tool_uses` count and the first-person wording of
its final report — showed the call was positioned *strictly between* the `Agent` dispatch and the
`Agent`'s own tool_result, the subagent's reported `tool_uses` count was exactly 1 (matching this
one call), and the subagent's own final report narrated the call in the first person as its own
Step 0 capability check. This is not ambiguous once checked this way: `claude --plugin-dir ...
--output-format json --verbose` interleaves a dispatched subagent's own tool calls into the same
flat event array as the parent (Orchestrator) conversation's — a subagent's activity is not
segregated into a separate stream, and a tool call's mere presence in the array says nothing about
which conversation made it.

Since the original evidence for the trace read the same way both times, and the first instance's
raw JSON was already overwritten by the second live run before this was caught, the original
finding cannot be re-verified directly. Given the structural pattern is identical and now
understood, the original finding is judged, on the balance of evidence, to have most likely been
this same misattribution — the crawler's own Step 0 probe, not an Orchestrator violation.

**Decision:** Record the corrected interpretation here rather than silently editing prior commits
or the record of what was found and why. Commit `de9a2fb` is kept as-is — its value was never
contingent on the original diagnosis being correct. The Orchestrator being forbidden from
independently verifying, diagnosing, or probing after a subagent's capability-failure report is a
sound defensive invariant on its own merits (the subagent's report is the sole source of truth for
acquisition outcomes, structurally, not just because a bug once made that necessary) — it is
retained as a defense-in-depth architectural rule, not as the fix for a confirmed defect. Going
forward, before attributing any tool call in a `--output-format json` trace to the Orchestrator
rather than a dispatched subagent, check: (1) its array index relative to the enclosing `Agent`
tool_use and that `Agent` call's own tool_result — a call strictly between the two belongs to the
subagent; (2) the subagent's own `usage.tool_uses` count in its `Agent` tool_result, which should
match the number of such interleaved calls; (3) whether the subagent's own final report narrates
that exact call in the first person.

**Alternatives considered:**
- Revert or amend commit `de9a2fb` since its triggering diagnosis turned out to be unconfirmed —
  rejected. Git history is not rewritten to erase a since-corrected reasoning trail (this document
  exists specifically to preserve that trail), and the commit's actual content is independently
  correct regardless of why it was first proposed.
- Leave the mis-diagnosis unrecorded now that the "bug" is understood not to have been real —
  rejected. A future contributor re-reading `.superpowers/sdd/progress.md` or this branch's commit
  log deserves the accurate reasoning, not an implied defect that was never confirmed. Process
  correctness is tracked the same way code correctness is.

**Consequences:** No code or architecture files required any change as a result of this
correction — only the reasoning trail (this ADR, and `.superpowers/sdd/progress.md`'s Task 14
section) needed updating. `de9a2fb` remains a valid, retained commit under its corrected
justification.

**Future implications:** Every future module's live-validation work (`claude --plugin-dir`
sessions, per ADR-010) must apply the three-point check above before attributing a trace event to
the Orchestrator versus a dispatched subagent. This is especially load-bearing for any future
finding that would trigger an architecture-violation report to the project owner — a mis-attributed
finding costs real review time and can motivate unnecessary hardening, as it did here (harmlessly,
in this instance, but not guaranteed to be harmless in general).

---

## ADR-013 — Post-freeze change policy: evidence-driven, not idea-driven

**Date:** 2026-07-10

**Context:** Module 1 was just frozen (`v0.1.1`) as the production foundation after an independent
pre-freeze audit. Without an explicit governing policy, later modules risk casually modifying the
frozen foundation because a new idea seems better in the moment, eroding the stability the freeze
was meant to establish — the same failure mode the audit itself warned about (schema drift,
scope creep) but at the level of process, not just code.

**Decision:** From this point forward, changes to the frozen foundation (Module 1's Orchestrator
sequencing, Studio Brain taxonomy, Project Workspace Contract, and the two v0.1.1 hardening
additions) are evidence-driven, not idea-driven. A later module may modify the foundation only if
at least one of the following holds, and the change is recorded as its own ADR:

1. A real project exposes a limitation the foundation actually has (not a hypothetical one).
2. An implemented module cannot be built cleanly on top of the existing foundation as it stands.
3. Maintainability demonstrably decreases as a direct result of working within the current
   foundation.
4. Scalability is demonstrably affected — not merely predicted or theorized.

Every architectural change to the foundation requires its own ADR, following this document's
existing format (context, decision, alternatives considered, consequences, future implications).
Absent a qualifying condition above, **the default decision is to preserve stability** — leave the
foundation as-is, and address the friction within the new module's own scope instead.

**Alternatives considered:** Not applicable — this is a governance directive set by the project
owner, not a technical trade-off with rejected alternatives.

**Consequences:** Every future module (starting with Module 2) must treat the four items in scope
above as load-bearing by default. A design instinct to "improve" something in Module 1 while
building Module 2 is not, by itself, sufficient justification — it must be checked against the four
conditions first, and if none clearly apply, built around instead of changed.

**Future implications:** This is the standing review criterion for every future proposal to touch
the frozen foundation, for as long as Module 1 remains frozen. Revisit this policy itself only if
it demonstrably obstructs legitimate, evidence-backed change — not preemptively.

---

## ADR-012 — Centralize the Project Workspace Contract as its own document

**Date:** 2026-07-10

**Context:** An independent pre-freeze audit (external Staff Engineer perspective, full repository
re-read) found that the exact section-header contract between Thinking Modes — who owns `##
Business Context`, who consumes it, what format it must have — existed only as prose scattered
across 7 independently-edited reference files. Nothing enforced consistency between a producer's
stated output and a consumer's stated expectation beyond matching strings by convention; the audit
predicted this as a real future risk (silent schema drift) once Module 3 adds four more
producers/consumers onto the same shared files. While writing the centralized contract, a genuine
existing inconsistency surfaced: `SKILL.md`'s Sequencing summary lists `## Decision Framework
Scoring` before `## Critical Review Notes`, but the actual worked example and
`critical-reviewer.md`'s own prose order them the other way. Neither file actually asserts a strict
ordering requirement — the dependency graph shows both are independent outputs of the same Level-2
step — so this was a real but harmless inconsistency, documented and resolved in the contract
itself, not fixed by editing either reference file's content.

**Decision:** Create `docs/PROJECT_WORKSPACE_CONTRACT.md` as the canonical, standalone contract for
every `brief.md`/`concept.md` section: owner, consumers, required/optional, expected format,
validation rules. Reference files keep their own restated "Output"/"Consumes"/"Produces" sections
for self-containedness (deliberate, pre-existing redundancy — see the Skills section of the
pre-freeze audit) — the contract document is the arbiter when they'd ever disagree.

**Alternatives considered:**
- Leave the contract implicit, relying on each reference file staying manually in sync with the
  others (rejected — this is the exact status quo the audit flagged as a real future risk).
- Encode the contract as a machine-checked schema (e.g., extend `validate_brain_note.py` to verify
  producer/consumer claims across files) (deferred, not rejected — real value, but a heavier build
  than "implement only these two improvements" scoped for this pass; tracked as future technical
  debt in `PROJECT_STATUS.md`).

**Consequences:** One clarified, previously-undocumented ordering ambiguity. No reference file
content was changed to resolve it — the contract explains the true dependency graph instead.

**Future implications:** Any reference file change that alters what it reads or writes must update
this document in the same change. Module 3's four new thinking modes should extend this contract
with their own sections from the start, not after the fact.

---

## ADR-011 — Lightweight per-folder Brain index instead of a database or search engine

**Date:** 2026-07-10

**Context:** The same pre-freeze audit found the single most significant scalability gap in the
whole system: every Brain read is currently "open the whole tagged folder," verified directly in a
live-plugin trace (`Glob` the folder, then `Read` every file individually). At 8-29 seed notes this
is invisible; the audit predicted it becomes the dominant cost and failure mode once Module 5's
Knowledge Extraction starts adding real notes after every completed project.

**Decision:** Add one `_index.md` per Brain folder that currently has real content
(`principles/`, `inspiration/`, `decision-framework/criteria/`, `decision-framework/project-types/`)
— a lightweight markdown table (id, title, tags, one-line summary, when to use, related notes).
Five reference files (`business-consultant.md`, `discovery.md`, `strategy.md`,
`creative-director.md`, `idea-generation-engine.md`) were edited to read the relevant `_index.md`
first and open full notes only for entries it identifies as relevant, instead of reading the whole
folder. `decision-framework.md` and `critical-reviewer.md` were deliberately left unchanged — their
Brain reads are already targeted single-file lookups by a name already known from prior sections
(project type, criterion list), not a filtered scan, so an index doesn't change their behavior.

**Alternatives considered:**
- A database (SQLite, etc.) or a real search/embedding index (rejected — explicitly ruled out by
  the user: "The architecture should continue using markdown files. No database. No search engine.
  Only lightweight indexes." Also consistent with ADR-002's original reasoning: no dependency, full
  git-diffability, Obsidian stays a viewer not a requirement).
- A generator script that derives `_index.md` from the full notes automatically (deferred, not
  rejected — would prevent index/note drift entirely, but is a heavier build than requested for
  this pass; the hand-maintained index's drift risk is explicitly tracked as new technical debt in
  `PROJECT_STATUS.md` rather than silently accepted).
- Leaving the index purely documentary (not wiring it into the reference files' actual read
  instructions) (rejected — would satisfy the letter of "introduce an indexing layer" while missing
  its explicitly stated purpose, "to avoid reading entire folders as Studio Brain grows"; shipping
  inert scaffolding into a foundation about to be permanently frozen was judged worse than making
  the small, targeted edit to five files' existing Brain-read instructions).

**Consequences:** Five reference files changed their Brain-read *mechanism* (index-first, then
targeted full-note reads) without changing sequencing, responsibilities, or mode boundaries — no
new mode, no new engine, no restructuring. All five re-passed structural validation after the edit.
`design-dna/` and `patterns/` have no `_index.md` yet since they have no content — Idea Generation
Engine still reads `design-dna/` directly, per its own already-documented empty-folder handling.

**Future implications:** Every future Brain category seeded with real content must get its own
`_index.md` in the same format, updated in the same change that adds the content. If a folder's
note count and its index's claimed coverage ever diverge, the index is stale and must be fixed
before it's trusted again — each index file states its own coverage count for exactly this reason.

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
