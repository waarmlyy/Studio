# Architecture Decision Records

Historical memory of the Studio. Every significant decision — architectural, methodological, or a
correction discovered during implementation — gets an entry here, even after it's superseded.
Newest first.

> **Change policy in effect since the Module 1 freeze (ADR-013):** the frozen foundation changes on
> evidence, not on ideas. Before proposing any change to Module 1, check it against the four
> qualifying conditions in ADR-013. If none apply, the default is to leave it alone.

---

## ADR-016 — Module 3's completion criteria do not guarantee an implementation-ready blueprint (problem confirmed; solution not yet designed)

**Date:** 2026-07-15

**Context:** Module 3 (Art Director / UX Architect / Visual Director / Production Planner) shipped
as `v0.3.0` and is treated with the same "frozen, evidence-driven change only" standing ADR-013
originally defined for Module 1, per established project practice since Module 2's own freeze (see
`PROJECT_STATUS.md`, `releases/v0.2.0.md`, `releases/v0.3.0.md`). Module 3's own stated design
intent — `docs/PROJECT_WORKSPACE_CONTRACT.md`'s `## Production Brief` entry and
`releases/v0.3.0.md` both describe Production Planner's output as "the final Module 3 deliverable"
and implementation-ready for a future Module 4 (Frontend Engineer) — is evaluated here against
real-usage evidence suggesting that intent is not currently guaranteed by the module's own
mechanisms.

**Observations (confirmed):**

Real-usage evidence — three independent occurrences, one project owner, real client engagements,
recorded in `PROJECT_STATUS.md` "Real-Usage Feedback (Pending Triage)" § Module 3:

1. 2026-07-15 (first): a simulated Module 4 handoff found a hypothetical Frontend Engineer
   correctly separating true client dependencies (photos, messaging links, logo assets,
   testimonials) from a second category it could not proceed without: proof strip layout (grid vs.
   slider), desktop Hero sizing strategy (`100svh` vs. auto-height), border radius (4px vs. 8px), a
   specific button's brand color (Telegram), section separation strategy, and a sticky CTA's
   visibility rule.
2. 2026-07-15 (second): confirmed again, described more generally — component choice, individual
   UX decisions, some design tokens, and other implementation-critical details left unresolved.
3. 2026-07-15 (third): confirmed a third time, across multiple projects, a different specific set
   each time but the same pattern — CTA behavior, component selection, Hero presentation,
   responsive behavior, navigation behavior, interaction states, section background assignments,
   layout decisions, design-token values.

Direct file observations (verified by reading the current, shipped content, 2026-07-15):

4. `docs/PROJECT_WORKSPACE_CONTRACT.md`'s validation rules for all four Module 3 sections (`##
   Artistic Direction`, `## UX Structure`, `## Visual System`, `## Production Brief`) check only
   citation-presence per bullet and cross-reference-by-name between sections. None checks
   completeness or resolution of the content itself.
5. `skills/studio-orchestrator/references/ux-architect.md`'s and `.../visual-director.md`'s Output
   templates are each a fixed set of 4 prose bullets (`Information architecture / Primary flow(s) /
   Key screens/sections / Structural rationale`; `Color palette / Type scale / Component visual
   language / Spacing`) — each bullet is one summary statement, not an enumerated per-component
   decision log.
