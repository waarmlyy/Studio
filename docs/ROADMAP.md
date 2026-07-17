# Roadmap

Full module sequence for the AI Design Studio. Source of truth for the target end-state:
[architecture spec §13](superpowers/specs/2026-07-09-ai-design-studio-architecture-design.md#13-implementation-roadmap).
Each module gets its own spec → plan → implementation cycle and must be production-ready and
independently useful before the next one starts (no module may silently modify a prior module's
behavior without updating this file, `CHANGELOG.md`, `DECISIONS.md`, and `PROJECT_STATUS.md`).

## Module 1 — Studio Orchestrator MVP

**Status:** Completed (v0.1.0)

- **Objective:** A single orchestrator skill runs Business Consultant → Discovery → Strategy →
  Creative Director thinking modes in one continuous conversation, with a Quality Layer (Critical
  Reviewer L1+L2, Anti-Template check), the Decision Framework applied to concept selection, and
  the Idea Generation Engine feeding Creative Director. Reads (does not write) Studio Brain.
- **Dependencies:** None — first module.
- **Completion criteria:** Can run a complete discovery + concept session on a real client brief
  end to end, including a divergent ideation pass and a Level 2 review that scores 2-3 concept
  candidates against a weighted profile. Verified via structural validation (39/39 checks) and two
  independent live `claude --plugin-dir` sessions exercising the real Skill dispatch mechanism.
- **Estimated scope:** 16 implementation tasks, ~985 lines of skill/Brain markdown, 24 commits.
- **Architectural impact:** Established the orchestrator-not-subagents pattern (ADR-001), the
  `${CLAUDE_PLUGIN_ROOT}` path convention for all skill content (ADR-008), and the Brain's
  tagging/validation discipline that every later module inherits.

## Module 2 — Website Audit

**Status:** Completed (v0.2.0)

- **Objective:** Input a URL, screenshots, or a Figma file; output a deep multi-dimensional review
  (business clarity, positioning, UX, UI, hierarchy, typography, spacing, color, accessibility,
  responsiveness, trust, conversion, branding, content, SEO, performance, interaction, motion,
  consistency) — for every issue: what's wrong, why, user impact, business impact, fix, priority.
- **Dependencies:** Module 1 (reuses its reasoning voice and Studio Brain).
- **Completion criteria:** Can produce a professional-grade audit of a real site or competitor.
  Verified live (`claude --plugin-dir`, ADR-010) — a real image-first run went fully green end to
  end (contract-exact `meta.json`, validator PASS, correctly-reasoned `report.md`); the Live-URL
  path's fail-fast is proven correct and airtight on a machine with an MCP name collision (see
  `PROJECT_STATUS.md` Known Limitations) rather than a live green-path run against a real remote
  site, which remains open for a future verification pass on an unaffected machine.
- **Estimated scope:** One `website-audit` skill (4 reasoning stages) + two subagents
  (`website-audit-crawler`, `competitor-research`) + 1 shared acquisition procedure + 1 structural
  validator + 1 deterministic test fixture. 15 files, 1070 lines, merged via PR #1.
- **Architectural impact:** First subagents in the system (isolated context, heavy/parallel work —
  crawling and analysis don't need the Orchestrator's conversational context), validating the
  acquisition/reasoning boundary pattern before Module 5 depends on it more heavily. First
  MCP-server integration (bundled `chrome-devtools`, behind a documented, swappable Browser
  Acquisition Capability abstraction — design spec §3.3). Did not yet exercise the originally
  anticipated "propose new Inspiration Library entries from a competitor site" mechanism — Module 2
  is read-only against Studio Brain by design (design spec §5); that promotion path is Module 6's.

## Module 3 — Art Director / UX Architect / Visual Director / Production Planner

