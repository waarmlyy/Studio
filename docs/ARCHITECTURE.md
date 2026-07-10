# Architecture

Describes the Studio's **current, production** architecture — what is actually implemented and
running, not the full long-term design. The full target architecture and its rationale are frozen
in [`docs/superpowers/specs/2026-07-09-ai-design-studio-architecture-design.md`](superpowers/specs/2026-07-09-ai-design-studio-architecture-design.md)
and its companion [`docs/superpowers/specs/2026-07-09-studio-brain-specification.md`](superpowers/specs/2026-07-09-studio-brain-specification.md).
This file is a living summary; when the architecture changes, update this file and archive the
superseded decision in [`DECISIONS.md`](DECISIONS.md) — do not keep obsolete diagrams here.

## What exists today (v0.1.0 — Module 1)

```
ai-design-studio/                          (Claude Code plugin, .claude-plugin/plugin.json)
├── skills/
│   └── studio-orchestrator/
│       ├── SKILL.md                       (entry point — sequences the 4 modes below)
│       └── references/
│           ├── business-consultant.md     (thinking mode)
│           ├── discovery.md               (thinking mode)
│           ├── strategy.md                (thinking mode)
│           ├── creative-director.md       (thinking mode — invokes IGE, then evaluates)
│           ├── idea-generation-engine.md  (generative engine, invoked by creative-director.md)
│           ├── critical-reviewer.md       (Quality Layer — L1 after every mode, L2 after Creative Director)
│           └── decision-framework.md      (evaluative engine, invoked by Critical Reviewer L2)
├── studio-brain/                          (Obsidian-compatible vault; curated, read-only in Module 1)
│   ├── manifesto.md                       (singleton — studio identity/philosophy)
│   ├── principles/                        (8 seed notes + _index.md)
│   ├── decision-framework/
│   │   ├── criteria/                      (7 seed notes + _index.md)
│   │   └── project-types/                 (3 seed notes: local-service, saas, creative-agency + _index.md)
│   ├── inspiration/                       (2 seed notes — research library + _index.md)
│   └── _templates/                        (8 blank skeletons, one per note type)
├── project-workspace/                     (ephemeral, per client)
│   └── acme-plumbing/                     (canonical worked example — brief.md + concept.md)
└── scripts/
    └── validate_brain_note.py             (structural validator: frontmatter + required sections)
```

One orchestrator skill runs four thinking modes **in the main conversation thread, sharing full
context** (not as isolated subagents) — see [`DECISIONS.md`](DECISIONS.md) ADR-001 for why. Each
mode is a plain-markdown reference file the Orchestrator reads in sequence:

```
Business Consultant → Discovery → Strategy → Creative Director
                                                 │
                                                 ├─ Idea Generation Engine (generates 5-8 raw seeds)
                                                 └─ evaluation → Critical Reviewer L2 → Decision Framework
```

Critical Reviewer runs a lightweight self-check (Level 1) after every mode, and a deep multi-angle
review (Level 2, including the Anti-Template check) once Creative Director has narrowed the raw
seed batch to 2-3 concept candidates. Level 2 invokes the Decision Framework, which classifies the
project type, pulls that type's criterion weight profile, scores each candidate 1-5 per criterion,
and computes a weighted sum — a recommendation, not a mechanical highest-score pick.

Every mode consults Studio Brain content relevant to its `#stage` tag before reasoning, and cites
which principle informed a decision. Module 1 is **read-only** against the Brain — nothing is
written or promoted into it yet (that path is Module 5).

All Brain and project-workspace paths inside skill content are prefixed with
`${CLAUDE_PLUGIN_ROOT}` — required because Claude Code resolves bare relative paths against the
individual skill's own directory, not the plugin root (discovered via live plugin testing before
v0.1.0 shipped; see [`DECISIONS.md`](DECISIONS.md) ADR-008).

**Brain reads are index-first, not folder scans.** Every Brain folder with real content
(`principles/`, `inspiration/`, `decision-framework/criteria/`, `decision-framework/project-types/`)
has a hand-maintained `_index.md` — a lightweight table (id/title/tags/summary/when-to-use/related)
a mode reads first to decide which full notes are actually relevant, instead of opening every note
in the folder. Modes open a full note only for entries the index says are relevant. `_index.md`
files are plain markdown, hand-authored (no generator script, no database, no search engine — see
[`DECISIONS.md`](DECISIONS.md) ADR-011); they are derived from the full notes and can drift stale,
which is tracked as known risk in `PROJECT_STATUS.md`. New Brain categories seeded with real
content (e.g. Design DNA in Module 3) should get their own `_index.md` at that time, following the
same format. Decision Framework's own reads (`decision-framework.md`) are unaffected — they're
already targeted single-file lookups by a name already known from `## Project Type Classification`
or the weight profile, not a filtered scan, so an index doesn't change their behavior.

**The Project Workspace Contract is a standalone document, not an implicit convention.**
[`PROJECT_WORKSPACE_CONTRACT.md`](PROJECT_WORKSPACE_CONTRACT.md) defines every section written into
`brief.md`/`concept.md` — owner, consumers, required/optional, expected format, validation rules.
This is the API between Thinking Modes; update it in the same change as any reference file edit
that changes what it reads or writes (see [`DECISIONS.md`](DECISIONS.md) ADR-012).

## Not yet implemented

Everything below is designed (architecture spec §3, §9, §12-13) but has no code/content yet. See
[`ROADMAP.md`](ROADMAP.md) for sequencing:

- Art Director, UX Architect, Visual Director, Production Planner thinking modes (Module 3)
- Any subagent — Website Audit crawler/competitor research (Module 2), Frontend Engineer, Design
  Critique / Accessibility / Performance review (Module 4), Knowledge Extraction (Module 5)
- `studio-brain/design-dna/` content — folder is empty by design; the studio has no taste before
  it has shipped work, and Idea Generation Engine is required to treat an empty folder as normal,
  not an error (verified in live testing)
- `studio-brain/experimental/` staging + `brain-review` promotion workflow (Module 5) — no writer
  exists yet, so nothing is ever written into approved Brain folders outside manual seeding
- MCP integrations (Figma, 21st.dev/Magic) — invoked later by Visual Director / Frontend Engineer

## Core mechanisms (stable, apply to every future module)

- **Studio Brain** — plain markdown + YAML frontmatter, Obsidian-compatible wikilinks. Storage,
  access, and visualization are deliberately decoupled (spec §11) so Obsidian is never a hard
  runtime dependency. Full taxonomy and lifecycle: Brain spec.
- **Tagging** — frontmatter fields are the source of truth; the `tags:` array mirrors every
  cross-cutting field (`#domain/*`, `#stage/*`, `#project-type/*`, `#status/*`) so Obsidian's tag
  pane stays useful (Brain spec §3). Validated by `scripts/validate_brain_note.py`; this rule has
  been the single most common defect class in Module 1 (see `CHANGELOG.md`).
- **Decision Framework** — one reusable weighted-scoring mechanism for any explicit design choice,
  not just concept selection; reused as-is by Module 3's granular decisions.
- **Growth model** — nothing enters the Brain's approved folders without a human approving it via
  the (not-yet-built) `brain-review` skill. Module 1 does not exercise this path at all.