6. `skills/studio-orchestrator/references/production-planner.md` is the only one of the four new
   reference files whose Process step explicitly enumerates concrete, named components ("Component
   inventory... e.g. a sticky mobile CTA bar, a proof-strip module, a multi-step quote form").
7. Per `skills/studio-orchestrator/SKILL.md`'s Sequencing, Production Planner runs last of the four
   new modes (step 8 of 8).
8. `production-planner.md`'s Process step 6 requires flagging only client-supplied open
   dependencies (e.g. photography, copywriting) as `Open dependencies`; nothing in its Process or
   Output requires verifying that no internally-owned design decision remains unresolved.
9. `production-planner.md`'s `## Produces` states its output is "the final Module 3 deliverable"
   unconditionally, with no completeness gate attached.
10. `skills/studio-orchestrator/references/critical-reviewer.md` Level 1's 7 self-check questions
    (run after every mode, including Production Planner) ask about information sufficiency,
    unflagged assumptions, dismissed alternatives, business-goal alignment, principle alignment,
    genericness, and whether to ask the client — none is phrased as a check for unresolved
    implementation-critical decisions.
11. `critical-reviewer.md` Level 2 (the system's only deep, multi-angle adversarial review) is
    scoped to run once, at Creative Director's concept-selection point, and — per `SKILL.md`'s own
    Sequencing text — is never re-invoked after Art Director, UX Architect, Visual Director, or
    Production Planner.

**Interpretation (hypothesis, not proven):**

The most likely root cause is the absence of an explicit completion criterion defining what
"implementation-ready" actually means. No rule anywhere in Module 3 — not in any of the four
reference files, not in the contract, not in Critical Reviewer — states that a blueprint cannot be
considered complete while an implementation-critical design decision remains unresolved.

Observations 5-11 appear to be consequences of that single missing criterion rather than
independent causes: categorical (non-exhaustive) Output schemas, Production Planner's compile-only
mandate without a verification responsibility, the contract's form-only validation rules, and
Critical Reviewer's missing question and non-recurring Level 2 are each individually consistent
with "nobody ever specified this must be checked," and no evidence gathered so far requires a
separate, independent explanation for any of them. This is the most economical explanation of the
observations above, not an empirically isolated causal chain — it has not been tested by, for
example, adding the missing criterion and confirming the other gaps close as a result.

Separately: observations 6 and 7 (Production Planner is the only mode with full visibility into the
enumerated component list, and it runs last) are themselves confirmed facts, not interpretation;
the further inference that a completeness check could only be structurally located at or after that
point in the sequence is part of the interpretation above, not an independently observed fact.

**Decision:** This satisfies ADR-013's qualifying condition 1 (a real project — three independent
real projects — exposes a limitation the foundation actually has, confirmed, reproducible, not
hypothetical) and, more weakly, condition 2 (three repeated handoff simulations consistently show a
hypothetical Module 4 cannot proceed cleanly, though Module 4 does not yet exist to confirm this
against a real implementation). Conditions 3 and 4 are not implicated and are not claimed here.

Per that evidence bar, this ADR decides that **Module 3's completion criteria are a confirmed, real
architectural problem worth entering the normal architecture process** — not that a specific fix is
adopted. **This ADR records the existence of the architectural problem, not the correctness of any
particular root-cause hypothesis.** The completion-criteria explanation in "Interpretation" above is
the leading working hypothesis — the one considered most likely given the observations gathered so
far — but it is explicitly not adopted as settled fact by this decision; evaluating, confirming, or
revising it is part of the design-spec phase, not concluded here. Consistent with the project
owner's explicit instruction, this ADR is deliberately solution-agnostic:

- It does **not** decide where a completion check should live (Production Planner, the contract,
  Critical Reviewer, a new mechanism, or some combination).
- It does **not** decide whether UX Architect, Visual Director, and Production Planner's own
  Process/Output content should change, or by how much.
- It does **not** adopt the responsibility split (UX Architect: structural/interaction decisions;
  Visual Director: visual/design-token decisions; Production Planner: verification) the project
  owner separately agreed to as directionally reasonable (`PROJECT_STATUS.md`, 2026-07-15) — that
  remains recorded real-usage-informed direction for a future design spec to evaluate, not an
  architectural decision made by this ADR.

The next step, when separately authorized, is a design spec following the same process Module 3's
own design used: analyze, define scope/responsibilities/inputs/outputs/contracts, produce a
complete spec, stop for review — which is where a specific solution gets chosen, not here.

**Scope of impact (candidate surface area only — nothing here is a committed change):**

- `skills/studio-orchestrator/references/ux-architect.md`, `visual-director.md`,
  `production-planner.md` — Process/Output sections are the most likely candidates for a future
  change, per observations 5-6.
- `docs/PROJECT_WORKSPACE_CONTRACT.md` — the four Module 3 section contracts' validation rules are
  the most likely candidate for a new completeness-related rule, per observation 4.
- `skills/studio-orchestrator/references/critical-reviewer.md` — Level 1's question list and/or
  Level 2's single-invocation scoping are candidates, per observations 10-11.
- `docs/superpowers/specs/2026-07-13-module-3-design.md` (the accepted design spec) would need a
  companion or amendment documenting this addition, per this project's own precedent (ADR-012
  required contract/reference files never drift apart; the same discipline should apply to spec vs.
  shipped behavior).