**Status:** Completed (v0.3.0). Implemented directly on `master` — a documented, one-off process
exception (no feature branch/PR); see `PROJECT_STATUS.md` "Current Active Branch". Module 4 (Design
Architect) used a feature branch but also merged locally without a GitHub PR — a second, separately
documented deviation (see Module 4's own entry below). The standard feature-branch → PR → merge
workflow (ADR-009) actually resumed with Module 5 (Frontend Engineer).

- **Objective:** Extend the Orchestrator past concept selection through to a concrete,
  implementation-ready production brief. Art Director sets artistic direction (mood, rhythm,
  hierarchy, visual metaphor) immediately after Creative Director, before structure exists to
  constrain it; Visual Director later systemizes that direction onto the structure UX Architect
  built (architecture spec §9 — the two are deliberately not merged, verified live: Visual System
  explicitly references both Artistic Direction and UX Structure by name).
- **Dependencies:** Module 1. Manual Design DNA seeding was originally flagged as a real
  prerequisite (architecture spec §14) — in practice, the design spec's own explicit correction
  (2026-07-13) reclassified it as a prerequisite for *citing real Design DNA notes*, not for running
  Module 3 at all: Design DNA's mechanism was specified and built to handle an empty/nonexistent
  folder as normal, and both live-validation runs confirmed Module 3 produces real, concrete
  artistic/structural judgment on project context alone, correctly falling back to honest
  project-context citations. Seeding remains unseeded; Module 3 does not depend on it to function.
- **Completion criteria (as actually demonstrated, not as originally stated):** A complete run
  through all four new modes, live, producing correctly-structured, correctly-cited, correctly
  cross-referenced output with zero tech-stack leakage — verified twice (`claude --plugin-dir`,
  ADR-010) against a dedicated fixture workspace. **Not yet demonstrated:** the Decision Framework's
  "second real workout on granular, non-concept-level choices" originally stated here — each mode's
  Decision Framework step is optional and wasn't triggered by the fixture project in either live
  run. Tracked as an open item (`PROJECT_STATUS.md` Known Limitations), not silently claimed done.
- **Estimated scope:** 4 new thinking-mode reference files, 4 new `PROJECT_WORKSPACE_CONTRACT.md`
  section contracts, 1 test fixture, 1 permanent live-validation record. 10 implementation tasks,
  16 commits (all directly on `master`). An independent whole-branch review found and fixed 3 real
  issues before freeze (citation-precedent accuracy, per-mode write discipline, a stale read-only
  note); the process fix was re-validated with a second live run.
- **Architectural impact:** First real exercise of `design-dna/`'s empty-folder handling outside
  Module 1's Idea Generation Engine. First time two visually-adjacent modes must stay clearly
  differentiated in the sequence (§9) — enforced structurally via a cross-reference-by-name contract
  rule, not just convention. Introduced the per-decision Brain-source citation convention as a new
  stable pattern (`ARCHITECTURE.md` Core mechanisms) and tightened "discrete per-mode write" as a
  requirement any future sequential-mode module should also follow.

## Module 4 — Design Architect

**Status:** Completed. Implemented on a feature branch (`design-architect`, via git worktree) but
merged to `master` locally without a GitHub PR — a second documented one-off deviation from the
standard feature-branch → PR → merge workflow (ADR-009), alongside Module 3's own
direct-to-`master` exception.

- **Objective:** Turn Module 3's creative intent (`## Selected Concept`, `## Production Brief`)
  into a complete, deterministic `implementation-specification.md`, so Module 5 (Frontend Engineer)
  never has to invent a design decision of its own. Auto-invoked by `studio-orchestrator`'s
  Sequencing immediately after Production Planner completes — a new invocation pattern, distinct
  from both Module 3 (same file) and Modules 2/5 (fully separate, manually invoked).
- **Dependencies:** Module 3 (needs a production-ready brief to consume) — satisfied as of v0.3.0.
- **Completion criteria:** Both terminal `Status` outcomes (`Approved — Implementation
  Specification delivered`, `Insufficient input — returned to Module 3`) proven via real live
  `claude --plugin-dir` sessions (ADR-010) against dedicated fixture workspaces — including a real
  Bounded Correction Loop convergence (2 correction passes, then a clean confirmation pass) after a
  session interrupted by the account's own usage quota was resumed rather than restarted. An
  independent final whole-branch review found 2 Important findings, both fixed. Two residual gaps
  discovered in the committed live-validation artifact (two undeclared overlay colors; one
  Component Decision entry missing `Ideal source:`) were left in place and recorded as Known
  Limitations rather than hand-edited, preserving the artifact as genuine, unpolished live-session
  evidence (see the implementation plan's own "Known Limitations" section).
- **Estimated scope:** Standalone skill (1 `SKILL.md` + 5 reference files), 1 structural validator,
  2 test fixtures, 2 live-validation runs. 13 implementation tasks, 25 commits.
- **Architectural impact:** New closed 3-value `Status` enum. Introduces the Component Resolver's
  Mandatory/Preferred/Optional tier pattern (only shadcn/ui + custom Tailwind/Framer Motion resolve
  as *executable* in v1; 21st.dev/Magic UI/Aceternity/Origin are *ideal source* recommendations
  only) as a concrete application of "generic architecture, executable v1, evidence-driven
  expansion." Its output is **not yet connected** to Module 5's actual input — that connection
  remains explicitly future, out-of-scope design work (design spec §4).

## Module 5 — Frontend Engineer

**Status:** Completed — merged to `master` via [PR #2](https://github.com/waarmlyy/Studio/pull/2)
(2026-07-17). Not yet frozen with a version tag/CHANGELOG entry — that freeze pass is deferred,
pending explicit go-ahead, the same discipline every prior module's freeze required.

- **Objective:** Turn Production Planner's brief (`concept.md`'s `## Production Brief`) into a
  build-verified Next.js + Tailwind + shadcn/ui + Framer Motion codebase, with a code-level
  Fidelity Review and an explicit "return to Module 3" outcome for unresolved implementation-critical
  ambiguities. Revised from the original concept during design: no Design Critique, Accessibility
  Review, or Performance Review subagents, and no browser-based QA/dev server/visual checks
  anywhere — explicitly a future, unnumbered module's job (design spec §1, §5.2, §14), not this one.
- **Dependencies:** Module 3 (needs a production-ready brief to consume) — satisfied as of v0.3.0.
  Does not yet consume Module 4's `implementation-specification.md` (see Module 4's Architectural
  impact above).
- **Completion criteria (as actually built, not as originally planned):** A real client brief
  converts to working, code-level-fidelity-reviewed frontend code without manual intervention
  between planning and code generation. Five-stage pipeline (Setup → Blueprint Gate → Generation →
  Fidelity Review → Handoff), one `frontend-implementer` subagent with an internal bounded
  build-repair loop (3 attempts) plus an Orchestrator-side bounded implementation-correction loop
  (2 attempts) — never conflated. Both terminal paths (`Delivered`, `Blueprint rejected — returned
  to Module 3`) proven via real live `claude --plugin-dir` sessions (ADR-010), one with a real `npm
  install`/build. An internal whole-branch review (4 Minor findings, all fixed) and a second,
  independent gate review before merge (2 trivial wording nits, fixed) both found zero
  Critical/Important issues.
- **Estimated scope:** 1 standalone skill (`skills/frontend-engineer/`, 5 reference files) + 1
  subagent (`agents/frontend-implementer.md`) + 1 structural validator + 2 test fixtures + 2
  live-validation runs (one with a real generated Next.js project committed as evidence). 12
  implementation tasks, 33 commits.
- **Architectural impact:** First module that writes application code, not markdown. Fixed output
  stack (Next.js + Tailwind + shadcn/ui + Framer Motion) is a mandatory, blueprint-independent
  baseline — which specific component/animation to reach for stays blueprint-driven (a real defect
  found and fixed during implementation: the mandatory stack was initially being silently skipped
  when a blueprint never explicitly named a component). `frontend-implementer`'s `Bash` grant is
  narrowed by written constraint only, not a technical tool-scoping mechanism — inherits, does not
  resolve, the standing Architectural Risk "Subagent tool-restriction enforcement is allowlist-only,
  not runtime-verified" (`PROJECT_STATUS.md`).

## Module 6 — Studio Brain Learning Loop

**Status:** Planned (blocked on ≥1 completed real project via Modules 1-5)

- **Objective:** Knowledge Extraction subagent drafts candidate notes (with reasoning and evidence)
  into `studio-brain/experimental/`; the `brain-review` skill presents each to the user one at a
  time for approval before it moves to its permanent home — including manifesto-revision proposals
  when a project reveals something about the studio's own philosophy, not just a reusable pattern.
- **Dependencies:** Modules 1-5 — needs at least one real completed project to have anything worth
  extracting. Placed last deliberately.
- **Completion criteria:** A completed client project produces at least one Brain candidate note
  that the user reviews and approves through `brain-review`, without ever writing directly into an
  approved folder.
- **Estimated scope:** 1 subagent + 1 promotion-workflow skill.
- **Architectural impact:** First writer to Studio Brain's approved folders. Closes the loop the
  whole system was designed around — the Brain stops being static seed content and starts
  accumulating real studio knowledge.

## Explicitly out of scope (no module assigned)

Per architecture spec §1 and §14 — do not design any module around these:

- Multi-tenant / hosted SaaS product, billing
- Parallel (non-sequential) thinking-mode execution
- An Obsidian MCP bridge (optional future enhancement, not a dependency)
