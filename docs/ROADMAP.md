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
  acquisition/reasoning boundary pattern before Module 4 depends on it more heavily. First
  MCP-server integration (bundled `chrome-devtools`, behind a documented, swappable Browser
  Acquisition Capability abstraction — design spec §3.3). Did not yet exercise the originally
  anticipated "propose new Inspiration Library entries from a competitor site" mechanism — Module 2
  is read-only against Studio Brain by design (design spec §5); that promotion path is Module 5's.

## Module 3 — Art Director / UX Architect / Visual Director / Production Planner

**Status:** Planned (blocked on manual Design DNA seeding)

- **Objective:** Extend the Orchestrator past concept selection through to a concrete,
  implementation-ready production brief. Art Director sets artistic direction (mood, rhythm,
  hierarchy, visual metaphor) immediately after Creative Director, before structure exists to
  constrain it; Visual Director later systemizes that direction onto the structure UX Architect
  built (architecture spec §9 — the two are deliberately not merged).
- **Dependencies:** Module 1. Additionally requires the user to have manually seeded at least a
  handful of `studio-brain/design-dna/` notes first — the studio has no taste before it has
  shipped work, so this can't be inferred; architecture spec §14 calls this out as a real
  prerequisite, not optional polish.
- **Completion criteria:** Decision Framework gets its second real workout on granular,
  non-concept-level choices (Hero A/B, video vs photo, dark vs light, animate or not).
- **Estimated scope:** 4 new thinking-mode reference files + Design DNA seed content.
- **Architectural impact:** First real use of `design-dna/` (currently empty by design). First
  time two visually-adjacent modes must stay clearly differentiated in the sequence (§9).

## Module 4 — Frontend Engineer + QA Subagents

**Status:** Planned

- **Objective:** Turn Production Planner's brief into real code, gated by Design Critique,
  Accessibility Review, and Performance Review subagents before delivery.
- **Dependencies:** Module 3 (needs a production-ready brief to consume).
- **Completion criteria:** A real client brief converts to working, reviewed frontend code without
  manual intervention between planning and code generation.
- **Estimated scope:** 1 code-generation subagent + 3 narrow review subagents.
- **Architectural impact:** First module that writes application code, not markdown. First use of
  existing generic design skills (premium-landing, ui-ux-pro-max, etc.) as execution tools whose
  output the studio always critiques, never accepts blindly (architecture spec §3).

## Module 5 — Studio Brain Learning Loop

**Status:** Planned (blocked on ≥1 completed real project via Modules 1-4)

- **Objective:** Knowledge Extraction subagent drafts candidate notes (with reasoning and evidence)
  into `studio-brain/experimental/`; the `brain-review` skill presents each to the user one at a
  time for approval before it moves to its permanent home — including manifesto-revision proposals
  when a project reveals something about the studio's own philosophy, not just a reusable pattern.
- **Dependencies:** Modules 1-4 — needs at least one real completed project to have anything worth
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