- Not yet known to be affected: Module 1, Module 2, and the Decision Framework's own mechanism — no
  observation above implicates any of them.

**Alternatives considered:**
- **Wait for more real-usage evidence before opening this to the architecture process.** Rejected —
  three independent confirmations across different real client projects is considered sufficient to
  enter the architecture process, consistent with this project's own established practice for
  triggering ADR-013 review (compare: ADR-008 and ADR-014 were each acted on from a single
  live-validation finding).
- **Treat this as a reference-file wording fix, made ad hoc without a full ADR.** Rejected — the
  pattern is structural (spans four reference files, the contract, and the Quality Layer
  simultaneously, per observations 4-11), not a single sentence's wording; and Module 3 is a frozen
  module under the project's own established governance, which requires evidence-driven change to
  go through an ADR, not an ad hoc edit.

**Consequences:** No code or reference-file changes are made by this ADR. Module 3 (frozen since
`v0.3.0`) remains unchanged until a dedicated design spec is written, reviewed, and approved,
followed by an implementation plan, following the same cycle every prior module used.
`docs/ROADMAP.md` and `docs/PROJECT_STATUS.md`'s "Completed Modules"/"Current Version" sections are
intentionally left untouched by this ADR; `PROJECT_STATUS.md`'s existing Real-Usage Feedback entry
(already recorded) is the evidentiary basis referenced here, not re-written by this ADR.

