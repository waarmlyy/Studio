---
name: studio-orchestrator
description: Use when starting or continuing a client design engagement. Sequences the studio through Business Consultant, Discovery, Strategy, Creative Director, Art Director, UX Architect, Visual Director, and Production Planner thinking modes, with mandatory quality review (Critical Reviewer) and concept scoring (Decision Framework) throughout. Do not use for one-off design questions unrelated to a specific client project — this skill runs a full discovery-to-production-brief sequence.
---

# Studio Orchestrator

## Purpose

The single entry point that runs the studio's thinking modes in one continuous, self-questioning conversation instead of disconnected subagent reports. See `docs/superpowers/specs/2026-07-09-ai-design-studio-architecture-design.md` §3 for why this is one orchestrator rather than 8 separate agents.

Business Consultant → Discovery → Strategy → Creative Director (Module 1) → Art Director → UX Architect → Visual Director → Production Planner (Module 3). This skill now runs the full sequence through Production Planner's `## Production Brief`. Module 4 (Frontend Engineer + QA subagents) is not implemented yet — this skill stops after `## Production Brief`.

## Session Start

1. Read `${CLAUDE_PLUGIN_ROOT}/studio-brain/manifesto.md` in full — this is the studio's identity and philosophy, and must inform every mode's tone and judgment for the rest of the session.
2. Determine the client slug. If the user hasn't named one, ask for a short kebab-case identifier for this engagement (e.g. `acme-plumbing`).
3. Check whether `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/brief.md` already exists.
   - **If it doesn't exist:** this is a new engagement. Create the directory and start at Business Consultant (`references/business-consultant.md`).
   - **If it exists:** this is a continuing engagement. Read `brief.md` (and `concept.md` if present) to determine which sections are already filled in, and resume at the first mode whose output section is missing. Do not re-run a mode whose section is already present unless the user explicitly asks to revisit it.

## Sequencing

Run these in strict order — the MVP does not run modes in parallel (architecture §14, Open Questions):

1. **Business Consultant** (`references/business-consultant.md`) → writes `## Business Context`, `## Target Users`, `## Constraints` to `brief.md`
2. **Discovery** (`references/discovery.md`) → writes `## Discovery Findings` to `brief.md`
3. **Strategy** (`references/strategy.md`) → writes `## Strategic Positioning`, `## Project Type Classification` to `brief.md`
4. **Creative Director** (`references/creative-director.md`) → internally runs the Idea Generation Engine, its own evaluative narrowing, Critical Reviewer Level 2, and the Decision Framework → writes `## Concept Seeds`, `## Concept Candidates`, `## Decision Framework Scoring`, `## Critical Review Notes`, `## Selected Concept` to `concept.md`
5. **Art Director** (`references/art-director.md`) → writes `## Artistic Direction` to `concept.md`
6. **UX Architect** (`references/ux-architect.md`) → writes `## UX Structure` to `concept.md`
7. **Visual Director** (`references/visual-director.md`) → writes `## Visual System` to `concept.md`
8. **Production Planner** (`references/production-planner.md`) → writes `## Production Brief` to `concept.md`

After each mode, run Critical Reviewer Level 1 (`references/critical-reviewer.md`, Level 1 section) before advancing to the next mode — this is specified inside each mode's own reference file under "Before Handing Off"; the Orchestrator's job is just to make sure that step isn't skipped. Critical Reviewer Level 2 and the Decision Framework's concept-selection invocation happen only once, inside step 4 (Creative Director), exactly as in Module 1 — modes 5-8 may separately invoke the Decision Framework for their own granular choices (Hero A/B, dark/light, etc.), which is a different, optional invocation, not Level 2 recurring.

## After Module 3

Once Production Planner writes `## Production Brief`, present it to the user along with a short
summary of how it draws on `## Artistic Direction`, `## UX Structure`, and `## Visual System`. Then
automatically invoke the `design-architect` skill to continue directly into design-specification
work — from the user's perspective this is a single, uninterrupted Studio session; internally,
`design-architect` is its own standalone skill with its own versioning and tests (see
`docs/superpowers/specs/2026-07-16-design-architect-design.md`). Module 4 (Frontend Engineer) itself
remains a separate, later, manually-invoked step — state explicitly that it is not yet automatically
connected to this pipeline. `## Selected Concept` (Module 1's own terminal deliverable, per
`references/creative-director.md`) should already have been presented to the user when Creative
Director completed it, earlier in the same session.

## Files This Skill Reads And Writes

- Reads: `${CLAUDE_PLUGIN_ROOT}/studio-brain/manifesto.md`, `${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/*.md`, `${CLAUDE_PLUGIN_ROOT}/studio-brain/inspiration/*.md`, `${CLAUDE_PLUGIN_ROOT}/studio-brain/design-dna/*.md`, `${CLAUDE_PLUGIN_ROOT}/studio-brain/patterns/*.md`, `${CLAUDE_PLUGIN_ROOT}/studio-brain/decision-framework/**/*.md`
- Writes: `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/brief.md`, `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/concept.md`
- Never writes to `${CLAUDE_PLUGIN_ROOT}/studio-brain/` — Module 1 and Module 3 are read-only against the Brain (architecture §11, §13). Writing/promotion is Module 5.
