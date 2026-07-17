# AI Design Studio — Project Status

Canonical live dashboard. Updated automatically after every completed module — do not let this
drift from reality.

**Last updated:** 2026-07-14 (Module 3 frozen)

## Current Version

`v0.3.0` — "Art Director / UX Architect / Visual Director / Production Planner (Module 3)". `v0.1.1`
was Module 1's frozen production foundation; `v0.2.0` added Module 2 (two acquisition subagents, a
4-stage reasoning skill, the `report.md` contract) unchanged; `v0.3.0` extends the Orchestrator's
own sequence with four new thinking modes, ending at a concrete `## Production Brief`. See
[`releases/v0.3.0.md`](releases/v0.3.0.md) (and [`releases/v0.2.0.md`](releases/v0.2.0.md),
[`releases/v0.1.1.md`](releases/v0.1.1.md) for the prior freezes).

## Change Policy (in effect since the freeze)

The frozen foundation (Module 1's Orchestrator sequencing, Studio Brain taxonomy, Project Workspace
Contract, and the two v0.1.1 hardening additions) changes on evidence, not on ideas. A later module
may modify it only if a real project exposes a limitation, an implemented module cannot be built
cleanly on it, maintainability demonstrably decreases, or scalability is demonstrably affected —
and the change must be recorded as its own ADR. Default: preserve stability. See
[`DECISIONS.md`](DECISIONS.md) ADR-013.

## Overall Progress

3 of 5 planned modules complete (60%). See [`ROADMAP.md`](ROADMAP.md) for the full sequence.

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
- **Module 3 — Art Director / UX Architect / Visual Director / Production Planner** (v0.3.0,
  implemented directly on `master` — documented process exception, see "Current Active Branch"
  below). Four new thinking modes extend the Orchestrator's existing sequence past `## Selected
  Concept` through to a concrete `## Production Brief`, all inside `concept.md`. No new subagents,
  no new MCP integration, no new artifact file. Zero behavior change to Module 1's actual
  mechanism (three small text completions to reflect a now-shipped stage, ruled additive evolution,
  not requiring a new ADR — design spec §11) and zero changes to Module 2. Built via spec → plan →
  implementation (each independently reviewed), an independent whole-branch review that found and
  fixed three real issues before freeze, and two rounds of real live-plugin validation — the second
  specifically re-run to prove the review's process fix worked. See
  [`releases/v0.3.0.md`](releases/v0.3.0.md) for the full account.

## Modules In Progress

None.

## Planned Modules

- **Module 6 — Studio Brain Learning Loop.** Blocked on: ≥1 real completed project via Modules 1-5.