**Future implications:** Any future design spec addressing this problem should treat the
interpretation above as a working hypothesis to validate or revise, not a settled fact — if the
design spec process itself invalidates the completion-criteria hypothesis (e.g. finds a different,
more specific mechanism actually explains the pattern), that should be recorded as a correction to
this ADR's reasoning, not silently overridden, per this project's own established practice of
correcting rather than rewriting the record (see ADR-014's own self-correction as precedent). The
three recorded real-usage observations remain the evidentiary anchor for whatever solution is
eventually designed — a future spec should be checked against all three, not just the most detailed
(first) one.

---

## ADR-015 — Client project artifacts move out of the plugin repository; the Studio becomes a reusable engine, not a permanent workspace

**Date:** 2026-07-13

**Context:** The project owner's original intent was never for `project-workspace/` to be the
permanent home of client work — the vision is a fixed engine directory (Studio Brain, skills,
agents, templates) reused across many independent client project directories (e.g. `~/AIStudio/`
as the engine, `~/Clients/<name>/` per engagement), the same way any other CLI-driven tool
separates its own installation from the user's project files. Opening this repository directly to
run a Website Audit against a real competitor surfaced the mismatch directly: Stage 1 of
`website-audit` bootstraps `${CLAUDE_PLUGIN_ROOT}/project-workspace/<slug>/` unconditionally, so
any audit run — regardless of what the user is actually working on — writes into the plugin's own
repository.

This was not an oversight. ADR-008 (2026-07-10) prefixed every Studio Brain and
`project-workspace/` reference with `${CLAUDE_PLUGIN_ROOT}` for a concrete, evidence-backed
reason: live-plugin testing at the time showed that a **bare** relative path written inside
skill/reference content resolved against the individual skill's own subdirectory
(`skills/studio-orchestrator/`), not the plugin root — silently substituting the wrong files
instead of erroring. `${CLAUDE_PLUGIN_ROOT}` was the only tested, reliable fix available at the
time, and it was applied uniformly to both Brain paths (correctly, permanently) and
project-workspace paths (correctly *for the bug being fixed*, but as a side effect it also pinned
every client artifact to the plugin's own directory — a consequence ADR-008 was not evaluating).
At the time, nothing had tested whether an alternative anchor (`${CLAUDE_PROJECT_DIR}`, or bare
paths from a genuinely separate cwd) would have worked instead, and this project's own
live-validation discipline (ADR-010) makes "would probably have worked" an insufficient basis for
a decision — so uniform `${CLAUDE_PLUGIN_ROOT}` prefixing was the correct, conservative call given
what was known at the time.

**New evidence (2026-07-13 empirical spike):** Per this project's standing live-validation
requirement (ADR-010), a real `claude --plugin-dir /Users/mac/claude_work/studio` session was
launched non-interactively (`--print --output-format stream-json`) from a genuinely separate,
unrelated directory (`/Users/mac/claude_work/spike-client-test/` — no `.git`, no `.mcp.json`,
never nested under the plugin repo), and the raw tool-call trace — not the model's self-report —
was inspected directly. Confirmed facts:

1. **`--plugin-dir` and cwd are independent.** The session's `system init` event reported
   `"cwd": "/Users/mac/claude_work/spike-client-test"` — the plugin loaded without requiring cwd to
   be its own repository.
2. **Both plugin skills register regardless of cwd.** `ai-design-studio:studio-orchestrator` and
   `ai-design-studio:website-audit` both appeared in `slash_commands`, launched from the unrelated
   client directory.
3. **The plugin's bundled MCP server registers independently of a same-named global server.** Both
   `plugin:ai-design-studio:chrome-devtools` and the machine's separately-configured global
   `chrome-devtools` (confirmed present in `~/.claude.json`) appeared as two distinct entries in
   `mcp_servers`, neither suppressing the other; `ToolSearch` surfaced the full 29-tool set for each
   namespace.
4. **`${CLAUDE_PLUGIN_ROOT}` is not a universal runtime substitution — it resolves specifically
   within skill/reference content the model reads, not arbitrary tool-call arguments typed
   elsewhere.** A `Read` call given the literal, unresolved string
   `${CLAUDE_PLUGIN_ROOT}/studio-brain/manifesto.md` failed (`File does not exist`); when the model
   instead read the real `references/scope-and-context.md` (which contains the same token) and
   reasoned about it in context, it correctly resolved the token itself when constructing a
   subsequent command.
5. **Bare relative paths used in Write/Bash resolve against the session's cwd, not the plugin.** A
   test file written via a relative filename, and another via Bash `echo > file`, both landed under
   `/Users/mac/claude_work/spike-client-test/`, confirmed via `realpath`.
6. **Running the real, unmodified `website-audit` skill's Stage 1 from the separate client
   directory still wrote into the plugin repository.** The model invoked the actual
   `Skill: ai-design-studio:website-audit`, read the actual `references/scope-and-context.md`, and
   created `/Users/mac/claude_work/studio/project-workspace/spike-test/audits/<audit-id>/` — inside
   the plugin, not the client cwd — solely because that is what the current, unmodified code
   instructs it to do. This is the decisive finding: **the current behavior is a direct, deliberate
   consequence of ADR-008's path convention, not a platform limitation.** The platform-level
   primitives the intended workflow needs (independent cwd, skill/MCP registration, cwd-anchored
   relative writes) all work today; only this repository's own path convention prevents client
   artifacts from landing where the user wants them.

Two facts remain open (see Open Questions) and were deliberately not treated as blocking this
decision, per the project owner's instruction: whether the plugin-namespaced `chrome-devtools` MCP
tools (the ones `website-audit-crawler` is actually scoped to) function correctly when *invoked*,
not just when listed; and whether `${CLAUDE_PROJECT_DIR}` resolves correctly when substituted
inside real skill/reference content pointed at a client directory with no `.git` marker.

**Decision:** This satisfies ADR-013's qualifying conditions for changing the frozen foundation:
condition 1 (the project owner's actual intended usage pattern exposes a limitation the foundation
genuinely has — confirmed live, not hypothetical) and condition 4 (scalability — "hundreds of
client projects" permanently inside the engine repository is the exact outcome the project owner
flagged as untenable). Adopt a new responsibility split, effective as the target architecture for a
future implementation pass (not implemented by this ADR):

- **`AIStudio` (the plugin repository)** owns the engine only: `skills/`, `agents/`,
  `studio-brain/` (principles, decision framework, design DNA, inspiration, templates), and any
  future shared engine content. It is loaded once per session via `--plugin-dir` (or, per the
  already-filed "Plugin Installation & Developer Quickstart" backlog item, a future stable install
  mechanism) and is never the write target for engagement-specific output.
- **Client Project (an independent directory, e.g. `~/Clients/<name>/`)** owns everything specific
  to one engagement: `brief.md`, `concept.md`, website-audit `report.md` and its `acquisition/`
  bundle, and — once Modules 3/4 exist — generated frontend code and production assets. This
  directory is the session's cwd; it needs no plugin content of its own and is never written into
  by the plugin's own repository.

This reverses the project-workspace half of ADR-008 specifically — Brain-path anchoring to
`${CLAUDE_PLUGIN_ROOT}` is unaffected and remains correct, since Studio Brain is engine content,
not client content, under this same split. The exact mechanism (which convention replaces
`${CLAUDE_PLUGIN_ROOT}/project-workspace/...` in skill/reference content) is an implementation
decision for a future plan, not fixed by this ADR — candidates include `${CLAUDE_PROJECT_DIR}`-
anchored paths or bare cwd-relative paths, chosen against the open implementation questions below
and validated live per ADR-010 before being trusted.

**Scope of impact — every module, contract, validator, and workflow touching this convention:**

- **Module 1 (frozen, `studio-orchestrator`)** — `SKILL.md` and 6 of 7 reference files
  (`business-consultant.md`, `discovery.md`, `strategy.md`, `creative-director.md`,
  `decision-framework.md`, `idea-generation-engine.md`) reference
  `${CLAUDE_PLUGIN_ROOT}/project-workspace/` for `brief.md`/`concept.md`. This is a direct, in-scope
  change to the frozen foundation.
- **Module 2 (`website-audit`)** — `SKILL.md`, `references/scope-and-context.md` (creates
  `${CLAUDE_PLUGIN_ROOT}/project-workspace/<slug>/audits/<audit-id>/`), `references/report-
  assembly.md` (writes `report.md` there). The two acquisition subagents
  (`agents/website-audit-crawler.md`, `agents/competitor-research.md`) are **not** directly
  affected — they receive the audit root as an already-resolved path from the Orchestrator's
  dispatch instructions rather than hardcoding it themselves.
- **`docs/PROJECT_WORKSPACE_CONTRACT.md`** — the canonical contract's File-Level Rules
  (`brief.md`/`concept.md`/`report.md`) currently describe engagement files without stating an
  anchor explicitly; needs the new anchor stated once chosen (ADR-012's standing rule: contract and
  reference files must never drift apart).
- **`docs/ARCHITECTURE.md`** — the "All Brain and project-workspace paths... prefixed with
  `${CLAUDE_PLUGIN_ROOT}`" statement (lines 60-63) becomes half-true and needs updating to describe
  the split.
- **Validators** — `scripts/validate_website_audit.py` and `scripts/validate_brain_note.py` both
  take target paths as CLI arguments rather than hardcoding `${CLAUDE_PLUGIN_ROOT}` internally —
  **not structurally affected**; only help text/examples mentioning `project-workspace/<slug>/...`
  are cosmetic.
- **Existing worked example** — `project-workspace/acme-plumbing/` (Module 1's canonical example,
  named directly in `PROJECT_WORKSPACE_CONTRACT.md` and `ARCHITECTURE.md`) lives inside the plugin
  repo under the old convention; needs an explicit migration decision (keep as a frozen historical
  fixture vs. relocate) rather than silent drift.
- **Live-validation workflow (ADR-010)** — every future "dry run" must launch from a genuinely
  separate client directory, not from inside the plugin repo, to actually exercise the new
  convention; the Task-14-style validation pattern used for Module 2 needs updating accordingly.
- **Not affected:** Studio Brain's own `${CLAUDE_PLUGIN_ROOT}`-anchored reads (ADR-008's other half,
  still correct), the Decision Framework's intentionally-bare citation path inside `## Decision
  Framework Scoring`'s literal output template (already a documented exception in ADR-008), the
  acquisition procedure's schema itself, `.mcp.json`.

**Alternatives considered:**
- **Keep client work inside the plugin repository, document it as a known constraint.** Rejected by
  the project owner — directly contradicts the intended reusable-engine vision; "hundreds of client
  projects" living inside the engine repo is the exact outcome this decision is meant to prevent.
- **Two separate `--plugin-dir` invocations (one for the engine, one for a per-client
  "sub-plugin") instead of a path-convention change.** Not evaluated in depth — no evidence
  gathered either way; noted here only because it surfaced during discussion, not as a
  recommendation. A future plan should confirm the simpler path-convention change is preferable
  before considering this.

**Migration risks and open questions:**
- **Risk:** reversing part of a frozen-foundation decision (ADR-008) touches every reference file
  Module 1 shipped with, in a component stable and validated since v0.1.1 — regression risk is
  real, not hypothetical, and must go through the same live-validation rigor (ADR-010) that caught
  the original bug.
- **Risk:** the `acme-plumbing` migration question (migrate vs. leave as a frozen fixture) needs an
  explicit call — silently leaving it in place while all new engagements go elsewhere creates two
  conventions coexisting undocumented.
- **Open question (non-blocking per project owner's instruction):** does the plugin-namespaced
  `mcp__plugin_ai-design-studio_chrome-devtools__*` tool set actually function when *called* (not
  just listed) from a session whose cwd is a separate client directory? The spike confirmed the
  generic, non-namespaced instance works; the namespaced instance — the one
  `website-audit-crawler` is actually scoped to — was not exercised.
- **Open question (non-blocking):** does `${CLAUDE_PROJECT_DIR}` resolve correctly when substituted
  inside real skill/reference `.md` content, pointed at a client directory with no `.git` marker?
  The spike only confirmed it is empty as a literal Bash environment variable, which tests the
  wrong channel — the documented mechanism is a content-substitution token, not an exported env
  var.
- **Open question:** should the new anchor be `${CLAUDE_PROJECT_DIR}` (if the question above
  resolves favorably) or bare cwd-relative paths (already confirmed to work for Write/Bash in the
  spike, but not yet tested from inside real skill/reference content the way ADR-008's original bug
  was found)?

**Confirmed facts vs. assumptions still requiring validation:**

*Confirmed (2026-07-13 spike, raw trace, not self-report):* `--plugin-dir` is cwd-independent; both
plugin skills register from a separate cwd; the plugin's bundled MCP server registers independently
of a same-named global server (no suppression observed in this scenario); bare relative Write/Bash
paths resolve to session cwd; the current unmodified `website-audit` Stage 1 writes into the plugin
repository when run from a separate cwd — i.e., today's behavior is confirmed to be an
implementation choice, reproduced live, not inferred.

*Assumptions still requiring validation before implementation:* that the plugin-namespaced
acquisition MCP tools work when actually invoked (not just discoverable) from a separate cwd; that
`${CLAUDE_PROJECT_DIR}` resolves correctly inside real skill/reference content against a client
directory with no `.git`; that the "no MCP suppression" result generalizes beyond this one
machine/config — `PROJECT_STATUS.md`'s existing Known Limitation describes a suppression scenario
this spike did not reproduce, likely because that collision was specifically between the plugin's
server and the *studio repo's own project-level* `.mcp.json` (a self-collision unique to running the
plugin from within its own repo) rather than the global-config collision tested here; this
distinction is inferred, not independently re-confirmed side-by-side.

**Consequences:** No code changes yet — this ADR records the decision and its evidentiary basis
only, per the project owner's explicit instruction. Module 1 (frozen since v0.1.1) and Module 2
(frozen since v0.2.0) both remain unchanged until a dedicated implementation plan is written and
goes through the same spec → plan → implementation → live-validation cycle every prior module used.
`docs/ROADMAP.md` and `docs/PROJECT_STATUS.md` are intentionally left untouched by this ADR and
should be updated when that plan is approved to start, not before.

**Future implications:** This is now the target architecture for all future modules, superseding
project-workspace's half of ADR-008. Module 3 onward should be designed against the Engine/Client
Project split from the start rather than inheriting the old convention. Before implementation
begins: resolve the two open implementation questions above (ideally via a second small, targeted
spike, the same way ADR-008 itself was only trusted once empirically validated), decide the
`acme-plumbing` migration question explicitly, and update `PROJECT_WORKSPACE_CONTRACT.md`/
`ARCHITECTURE.md` in the same change that touches the reference files, per ADR-012's standing rule.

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
