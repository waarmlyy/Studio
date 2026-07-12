# AI Design Studio — Project Status

Canonical live dashboard. Updated automatically after every completed module — do not let this
drift from reality.

**Last updated:** 2026-07-10 (Module 1 frozen as production baseline, post-audit)

## Current Version

`v0.1.1` — "Studio Core (Module 1, Frozen)". `v0.1.0` was the initial merge; `v0.1.1` adds the two
hardening changes from a pre-freeze independent audit (Brain index, Project Workspace Contract)
and is the version actually frozen as the production foundation. See
[`releases/v0.1.1.md`](releases/v0.1.1.md).

## Change Policy (in effect since the freeze)

The frozen foundation (Module 1's Orchestrator sequencing, Studio Brain taxonomy, Project Workspace
Contract, and the two v0.1.1 hardening additions) changes on evidence, not on ideas. A later module
may modify it only if a real project exposes a limitation, an implemented module cannot be built
cleanly on it, maintainability demonstrably decreases, or scalability is demonstrably affected —
and the change must be recorded as its own ADR. Default: preserve stability. See
[`DECISIONS.md`](DECISIONS.md) ADR-013.

## Overall Progress

1 of 5 planned modules complete (20%), now frozen. See [`ROADMAP.md`](ROADMAP.md) for the full
sequence.

## Completed Modules

- **Module 1 — Studio Orchestrator MVP** (v0.1.1, frozen). Business Consultant → Discovery →
  Strategy → Creative Director thinking modes, Quality Layer (Critical Reviewer L1+L2,
  Anti-Template check), Idea Generation Engine, Decision Framework. Read-only against Studio Brain.
  Hardened post-audit with a Brain index and a centralized Project Workspace Contract before
  freezing. No future module may silently change Module 1 behavior without updating this file,
  `CHANGELOG.md`, `DECISIONS.md`, and `ARCHITECTURE.md`.

## Modules In Progress

None. Module 2 has not started — see "Next Recommended Step" below.

## Planned Modules

- **Module 2 — Website Audit.** Blocked on: nothing (ready to start when approved).
- **Module 3 — Art Director / UX Architect / Visual Director / Production Planner.** Blocked on:
  manual Design DNA seeding (real prerequisite, not automatic).
- **Module 4 — Frontend Engineer + QA Subagents.** Blocked on: Module 3.
- **Module 5 — Studio Brain Learning Loop.** Blocked on: ≥1 real completed project via Modules 1-4.

Full detail (objective, dependencies, completion criteria, scope, architectural impact) for each:
[`ROADMAP.md`](ROADMAP.md).

## Current Architecture

One Orchestrator skill (`skills/studio-orchestrator/SKILL.md`) sequences thinking modes in a
single shared-context conversation — no subagents in Module 1 by design. Brain reads are
index-first (see Studio Brain Status below). The contract between Thinking Modes is now an
explicit document, not an implicit convention — see
[`PROJECT_WORKSPACE_CONTRACT.md`](PROJECT_WORKSPACE_CONTRACT.md). Full detail:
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

- `studio-orchestrator` — the only skill. 1 `SKILL.md` + 7 reference files.

## Implemented Thinking Modes

Business Consultant, Discovery, Strategy, Creative Director (4 of 8 in the full architecture — Art
Director, UX Architect, Visual Director, Production Planner are Module 3).

## Implemented Subagents

None. Module 1's architecture has zero subagents by design (ADR-001) — first subagent arrives in
Module 2 (`website-audit-crawler`, `competitor-research`).

## Implemented MCP Integrations

None. Figma MCP and 21st.dev/Magic MCP are planned for Module 3/4, invoked when useful, never a
hard dependency.

## Implemented Validators

- `scripts/validate_brain_note.py` — structural validator (frontmatter keys + required body
  sections) for every Brain note and skill reference file. Does **not** yet check tag-mirroring
  (Brain spec §3) or index-coverage drift (both tracked in Technical Debt below).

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

## Known Limitations

