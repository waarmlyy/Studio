# Changelog

All notable changes to the AI Design Studio. Format loosely follows [Keep a Changelog](https://keepachangelog.com/);
versioning follows [Semantic Versioning](https://semver.org/).

## v0.1.1 — Studio Core (Module 1, Frozen) — 2026-07-10

Pre-freeze hardening pass, driven by an independent audit (external Staff Engineer perspective,
full repository re-read, no defensiveness toward prior decisions). The audit found no Critical
issues; two of its findings were addressed before freezing, everything else was kept as tracked
Technical Debt (`PROJECT_STATUS.md`) rather than acted on, per explicit scope instruction.

### Added

- `_index.md` in `studio-brain/principles/`, `studio-brain/inspiration/`,
  `studio-brain/decision-framework/criteria/`, `studio-brain/decision-framework/project-types/` —
  lightweight markdown tables (id/title/tags/summary/when-to-use/related) so Brain reads no longer
  require opening every note in a folder. Hand-maintained, no generator, no database, no search
  engine.
- `docs/PROJECT_WORKSPACE_CONTRACT.md` — canonical owner/consumers/format/validation-rules contract
  for every `brief.md`/`concept.md` section, replacing implicit convention scattered across 7
  reference files.

### Changed

- `business-consultant.md`, `discovery.md`, `strategy.md`, `creative-director.md`,
  `idea-generation-engine.md` — Brain-read instructions now consult the relevant folder's
  `_index.md` first and open full notes only for relevant entries, instead of scanning the whole
  folder. `decision-framework.md` and `critical-reviewer.md` were left unchanged — their reads were
  already targeted single-file lookups by a known name, not a filtered scan.

### Fixed

- Documented (without changing reference-file content) a real but harmless ordering inconsistency
  between `SKILL.md`'s Sequencing summary and the actual dependency graph of `## Decision Framework
  Scoring` vs. `## Critical Review Notes` — found while writing the Project Workspace Contract; see
  that document's "Ordering note" and `DECISIONS.md` ADR-012.

### Known Issues

Everything the audit found beyond the two items above remains open, tracked in
`PROJECT_STATUS.md` Technical Debt, prioritized High/Medium/Low. Notably: no tag-mirroring
validator check, no CI, no README.md, unenforced Decision-Framework weights↔criteria-id string
coupling, inconsistent use of structured relationship frontmatter fields, no mid-mode
interruption/resume handling, and Module 4's subagent-Orchestrator reintegration is undesigned.
None of these block freezing Module 1 — none were assessed as Critical.

---

## v0.1.0 — Studio Core (Module 1 Complete) — 2026-07-10

### Added

- Claude Code plugin scaffold (`.claude-plugin/plugin.json`, `ai-design-studio`).
- `skills/studio-orchestrator/SKILL.md` — the single entry point sequencing four thinking modes in
  one continuous conversation.
- Four thinking-mode reference files: `business-consultant.md`, `discovery.md`, `strategy.md`,
  `creative-director.md`.
- Quality Layer: `critical-reviewer.md` (Level 1 lightweight self-check after every mode; Level 2
  deep multi-angle review, including the Anti-Template check, before Art Director).
- Two engines Creative Director invokes internally: `idea-generation-engine.md` (generative, 5-8
  raw concept seeds) and `decision-framework.md` (evaluative, weighted-sum scoring).
- Studio Brain seed content: `manifesto.md` (singleton), 8 Principle notes, 7 Decision Framework
  Criterion notes, 3 Project Type Profiles (local-service, saas, creative-agency), 2 Inspiration
  Reference notes (Linear.app, Pentagram), 8 blank note-type templates.
- `scripts/validate_brain_note.py` — stdlib-only structural validator (frontmatter keys + required
  body sections) for every Brain note and skill reference file.
- `project-workspace/acme-plumbing/` — canonical worked example (`brief.md`, `concept.md`)
  demonstrating a full Module 1 session end to end.
- `docs/` — this documentation set (`PROJECT_STATUS.md`, `ROADMAP.md`, `ARCHITECTURE.md`,
  `DECISIONS.md`, `CHANGELOG.md`, `releases/v0.1.0.md`).

### Fixed

- **Path resolution:** every `studio-brain/` and `project-workspace/` reference inside skill
  content was prefixed with `${CLAUDE_PLUGIN_ROOT}/` after live-plugin testing showed Claude Code
  resolves bare relative paths against the skill's own directory, not the plugin root — the first
  live run silently failed to load any real Studio Brain content as a result. See
  [`DECISIONS.md`](DECISIONS.md) ADR-008.
- **Output-template over-fix:** one line inside `decision-framework.md`'s literal output template
  (copied verbatim into every client's `concept.md`) had been incorrectly given the
  `${CLAUDE_PLUGIN_ROOT}` prefix by the bulk fix above; reverted so the token never leaks into a
  client deliverable as unexpanded text.
- **Tag-mirroring (Brain spec §3), four instances:** `P-006` and both Inspiration notes were
  missing `#project-type/*` tags that should have mirrored their `project_types:` frontmatter;
  both Inspiration notes were separately found missing `#status/approved` during post-merge
  validation on `master`. See [`DECISIONS.md`](DECISIONS.md) ADR-004.

### Changed

- N/A (first release).

### Removed

- N/A (first release).

### Known Issues

- `scripts/validate_brain_note.py` does not check tag-mirroring (Brain spec §3) automatically —
  all four instances above were caught by manual/ad hoc review, not the validator. Tracked as
  technical debt; see `PROJECT_STATUS.md`.
- `studio-brain/design-dna/` ships empty by design (Module 3 prerequisite, not a Module 1 gap).
- No subagents exist yet (by design — Module 1's architecture has none; first subagent arrives in
  Module 2).
- Studio Brain is read-only in Module 1; no write/promotion path exists until Module 5.
