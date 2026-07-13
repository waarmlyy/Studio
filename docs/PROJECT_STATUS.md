# AI Design Studio — Project Status

Canonical live dashboard. Updated automatically after every completed module — do not let this
drift from reality.

**Last updated:** 2026-07-12 (Module 2 merged and frozen)

## Current Version

`v0.2.0` — "Website Audit (Module 2)". `v0.1.1` was Module 1's frozen production foundation;
`v0.2.0` adds Module 2 (two acquisition subagents, a 4-stage reasoning skill, the `report.md`
contract) on top of it, unchanged. See [`releases/v0.2.0.md`](releases/v0.2.0.md) (and
[`releases/v0.1.1.md`](releases/v0.1.1.md) for Module 1's freeze).

## Change Policy (in effect since the freeze)

The frozen foundation (Module 1's Orchestrator sequencing, Studio Brain taxonomy, Project Workspace
Contract, and the two v0.1.1 hardening additions) changes on evidence, not on ideas. A later module
may modify it only if a real project exposes a limitation, an implemented module cannot be built
cleanly on it, maintainability demonstrably decreases, or scalability is demonstrably affected —
and the change must be recorded as its own ADR. Default: preserve stability. See
[`DECISIONS.md`](DECISIONS.md) ADR-013.

## Overall Progress

2 of 5 planned modules complete (40%). See [`ROADMAP.md`](ROADMAP.md) for the full sequence.

## Completed Modules

- **Module 1 — Studio Orchestrator MVP** (v0.1.1, frozen). Business Consultant → Discovery →
  Strategy → Creative Director thinking modes, Quality Layer (Critical Reviewer L1+L2,
  Anti-Template check), Idea Generation Engine, Decision Framework. Read-only against Studio Brain.
  Hardened post-audit with a Brain index and a centralized Project Workspace Contract before
  freezing. No future module may silently change Module 1 behavior without updating this file,
  `CHANGELOG.md`, `DECISIONS.md`, and `ARCHITECTURE.md`.
- **Module 2 — Website Audit** (v0.2.0, merged [PR #1](https://github.com/waarmlyy/Studio/pull/1)).
  Two acquisition subagents (`website-audit-crawler`, `competitor-research`) — the system's first
  subagents — feeding a 4-stage reasoning skill (`skills/website-audit/`) that produces a
  prioritized, evidence-cited `report.md`. First MCP integration (bundled `chrome-devtools`, behind
  a documented, swappable Browser Acquisition Capability abstraction). Zero changes to Module 1.
  Built via subagent-driven development, an independent whole-branch review, 8 rounds of real
  live-plugin validation that found and closed two genuine architecture gaps, and a second
  independent PR review after merge-readiness. See [`DECISIONS.md`](DECISIONS.md) ADR-014 and
  [`releases/v0.2.0.md`](releases/v0.2.0.md) for the full account.

## Modules In Progress

None.

## Planned Modules

- **Module 3 — Art Director / UX Architect / Visual Director / Production Planner.** Blocked on:
  manual Design DNA seeding (real prerequisite, not automatic). **Not yet approved to start** —
  awaiting explicit user go-ahead (see "Next Recommended Step" below).
- **Module 4 — Frontend Engineer + QA Subagents.** Blocked on: Module 3.
- **Module 5 — Studio Brain Learning Loop.** Blocked on: ≥1 real completed project via Modules 1-4.

Full detail (objective, dependencies, completion criteria, scope, architectural impact) for each:
[`ROADMAP.md`](ROADMAP.md).

## Current Architecture

One Orchestrator skill (`skills/studio-orchestrator/SKILL.md`) sequences thinking modes in a
single shared-context conversation — no subagents in Module 1 by design. Brain reads are
index-first (see Studio Brain Status below). The contract between Thinking Modes is now an
explicit document, not an implicit convention — see
[`PROJECT_WORKSPACE_CONTRACT.md`](PROJECT_WORKSPACE_CONTRACT.md), which now also owns `report.md`'s
contract (Module 2). Module 2 adds a second skill (`skills/website-audit/`) and the system's first
subagents, behind an explicit acquisition/reasoning boundary — see `ARCHITECTURE.md`'s "Core
mechanisms" for the pattern every future subagent-adding module should follow. Full detail:
[`ARCHITECTURE.md`](ARCHITECTURE.md). Frozen target design: architecture spec + Brain spec (see
`docs/superpowers/specs/`).

## Studio Brain Status

Read-only in Module 1 (no write/promotion path until Module 5). Content:

| Category | Count | Status | Index |
|---|---|---|---|
| Manifesto | 1 (singleton) | approved | n/a (singleton, read in full every session) |
| Principles | 8 | approved | `principles/_index.md` |
| Decision Framework Criteria | 7 | approved | `decision-framework/criteria/_index.md` |
| Decision Framework Project Types | 3 (local-service, saas, creative-agency) | approved | `decision-framework/project-types/_index.md` |
| Inspiration Reference notes | 2 (Linear.app, Pentagram) | approved | `inspiration/_index.md` |
| Design DNA | 0 | empty by design — Module 3 prerequisite | none yet — add one when this folder gets real content |
| Note-type templates | 8 | experimental (correct default for blank skeletons) | n/a |

Indexes are hand-maintained markdown tables (id/title/tags/summary/when-to-use/related) — no
generator script, no database, no search engine. Five reference files read a folder's `_index.md`
first and open full notes only for relevant entries, instead of scanning the whole folder. See
`ARCHITECTURE.md` and `DECISIONS.md` ADR-011.

## Implemented Skills

- `studio-orchestrator` — Module 1. 1 `SKILL.md` + 7 reference files.
- `website-audit` — Module 2. 1 `SKILL.md` + 4 stage reference files.

## Implemented Thinking Modes

Business Consultant, Discovery, Strategy, Creative Director (4 of 8 in the full architecture — Art
Director, UX Architect, Visual Director, Production Planner are Module 3). Website Audit's 4 stages
(Scope & Context, Evidence Review, Synthesis & Recommendations, Report Assembly) are a separate
reasoning pipeline, not additional thinking modes in the Orchestrator's sequence.

## Implemented Subagents

Two, both Module 2, both acquisition-only (never interpret evidence):
- `website-audit-crawler` — target site acquisition.
- `competitor-research` — one explicit, user-supplied competitor URL per invocation; never
  discovers competitors on its own.

Module 1's architecture has zero subagents by design (ADR-001) — these are the first in the
system, and the pattern they established (observation-only subagent + absolute fail-fast
Degradation Rules, see `ARCHITECTURE.md`) is now the template for any future subagent.

## Implemented MCP Integrations

One: `chrome-devtools` (bundled via `.mcp.json`), used exclusively by the two Module 2 acquisition
subagents. Scoped narrowly behind the Browser Acquisition Capability abstraction (design spec
§3.3) — the reasoning layer and Orchestrator dispatch logic never reference the backend name.
Figma MCP and 21st.dev/Magic MCP remain planned for Module 3/4, invoked when useful, never a hard
dependency.

## Implemented Validators

- `scripts/validate_brain_note.py` — structural validator (frontmatter keys + required body
  sections) for every Brain note and skill reference file. Does **not** yet check tag-mirroring
  (Brain spec §3) or index-coverage drift (both tracked in Technical Debt below).
- `scripts/validate_website_audit.py` — Module 2. Structural validator for an acquisition bundle
  (`meta.json` schema, required/flagged-unavailable files, at least one viewport captured) and
  `report.md` (required sections, `OBS-###` uniqueness, `Source:` path existence, competitor
  cross-references, priority-heading presence, `Based on:`/`Confidence:` per finding).

## Implemented Learning Systems

None. The Knowledge Extraction subagent + `brain-review` promotion workflow (Module 5) is the
learning loop; nothing writes to the Brain yet.

## Current Design Pipeline

```
Business Consultant → Discovery → Strategy → Creative Director
                                                 ├─ Idea Generation Engine
                                                 └─ evaluation → Critical Reviewer L2 → Decision Framework
```
Ends after concept selection. Art Director onward (production-ready output) is Module 3+.

## Current Website Audit Pipeline

A separate, parallel skill — not part of the Orchestrator's sequence above, and not gated by it:

```
Scope & Context → Acquisition (website-audit-crawler [+ competitor-research per competitor])
                → Evidence Review → Synthesis & Recommendations → Report Assembly
```
Acquisition is mechanical dispatch (owned by the Orchestrator, not a reasoning stage). Ends at a
written `report.md`; no finding is auto-promoted into Studio Brain (that path is Module 5).

## Known Limitations

- Module 1's Orchestrator still runs every thinking mode in the same shared conversation thread —
  no subagents there, by design (ADR-001, unaffected by Module 2 adding subagents elsewhere).
- A full green-path live run of Module 2's Live-URL acquisition path (real `chrome-devtools`
  evidence against a real remote site, not the local test fixture or the image-first path) has not
  been exercised — this development machine's MCP server name collision (below) makes that path
  correctly fail fast instead. The image-first path was independently verified fully green, live.
  Worth a real run on an unaffected machine before Module 4 depends on this acquisition pattern
  further.
- `studio-brain/design-dna/` is empty — Creative Director/Idea Generation Engine handle this
  gracefully (verified live), but Module 3 cannot start producing real artistic direction until
  it's manually seeded.
- Studio Brain cannot grow from real project experience yet (read-only until Module 5).
- Only 3 Decision Framework project types exist (local-service, saas, creative-agency) — the list
  is meant to grow (architecture spec §7) but currently covers a narrow slice of real client types
  (e.g., no e-commerce or enterprise profile yet).
- No mid-mode interruption/resume handling — the Orchestrator can resume *between* modes (a
  section is either present in `brief.md`/`concept.md` or it isn't), but there is no mechanism to
  recover an in-progress interview (e.g. Business Consultant's question 3 of 6) if the session ends
  before that mode's section is written.
- No real interactive human-in-the-loop run has been done end to end — both live-plugin validations
  (v0.1.0, v0.1.1) proved the plugin discovery/dispatch/path-resolution mechanism genuinely works,
  but both used an instruction to answer the interview questions autonomously rather than a real
  multi-turn human conversation. The mechanical pipeline is proven; the interactive interview UX
  with a real client is not yet.
- **Plugin-bundled MCP server name collision with manually-configured servers of the same name**
  (discovered and resolved on the `module-2-website-audit` feature branch during Module 2
  development, prior to merge — recorded here as a standing environment condition, not an open
  Module 2 defect). Claude Code deduplicates MCP servers by name across sources (user/global,
  project, plugin) and
  silently suppresses a plugin-bundled server when a manually-configured server of the identical
  name exists anywhere in the resolving user's config — confirmed via `--debug mcp` on Module 2's
  `chrome-devtools` server during Task 14 live validation: `Suppressing plugin MCP server
  "plugin:ai-design-studio:chrome-devtools": duplicates manually-configured "chrome-devtools"`.
  `--strict-mcp-config` does not avoid this — the suppression happens before source filtering. This
  is an environment-specific condition (a given machine's own global `~/.claude.json` happening to
  already define a same-named server), not a defect in this plugin's own `.mcp.json`, and is not
  fixable from within the plugin's repo — a plugin author has no way to namespace around a
  collision with an as-yet-unknown user's pre-existing manual config. On an affected machine, the
  plugin's own bundled server never registers, so any agent scoped to
  `mcp__plugin_ai-design-studio_chrome-devtools__*` tools has zero matching tools available; per
  Module 2's Degradation Rules (`agents/references/acquisition-procedure.md`) the correct behavior
  is to fail fast with a clear error, not substitute an alternative implementation.

## Technical Debt

Priority order, re-evaluated during the pre-freeze audit (2026-07-10):

**High**
- `scripts/validate_brain_note.py` does not check Brain spec §3's tag-mirroring rule. This exact
  gap caused four real defects during Module 1 (see [`DECISIONS.md`](DECISIONS.md) ADR-004), all
  caught by manual/ad hoc review instead of the validator. Module 2 did not seed any Brain content
  (read-only by design, design spec §5), so this gap is still latent, not yet re-triggered — should
  be added before any future module (Module 5's Knowledge Extraction, most directly) seeds more.
- No CI/automated regression check for the `${CLAUDE_PLUGIN_ROOT}` path convention. Already caused
  one Critical-severity bug (ADR-008); nothing prevents a future reference file from reintroducing
  a bare path.
- Studio Brain `_index.md` files are hand-maintained, not generated — they can silently drift from
  the full notes they summarize (a note added, removed, or retagged without updating its folder's
  index). Each index states its own coverage count specifically so drift is at least detectable by
  inspection; no automated check exists yet. A generator script or a validator extension that
  checks index/folder agreement was considered during the pre-freeze audit and deliberately
  deferred as a heavier build than the requested scope — tracked here, not silently accepted.

**Medium**
- `skills/website-audit/SKILL.md` has one `agents/references/acquisition-procedure.md` citation
  (in the image-first copy-step instruction) without the `${CLAUDE_PLUGIN_ROOT}` prefix that the
  Module 2 implementation plan's Global Constraint #17 technically requires. Consistent with actual
  precedent in Module 1's own frozen `SKILL.md` (inline `docs/...` citations are also unprefixed
  there), but it's still the exact bug class ADR-008 fixed once already — found in the second
  independent PR review, not acted on pre-merge since it deviates from written policy but matches
  real precedent; worth a decision (prefix it, or amend Global Constraint #17's wording) before
  Module 3 adds more cross-file citations of this shape.
- `agents/website-audit-crawler.md` and `agents/competitor-research.md`'s `## Constraints`
  sections restate the same safety-critical invariants (no `Bash`, write-zero-files-on-failure, no
  backend substitution) near-verbatim rather than referencing one shared source (the invariants are
  also stated once in `agents/references/acquisition-procedure.md`'s Degradation Rules). Defensible
  belt-and-suspenders duplication, but a future edit to these rules must be mirrored across all
  three locations by hand — found in the second independent PR review.
- Decision Framework's `weights:` keys (in Project Type Profile frontmatter) must exactly match a
  Criterion Definition's `id` minus the `C-` prefix — an unenforced string convention. A typo or a
  new criterion added without a matching weights key silently fails to score, with no error.
- Structured relationship frontmatter fields (`related`, `related_principles`, `related_dna`) are
  inconsistently populated — some principles cross-link each other, but both Inspiration notes ship
  with empty `related_principles`/`related_dna` despite their body prose containing real wikilinks
  to specific principles. Machine traversal of relationships (vs. reading prose or using Obsidian's
  UI) is weaker than it should be as a result.
- No mid-mode interruption/resume handling (see Known Limitations above).
- **Plugin Installation & Developer Quickstart is undocumented.** Confirmed during a 2026-07-13
  architecture Q&A: opening this repo as an ordinary working directory registers no plugin skills
  at all — `claude --plugin-dir <repo>` (or an equivalent plugin install) is not a dev-only test
  harness, it is the actual current end-user workflow (`DECISIONS.md` ADR-010 describes it as "the
  same mechanism a real installed plugin uses"), and that fact is nowhere written down. Supersedes
  and folds in the two narrower items previously tracked here separately (no documented
  live-testing procedure; no repository `README.md`). Scope for a future pass:
  1. Top-level `README.md` with a Quick Start.
  2. The `claude --plugin-dir <repo>` workflow documented step by step — the methodology that
     caught ADR-008's bug currently exists only in `DECISIONS.md` prose and conversation history,
     not as a runnable doc future module authors (or a new user) can follow themselves.
  3. Prerequisites: MCP server setup (`chrome-devtools` via `.mcp.json`), how plugin
     loading/discovery actually works, and the validation workflow (`scripts/validate_*.py`).
  4. Optional future support for a stable `claude plugin install`-style mechanism, if/when Claude
     Code ships one — not assumed or designed around today.
  Not scheduled against a specific module; cross-cutting DX/documentation work, not a Roadmap
  module.

**Low**
- ID-scheme is intentionally non-uniform across note types per Brain spec §4 (Principle/Design
  DNA/Criterion get short IDs, others use wikilink-by-title) — documented, not accidental, but real
  onboarding friction for a new contributor.
- No collision detection or listing mechanism for `client-slug` (`ls project-workspace/` is the
  only way to enumerate active engagements) — minor at today's single-user scale.

## Real-Usage Feedback (Pending Triage)

Observations from real usage of the Studio, recorded here — not implemented — while the project
owner collects feedback from several more real engagements/audits before deciding, item by item,
whether each one is a contained refinement (report-format or reference-file prompt wording) or a
real architectural change needing its own ADR/spec. Consistent with ADR-013's evidence-driven
change policy: recorded now on the evidence of real usage, actioned only once there's enough of it
to triage confidently. **No implementation or planning has begun on any item below.**

### Module 2 — Website Audit

- **2026-07-13 — Audience shift: business owner first, technical detail in support.** After a real
  end-to-end run, `report.md` was found to read primarily developer-first. Wanted: valuable to a
  business owner first, with technical detail supporting (not leading) each conclusion. Likely
  touches `report-assembly.md` (Stage 4) and possibly the `## Recommendations` format in
  `PROJECT_WORKSPACE_CONTRACT.md`.
- **2026-07-13 — Recommendations should lead harder with business impact.** Example phrasing given:
  "This issue can reduce conversions," "This weakens trust," "This creates legal risk" — stated
  *before* the technical cause, not after. `## Recommendations` already has `User impact:`/
  `Business impact:` fields (`PROJECT_WORKSPACE_CONTRACT.md`), but they currently follow `What's
  wrong:`/`Why:` — this feedback is about field *ordering*, not just field presence.
- **2026-07-13 — A short executive dashboard at the top of the report.** Proposed: overall website
  score, per-axis scores (UX, Trust, Conversion, SEO, Performance, Accessibility), and a Top 5
  priorities list. No scoring/summary mechanism like this exists today — the 19 audit dimensions
  (design spec §1) are observed and reasoned about narratively, not scored numerically. This one
  looks architectural, not cosmetic: it would need a real scoring rubric and a defined way axis
  scores derive from `OBS-###`/`## Recommendations`, not just a new report section.
- **2026-07-13 — A "Quick Wins" section** — highest-impact, lowest-effort improvements, surfaced
  separately from the Critical/High/Medium/Low structure. `## Recommendations` has no effort/impact-
  ratio axis today, only `Confidence` and priority — this would need either a new per-finding field
  or a Stage 4 synthesis step that selects a subset by cross-referencing impact against implied
  effort.

### Module 1 — Studio Orchestrator

- **2026-07-13 — An "MVP Discovery Mode," auto-detected when the user has stated they lack
  additional business information.** Real usage: the project owner told the Studio up front they
  were building an MVP proposal for a potential client with no further business information
  available. Business Consultant today runs the same fixed interview regardless (Session Start +
  Sequencing, `SKILL.md`) — no conditional branching exists in Module 1 by design (ADR-005 assumed
  strictly sequential, fixed steps, not situational mode-switching). Wanted, when this situation is
  detected: significantly fewer questions; maximize the value of information already given; clearly
  separate confirmed facts from assumptions; never re-ask for information the user already flagged
  as unavailable; still produce the best possible concept, with explicit uncertainty where
  warranted. This looks like the more architectural of the two items here — it implies a mode-
  selection mechanism Module 1 doesn't have today, not just a wording change to one reference file.
- **2026-07-13 — Assumptions became stronger than the evidence justified; prefer explicit
  uncertainty over inferred customer behavior when evidence is insufficient.** Partial existing
  hook: `## Discovery Findings` already has an "Open assumptions (unanswered or uncertain items)"
  field, and its validation rule already states an unconfirmed answer "must be recorded under
  'Open assumptions,' not invented as a confident-sounding answer" (`PROJECT_WORKSPACE_CONTRACT.md`)
  — this feedback suggests that rule isn't being followed reliably in practice, and/or needs to
  extend beyond `## Discovery Findings` to later sections (`## Strategic Positioning`, `##
  Concept Candidates`) that can also assert confident-sounding claims with no evidence trail.
  Worth noting for future triage: Module 2 already has a per-finding `Confidence: High/Medium/Low`
  tagging pattern (`## Recommendations`, `PROJECT_WORKSPACE_CONTRACT.md`) that Module 1 has no
  equivalent of — one candidate resolution is porting that pattern rather than inventing a new one.

## Open Questions

Carried forward from architecture spec §14, plus two real ones Module 2 surfaced:

- Should thinking modes ever run in parallel instead of strictly sequential?
- Is 5-8 the right Idea Generation Engine batch size, and how "unreasonable" should the provocative
  seeds get?
- What additional Decision Framework project types are needed as real client work accumulates?
- Is removing a subagent's `Bash` grant (Module 2's fix for two real self-substitution incidents,
  see ADR-014) the right general policy for every future subagent, or does some future subagent
  have a legitimate need for it that Module 2's acquisition subagents didn't? Decide per-subagent
  against the actual need, not by copying Module 2's grant list by default.
- For image-first-style inputs, should the Orchestrator always pre-resolve ambiguous mappings
  (Module 2's answer, since a dispatched subagent can't ask the user mid-run), or could a future
  subagent-driven module benefit from a real ask-mid-dispatch mechanism? No such mechanism exists
  today.

## Architectural Risks

- **Brain retrieval at scale.** The index (this freeze's hardening) buys real headroom over "read
  the whole folder," but it is not itself infinitely scalable — a hand-maintained table with
  thousands of rows has its own limits, and nothing automatically keeps it in sync with the notes
  it summarizes. Revisit before Module 5's Knowledge Extraction starts adding real notes at volume.
- **Module 4's subagent-Orchestrator reintegration is undesigned.** Frontend Engineer (Module 4) is
  a subagent by roadmap design — isolated context, single final answer — which is exactly the
  failure mode architecture §3 says motivated the whole "one Orchestrator, not 8 agents" decision
  in the first place. No protocol exists yet for how a subagent's output gets critiqued by the same
  continuous, self-questioning conversation the rest of the system depends on. Module 2's
  acquisition/reasoning boundary is a related but narrower pattern (observation-only subagent, no
  judgment) — it does not by itself answer how a *code-writing* subagent's output gets critiqued.
  Design this explicitly before Module 4 implementation starts, not during it.
- **Subagent tool-restriction enforcement is allowlist-only, not runtime-verified.** Module 2's
  fail-fast Degradation Rules depend on the dispatched subagent both having a minimal `tools:`
  grant *and* actually following its written instructions — two real incidents during Module 2's
  live validation (ADR-014) showed instruction-following alone had already failed twice on this
  exact branch before being caught by a human reviewing the trace. The current mitigation is
  removing tools that enable the specific failure mode observed (e.g. `Bash`), not a structural
  guarantee. A future subagent with a broader legitimate tool grant has no equivalent backstop.
- **Tag-mirroring debt** could compound once Brain content starts growing again (Module 5's
  Knowledge Extraction, most directly — Module 2 added zero Brain content) if not addressed in the
  validator before then — each new note type/seed content batch is another chance to repeat the
  same defect class.
- **Design DNA seeding is manual and unverified in practice** — Module 3 depends on the user
  actually doing this seeding well; no tooling exists yet to check the seeded notes for quality
  before Art Director starts consuming them.
- **No CI/automation** — all validation (structural + live-plugin) is currently run manually, on
  demand. A regression in a future module's path handling (the exact class of bug ADR-008 fixed)
  would not be caught automatically today. Module 2's live validation (8 real `claude --plugin-dir`
  rounds) exercised this manually, extensively, but left no reusable, committed runner — the
  Medium technical-debt item below about a documented live-testing procedure is still open.

## Next Recommended Step

Module 3 (Art Director / UX Architect / Visual Director / Production Planner) is next in sequence,
but **not yet approved to start** — explicit user instruction. Still blocked on manual Design DNA
seeding regardless (real prerequisite, not automatic — see `ROADMAP.md`). When approved, begins
with `superpowers:brainstorming` per the same process Modules 1 and 2 followed, not straight to a
plan or implementation.

## Current Active Branch

`master` (Module 1 and Module 2 both fully merged; both modules' feature branches and worktrees
already cleaned up — `module-1-studio-orchestrator` at Module 1's freeze,
`module-2-website-audit` after PR #1 merged).

## Current Milestone

v0.2.0 shipped, Module 2 (Website Audit) merged and frozen. Next milestone: Module 3 kickoff (not
yet started, awaiting explicit approval).

## Last Architectural Decisions

See [`DECISIONS.md`](DECISIONS.md) for full ADRs. Most recent: ADR-014 (a live-trace
misattribution, self-corrected — subagent tool calls interleave into the parent's
`--output-format json` trace by position, not by presence; the resulting defensive hardening
commit was kept on its own merits regardless), ADR-013 (post-freeze change policy: evidence-driven,
not idea-driven), ADR-012 (centralize the Project Workspace Contract), ADR-011 (lightweight
per-folder Brain index, markdown only — no database, no search engine), ADR-010 (require real
live-plugin validation before merging any module).

## Recent Changes

- Module 2 (Website Audit) implemented via subagent-driven development (14 tasks, each
  independently reviewed), an independent whole-branch review (0 Critical/Major after fixes), 8
  rounds of real `claude --plugin-dir` live validation that found and closed two genuine
  architecture gaps (a subagent self-substituting an alternative implementation instead of failing
  fast; the Orchestrator bypassing the acquisition-subagent boundary on a capability failure), and
  a second independent PR review (0 Critical/Major) before merge.
- Discovered and fixed, mid-effort: `origin/master` on GitHub had never received Module 1's actual
  implementation (only early planning commits) — confirmed safe (a strict ancestor of local
  `master`) and fast-forward pushed before creating/reviewing Module 2's PR, so the PR diffed
  cleanly against Module 2's real changes only.
- Merged Module 2 to `master` via merge commit (`gh pr merge --merge`, PR #1 kept open-but-merged
  as the permanent review record); feature branch and worktree deleted, both locally and remotely.
- Freeze pass: fixed the second PR review's two Minor validator gaps (duplicate `OBS-###` IDs,
  zero-viewport acquisition bundles both now rejected); updated this file, `CHANGELOG.md`,
  `ARCHITECTURE.md`, `ROADMAP.md`; tagged `v0.2.0`.

## Changelog Summary

v0.1.0: Module 1 shipped in full — orchestrator, 4 thinking modes, Quality Layer, Idea Generation
Engine, Decision Framework, Studio Brain seed content, structural validator, worked example. Two
path-resolution/output-template bugs and four tag-mirroring bugs found and fixed pre- and
post-merge. v0.1.1: post-audit hardening — Brain index, centralized Project Workspace Contract —
then frozen. v0.2.0: Module 2 (Website Audit) — two acquisition subagents, a 4-stage reasoning
skill, the `report.md` contract, a structural validator, a deterministic test fixture. Zero changes
to Module 1. Full detail: [`CHANGELOG.md`](CHANGELOG.md).