- No subagents — every thinking mode runs in the same shared conversation thread; nothing heavy or
  parallelizable has been offloaded yet (correct for Module 1's scope, not a defect).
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
  caught by manual/ad hoc review instead of the validator. Should be added before Module 2 seeds
  more Brain content.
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
- Decision Framework's `weights:` keys (in Project Type Profile frontmatter) must exactly match a
  Criterion Definition's `id` minus the `C-` prefix — an unenforced string convention. A typo or a
  new criterion added without a matching weights key silently fails to score, with no error.
- Structured relationship frontmatter fields (`related`, `related_principles`, `related_dna`) are
  inconsistently populated — some principles cross-link each other, but both Inspiration notes ship
  with empty `related_principles`/`related_dna` despite their body prose containing real wikilinks
  to specific principles. Machine traversal of relationships (vs. reading prose or using Obsidian's
  UI) is weaker than it should be as a result.
- No mid-mode interruption/resume handling (see Known Limitations above).
- No documented, repeatable procedure for live-testing the plugin (`claude --plugin-dir ...`) — the
  methodology that caught ADR-008's bug exists only in `DECISIONS.md` prose and conversation
  history, not as a runnable doc future module authors can follow themselves.

**Low**
- ID-scheme is intentionally non-uniform across note types per Brain spec §4 (Principle/Design
  DNA/Criterion get short IDs, others use wikilink-by-title) — documented, not accidental, but real
  onboarding friction for a new contributor.
- No repository README.md exists at all — confirmed absent during the pre-freeze audit. A new
  engineer's usual first stop isn't there.
- No collision detection or listing mechanism for `client-slug` (`ls project-workspace/` is the
  only way to enumerate active engagements) — minor at today's single-user scale.

## Open Questions

Carried forward from architecture spec §14, none resolved by Module 1 (no real usage yet to
evaluate against):

- Should thinking modes ever run in parallel instead of strictly sequential?
- Is 5-8 the right Idea Generation Engine batch size, and how "unreasonable" should the provocative
  seeds get?
- What additional Decision Framework project types are needed as real client work accumulates?

## Architectural Risks

- **Brain retrieval at scale.** The index (this freeze's hardening) buys real headroom over "read
  the whole folder," but it is not itself infinitely scalable — a hand-maintained table with
  thousands of rows has its own limits, and nothing automatically keeps it in sync with the notes
  it summarizes. Revisit before Module 5's Knowledge Extraction starts adding real notes at volume.
- **Module 4's subagent-Orchestrator reintegration is undesigned.** Frontend Engineer (Module 4) is
  a subagent by roadmap design — isolated context, single final answer — which is exactly the
  failure mode architecture §3 says motivated the whole "one Orchestrator, not 8 agents" decision
  in the first place. No protocol exists yet for how a subagent's output gets critiqued by the same
  continuous, self-questioning conversation the rest of the system depends on. Design this
  explicitly before Module 4 implementation starts, not during it.
- **Tag-mirroring debt** could compound as Brain content grows across Module 2+ if not addressed in
  the validator soon — each new note type/seed content batch is another chance to repeat the same
  defect class.
- **Design DNA seeding is manual and unverified in practice** — Module 3 depends on the user
  actually doing this seeding well; no tooling exists yet to check the seeded notes for quality
  before Art Director starts consuming them.
- **No CI/automation** — all validation (structural + live-plugin) is currently run manually, on
  demand. A regression in a future module's path handling (the exact class of bug ADR-008 fixed)
  would not be caught automatically today.

## Next Recommended Step

Module 2 (Website Audit) — approved to start. First module to introduce a subagent, validating
that pattern before Module 3/4 depend on it more heavily. Begins with `superpowers:brainstorming`
per the same process Module 1 followed, not straight to a plan or implementation.

## Current Active Branch

`master` (Module 1 fully merged and frozen; feature branch `module-1-studio-orchestrator` and its
worktree already cleaned up).

## Current Milestone

v0.1.1 shipped, Module 1 frozen as the production foundation. Next milestone: Module 2 kickoff (not
yet started, awaiting approval).

## Last Architectural Decisions

See [`DECISIONS.md`](DECISIONS.md) for full ADRs. Most recent: ADR-012 (centralize the Project
Workspace Contract), ADR-011 (lightweight per-folder Brain index, markdown only — no database, no
search engine), ADR-010 (require real live-plugin validation before merging any module).

## Recent Changes

- Independent pre-freeze audit (external Staff Engineer perspective) of the full repository —
  found no Critical issues, several real High/Medium technical debt items (see above), and two
  findings the user chose to address before freezing: Brain retrieval scalability and the
  implicit Project Workspace Contract.
- Added `_index.md` to `principles/`, `inspiration/`, `decision-framework/criteria/`,
  `decision-framework/project-types/`; wired 5 reference files to read the index first.
- Added `docs/PROJECT_WORKSPACE_CONTRACT.md` as the canonical section-ownership contract; found and
  documented (without code changes) a real but harmless ordering inconsistency between `SKILL.md`
  and the actual Critical-Review-Notes/Decision-Framework-Scoring dependency graph.
- Tagged `v0.1.1`; Module 1 frozen as the production foundation.

## Changelog Summary

v0.1.0: Module 1 shipped in full — orchestrator, 4 thinking modes, Quality Layer, Idea Generation
Engine, Decision Framework, Studio Brain seed content, structural validator, worked example. Two
path-resolution/output-template bugs and four tag-mirroring bugs found and fixed pre- and
post-merge. v0.1.1: post-audit hardening — Brain index, centralized Project Workspace Contract —
then frozen. Full detail: [`CHANGELOG.md`](CHANGELOG.md).