Modules 4 (Design Architect) and 5 (Frontend Engineer) are both implemented and merged to `master`
but not yet listed under "Completed Modules" above — that move is part of a deferred freeze pass
(version tags, `CHANGELOG.md`, this file's "Overall Progress"/"Current Version" banners), not yet
started, pending explicit go-ahead. See [`ROADMAP.md`](ROADMAP.md) for their current, accurate
entries in the meantime.

Full detail (objective, dependencies, completion criteria, scope, architectural impact) for each:
[`ROADMAP.md`](ROADMAP.md).

## Current Architecture

One Orchestrator skill (`skills/studio-orchestrator/SKILL.md`) sequences 8 thinking modes in a
single shared-context conversation — still zero subagents in the Orchestrator's own sequence
(ADR-001), through Module 3. Brain reads are index-first (see Studio Brain Status below). The
contract between Thinking Modes is now an explicit document, not an implicit convention — see
[`PROJECT_WORKSPACE_CONTRACT.md`](PROJECT_WORKSPACE_CONTRACT.md), which now owns `brief.md`,
`concept.md` (8 sections across Modules 1 and 3), and `report.md`'s (Module 2) contracts. Module 2
adds a second skill (`skills/website-audit/`) and the system's first subagents, behind an explicit
acquisition/reasoning boundary — see `ARCHITECTURE.md`'s "Core mechanisms" for the pattern every
future subagent-adding module should follow. Module 3 adds no new skill and no subagents — it
extends `studio-orchestrator`'s existing Sequencing list from 4 steps to 8, and introduces a
per-decision Brain-source citation convention (`(per DNA-###)` / `(per P-###)` / `(per
[[pattern-slug]])` / explicit project-context) as the pattern for any future mode making a judgment
call the Brain should ground. Full detail: [`ARCHITECTURE.md`](ARCHITECTURE.md). Frozen target
design: architecture spec + Brain spec (see `docs/superpowers/specs/`).

## Studio Brain Status

Read-only in Modules 1 and 3 (no write/promotion path until Module 6). Content:

| Category | Count | Status | Index |
|---|---|---|---|
| Manifesto | 1 (singleton) | approved | n/a (singleton, read in full every session) |
| Principles | 8 | approved, zero carry any of Module 3's 4 new `#stage` tags yet | `principles/_index.md` |
| Decision Framework Criteria | 7 | approved | `decision-framework/criteria/_index.md` |
| Decision Framework Project Types | 3 (local-service, saas, creative-agency) | approved | `decision-framework/project-types/_index.md` |
| Inspiration Reference notes | 2 (Linear.app, Pentagram) | approved | `inspiration/_index.md` |
| Design DNA | 0 | empty by design — Module 3's real prerequisite for citing real notes | none yet — add one when this folder gets real content |
| Patterns | 0 | folder does not exist on disk yet — Module 3's `ux-architect.md`/`production-planner.md` handle this as normal, verified live | none yet |
| Note-type templates | 8 | experimental (correct default for blank skeletons) | n/a |

Indexes are hand-maintained markdown tables (id/title/tags/summary/when-to-use/related) — no
generator script, no database, no search engine. Five reference files read a folder's `_index.md`
first and open full notes only for relevant entries, instead of scanning the whole folder. See
`ARCHITECTURE.md` and `DECISIONS.md` ADR-011.

## Implemented Skills

- `studio-orchestrator` — Modules 1 + 3. 1 `SKILL.md` + 11 reference files (7 from Module 1 + 4 new
  in Module 3).
- `website-audit` — Module 2. 1 `SKILL.md` + 4 stage reference files.

## Implemented Thinking Modes

All 8 of the full architecture: Business Consultant, Discovery, Strategy, Creative Director
(Module 1), Art Director, UX Architect, Visual Director, Production Planner (Module 3). Website
Audit's 4 stages (Scope & Context, Evidence Review, Synthesis & Recommendations, Report Assembly)
are a separate reasoning pipeline, not additional thinking modes in the Orchestrator's sequence.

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

None. The Knowledge Extraction subagent + `brain-review` promotion workflow (Module 6) is the
learning loop; nothing writes to the Brain yet.

## Current Design Pipeline

```
Business Consultant → Discovery → Strategy → Creative Director
                                                 ├─ Idea Generation Engine
                                                 └─ evaluation → Critical Reviewer L2 → Decision Framework
                                                        ↓
                                    Art Director → UX Architect → Visual Director → Production Planner
```
Ends at a concrete `## Production Brief`. Design Architect (Module 4) auto-invokes immediately
after, turning that brief into a deterministic `implementation-specification.md` — its output is
not yet wired into Frontend Engineer (code generation, Module 5), which remains a separate,
manually-invoked skill for now (see `ROADMAP.md` Module 4's Architectural impact).

## Current Website Audit Pipeline

A separate, parallel skill — not part of the Orchestrator's sequence above, and not gated by it:

```
Scope & Context → Acquisition (website-audit-crawler [+ competitor-research per competitor])
                → Evidence Review → Synthesis & Recommendations → Report Assembly
```
Acquisition is mechanical dispatch (owned by the Orchestrator, not a reasoning stage). Ends at a
written `report.md`; no finding is auto-promoted into Studio Brain (that path is Module 6).

## Known Limitations

- Module 1's Orchestrator still runs every thinking mode in the same shared conversation thread —
  no subagents there, by design (ADR-001, unaffected by Module 2 adding subagents elsewhere).
- A full green-path live run of Module 2's Live-URL acquisition path (real `chrome-devtools`
  evidence against a real remote site, not the local test fixture or the image-first path) has not
  been exercised — this development machine's MCP server name collision (below) makes that path
  correctly fail fast instead. The image-first path was independently verified fully green, live.
  Worth a real run on an unaffected machine before Module 5 depends on this acquisition pattern
  further.
- `studio-brain/design-dna/` and `studio-brain/patterns/` are both still empty/nonexistent — Art
  Director, UX Architect, Visual Director, and Production Planner all handle this gracefully
  (verified live, twice), correctly falling back to the honest `(project context — no matching
  Design DNA or Principle yet)` citation form. Module 3 produces real, concrete artistic/structural
  judgment today (verified live) — what it cannot yet do is cite real seeded Brain sources, since
  none exist. Manual seeding remains a real prerequisite for that specific demonstration.
- Neither of Module 3's two live-validation runs exercised the Decision Framework for a granular,
  non-concept-level choice (each mode's Decision Framework step is optional, triggered only "when a
  real named choice exists" — the fixture project didn't surface one). `ROADMAP.md`'s originally-
  stated Module 3 completion criterion around this is accordingly still open, not demonstrated.
- Studio Brain cannot grow from real project experience yet (read-only until Module 6).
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
  be added before any future module (Module 6's Knowledge Extraction, most directly) seeds more.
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
- **Citation-form and cross-reference-by-name validation (Module 3's `PROJECT_WORKSPACE_CONTRACT.md`
  rules for `## Artistic Direction`/`## UX Structure`/`## Visual System`/`## Production Brief`) is
  currently a manual grep/reading check, not an automated `validate_brain_note.py` extension** —
  same class of gap as Module 1's tag-mirroring debt and Module 2's original substring-based section
  checks. Flagged during Module 3's implementation planning as an open item, not resolved.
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

### Module 3 — Art Director / UX Architect / Visual Director / Production Planner

- **2026-07-15 — A final holistic self-review of the complete blueprint, after Production Planner
  and before Module 4 handoff.** Real usage: after running Module 3 end to end on an actual client
  project, the pipeline worked well, but the project owner wants one more pass that evaluates the
  four sections together as a single whole, not mode by mode. Example questions given: is the page
  structure optimal for conversion; is every section necessary; is there unnecessary repetition; is
  the strongest customer benefit presented early enough; is there a better ordering of sections; are
  there weak or unsupported claims; are there missing trust elements; is the CTA strategy consistent
  throughout the page; is this something an experienced agency would confidently deliver. Explicitly
  scoped to **improvement suggestions only, not a redesign** — if nothing important is found, it
  should state plainly that the blueprint is ready for Module 4.
  Closest existing hook: Critical Reviewer Level 2 (`critical-reviewer.md`) already runs a deep,
  multi-angle review at one specific point in the pipeline — after Creative Director narrows to 2-3
  concept candidates, before selection — invoking the Decision Framework alongside it. This feedback
  describes a structurally similar posture (a deep, holistic pass, not Level 1's lightweight
  per-mode self-check) but at a different point (after all four Module 3 modes complete, evaluating
  the finished blueprint as a whole) and with a different output shape (prose improvement
  suggestions or an explicit "ready" statement, not a weighted score or a candidate selection). Not
  yet clear whether this should reuse Level 2's mechanism directly, be a new Level 3, or be its own
  narrower gate — that's an open design question for whenever this gets triaged into a spec, not
  decided here. **The project owner has explicitly asked for an evaluation of whether this should
  become a permanent (mandatory) part of Module 3's sequence or remain an optional review step** —
  see the project owner's own conversation record for that discussion; no decision has been made.
- **2026-07-15 — Simulated Module 4 handoff surfaced unresolved micro-level design decisions
  presented as implementation blockers, not just true client dependencies.** Real usage: the
  project owner asked a hypothetical Frontend Engineer whether `concept.md`/`## Production Brief`
  were sufficient to begin implementation. It correctly separated true client dependencies (photos,
  messaging links, logo assets, testimonials) from a second category — unresolved design
  decisions it could not proceed without: proof strip layout (grid vs. slider), desktop Hero sizing
  strategy (`100svh` vs. auto-height), border radius (4px vs. 8px), a specific button's brand color
  (Telegram), section separation strategy, and a sticky CTA's visibility rule. In the project
  owner's own words: these are design decisions, not implementation decisions, and ideally Module 4
  should receive a blueprint requiring no further UX or visual judgment calls — only implementation.
  **The project owner asked specifically for an evaluation of three framings, not a decision:**
  whether this is an actual architectural gap in Module 3; whether these decisions should become
  mandatory outputs of Visual Director and/or Production Planner; or whether this is simply a
  limitation of the current handoff report. See the project owner's own conversation record for that
  evaluation; no decision has been made, no reference file has been touched.
  **Confirmed a second time (2026-07-15), same pattern, described more generally this round:**
  component choice, individual UX decisions, some design tokens, and other implementation-critical
  details left unresolved, again forcing a simulated Frontend Engineer to make product/design calls
  itself. The project owner explicitly named this a *recurring* problem and asked a second,
  overlapping evaluation (architectural deficiency vs. normal behavior; which of the three
  downstream modes should own responsibility; whether Module 3's completion criteria should require
  `## Production Brief` to always be implementation-ready) — see the project owner's own
  conversation record. Two independent real-usage occurrences of the same pattern is stronger
  evidence than one under ADR-013's evidence bar, but still not treated here as sufficient to
  decide, design, or implement anything — recorded, not acted on.
  **Project owner's response (2026-07-15):** agrees this is now a strong candidate for future
  architectural triage (no longer a single observation) and explicitly agrees with a proposed
  responsibility split: UX Architect should resolve structural/interaction decisions; Visual
  Director should resolve visual/design-token decisions; Production Planner should verify no
  implementation-critical design decision remains unresolved before declaring the blueprint
  implementation-ready. Explicitly still declined to design a solution at this stage — this
  split is documented evidence/direction for a future spec, not an approved design.
  **Third independent confirmation (2026-07-15), across multiple projects, decisions vary but the
  pattern is identical:** CTA behavior, component selection (grid vs. slider), Hero presentation,
  responsive behavior, navigation behavior, interaction states, section background assignments,
  layout decisions, design-token values — all left unresolved while `## Production Brief` still
  declares the blueprint implementation-ready. **Evidence-threshold assessment against ADR-013
  (performed 2026-07-15):** Condition 1 ("a real project exposes a limitation the foundation
  actually has") is satisfied strongly — three independent real projects, a reproducible pattern,
  not a hypothetical. Condition 2 ("an implemented module cannot be built cleanly on top of the
  existing foundation") is satisfied in spirit via three repeated handoff simulations, with the
  honest caveat that Module 4 does not literally exist yet to test this as a built fact. Conditions
  3 (maintainability) and 4 (scalability) are not implicated and were not forced to fit. **Verdict:
  the evidence threshold is met** — at least one qualifying condition holds, which is what ADR-013
  requires. Per explicit instruction, this now proceeds toward the normal architecture process
  (ADR → design spec → implementation plan), but a root-cause analysis is being done first, before
  any ADR is drafted — see the project owner's own conversation record for that analysis once
  complete. The separately-tracked "final holistic self-review" item (above) remains at a single
  observation and is not being merged into this decision.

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
  it summarizes. Revisit before Module 6's Knowledge Extraction starts adding real notes at volume.
- **Module 5's subagent-Orchestrator reintegration was inherited, not resolved.** Frontend
  Engineer's `frontend-implementer` is a subagent by design — isolated context, single final
  answer — which is exactly the failure mode architecture §3 says motivated the whole "one
  Orchestrator, not 8 agents" decision in the first place. Module 5 shipped with two
  Orchestrator-side reasoning stages (Blueprint Gate, Fidelity Review) around the subagent rather
  than a general reintegration protocol — a narrower, module-specific answer, not the general
  pattern this risk originally called for. Module 2's acquisition/reasoning boundary remains a
  related but narrower pattern (observation-only subagent, no judgment) — neither it nor Module 5's
  bracketing stages answer the general question of how any future *code-writing* subagent's output
  gets critiqued. Still open for whichever future module needs a code-writing subagent again.
- **Subagent tool-restriction enforcement is allowlist-only, not runtime-verified.** Module 2's
  fail-fast Degradation Rules depend on the dispatched subagent both having a minimal `tools:`
  grant *and* actually following its written instructions — two real incidents during Module 2's
  live validation (ADR-014) showed instruction-following alone had already failed twice on this
  exact branch before being caught by a human reviewing the trace. The current mitigation is
  removing tools that enable the specific failure mode observed (e.g. `Bash`), not a structural
  guarantee. A future subagent with a broader legitimate tool grant has no equivalent backstop.
- **Tag-mirroring debt** could compound once Brain content starts growing again (Module 6's
  Knowledge Extraction, most directly — Module 2 added zero Brain content) if not addressed in the
  validator before then — each new note type/seed content batch is another chance to repeat the
  same defect class.
- **Design DNA seeding is manual and unverified in practice** — Module 3 now runs and produces real
  artistic/structural judgment on project context alone (verified live), but no real client
  engagement has yet exercised Module 3 with actual seeded Design DNA notes present. No tooling
  exists yet to check the seeded notes for quality before Art Director starts consuming them.
- **No CI/automation** — all validation (structural + live-plugin) is currently run manually, on
  demand. A regression in a future module's path handling (the exact class of bug ADR-008 fixed)
  would not be caught automatically today. Module 2's live validation (8 real `claude --plugin-dir`
  rounds) exercised this manually, extensively, but left no reusable, committed runner — the
  Medium technical-debt item below about a documented live-testing procedure is still open.

## Next Recommended Step

Modules 4 (Design Architect) and 5 (Frontend Engineer) are both implemented and merged to `master`.
Module 6 (Studio Brain Learning Loop) is next in the roadmap sequence but **blocked** — it needs
≥1 real completed project through Modules 1-5 to have anything worth extracting, not an explicit
approval gate the way Modules 2-5 each required. A freeze pass for Modules 4/5 (version tags,
`CHANGELOG.md`, this file's "Overall Progress"/"Current Version" banners) has **not** been started
and awaits its own explicit go-ahead, same as every prior module's freeze.

## Current Active Branch

`master`. Module 1 and Module 2 were both fully merged via the standard workflow (feature branch →
PR → merge; both modules' feature branches and worktrees already cleaned up —
`module-1-studio-orchestrator` at Module 1's freeze, `module-2-website-audit` after PR #1 merged).

**Documented process exception — Module 3.** Module 3 (Art Director / UX Architect / Visual
Director / Production Planner) was implemented directly on `master`, across 16 commits, with no
feature branch and no PR. This was not a deliberate architectural choice — it was a process step
that was simply not taken. Found and named during Module 3's independent whole-branch review; the
project owner's explicit decision (2026-07-14) was to record this as a documented exception rather
than rewrite Git history to retroactively match the ideal process: `git commit --amend`/rebase onto
a synthetic branch after the fact would have replaced real history with a fabricated one, which is
worse than an honestly-labeled deviation. **This was expected to be a one-off exception** — but
Module 4 (Design Architect) also merged to `master` locally without a GitHub PR (feature branch +
worktree used, unlike Module 3, but no PR opened — a second, separately documented deviation, see
`ROADMAP.md` Module 4's Status). The standard feature-branch → PR → merge workflow (ADR-009)
actually resumed with Module 5 (Frontend Engineer, [PR #2](https://github.com/waarmlyy/Studio/pull/2)).

## Current Milestone

v0.3.0 shipped, Module 3 (Art Director / UX Architect / Visual Director / Production Planner)
frozen. Modules 4 (Design Architect) and 5 (Frontend Engineer) are both implemented and merged to
`master` but not yet frozen with version tags (freeze pass deferred, pending explicit go-ahead).
Module 6 (Studio Brain Learning Loop) remains blocked on ≥1 completed real project.

## Last Architectural Decisions

See [`DECISIONS.md`](DECISIONS.md) for full ADRs. Most recent: ADR-015 (client project artifacts
move out of the plugin repository — architectural decision recorded, migration not yet
implemented), ADR-014 (a live-trace misattribution, self-corrected — subagent tool calls interleave
into the parent's `--output-format json` trace by position, not by presence; the resulting
defensive hardening commit was kept on its own merits regardless), ADR-013 (post-freeze change
policy: evidence-driven, not idea-driven), ADR-012 (centralize the Project Workspace Contract),
ADR-011 (lightweight per-folder Brain index, markdown only — no database, no search engine).
**No new ADR was created for Module 3** — the project owner explicitly ruled its text completions to
existing frozen files (Critical Reviewer's mode enumeration, Creative Director's stale boundary
text, SKILL.md's Sequencing) are additive evolution completing an enumeration a now-shipped module
makes stale, not a new architectural decision (design spec §11).

## Recent Changes

- Module 3 (Art Director / UX Architect / Visual Director / Production Planner) implemented via
  spec → plan → implementation, each independently reviewed, following an independent whole-branch
  review that found and fixed three real issues before freeze: an inaccurate claim about Module 1's
  citation precedent (`art-director.md`), a sequencing-fidelity gap where all four modes' output was
  batched into one write instead of four discrete per-mode writes, and a stale "Module 1 is
  read-only" note in `SKILL.md`.
- Two rounds of real `claude --plugin-dir` live validation (ADR-010) against a dedicated
  `project-workspace/module-3-fixture-run/` workspace (never touching the frozen `acme-plumbing`
  example) — the second re-run specifically to prove the sequencing-fidelity fix worked: it produced
  4 separate, sequentially-anchored `Edit` calls where the first run had produced 1 batched call.
- **Process exception recorded, not repaired:** Module 3 was implemented directly on `master`
  without a feature branch or PR (see "Current Active Branch" above). Standard workflow resumes at
  Module 4.
- Freeze pass: updated this file, `CHANGELOG.md`, `ARCHITECTURE.md`, `ROADMAP.md`; added
  `releases/v0.3.0.md`; tagged `v0.3.0`. No additional validator or content fixes needed at freeze
  time — the whole-branch review's three findings were already fixed and re-validated before this
  pass began.

## Changelog Summary

v0.1.0: Module 1 shipped in full — orchestrator, 4 thinking modes, Quality Layer, Idea Generation
Engine, Decision Framework, Studio Brain seed content, structural validator, worked example. Two
path-resolution/output-template bugs and four tag-mirroring bugs found and fixed pre- and
post-merge. v0.1.1: post-audit hardening — Brain index, centralized Project Workspace Contract —
then frozen. v0.2.0: Module 2 (Website Audit) — two acquisition subagents, a 4-stage reasoning
skill, the `report.md` contract, a structural validator, a deterministic test fixture. Zero changes
to Module 1. v0.3.0: Module 3 — four new thinking modes (Art Director, UX Architect, Visual
Director, Production Planner) extending the Orchestrator through to a concrete `## Production
Brief`, no new subagents/MCP/artifact file, three real issues found and fixed by an independent
whole-branch review, implemented directly on `master` as a documented one-off process exception.
Full detail: [`CHANGELOG.md`](CHANGELOG.md).
