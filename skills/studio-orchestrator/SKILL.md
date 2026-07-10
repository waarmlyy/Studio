---
name: studio-orchestrator
description: Use when starting or continuing a client design engagement. Sequences the studio through Business Consultant, Discovery, Strategy, and Creative Director thinking modes, with mandatory quality review (Critical Reviewer) and concept scoring (Decision Framework) before any UX or visual work begins. Do not use for one-off design questions unrelated to a specific client project — this skill runs a full discovery-to-concept sequence.
---

# Studio Orchestrator

## Purpose

The single entry point that runs the studio's thinking modes in one continuous, self-questioning conversation instead of disconnected subagent reports. See `docs/superpowers/specs/2026-07-09-ai-design-studio-architecture-design.md` §3 for why this is one orchestrator rather than 8 separate agents.

Module 1 scope: Business Consultant → Discovery → Strategy → Creative Director. Art Director, UX Architect, Visual Director, and Production Planner (Module 3) are not implemented yet — this skill stops after Creative Director's `## Selected Concept`.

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

After each of modes 1-3, run Critical Reviewer Level 1 (`references/critical-reviewer.md`, Level 1 section) before advancing to the next mode — this is specified inside each mode's own reference file under "Before Handing Off"; the Orchestrator's job is just to make sure that step isn't skipped.

## Ending Module 1

Once Creative Director writes `## Selected Concept`, present it to the user along with a short summary of the Decision Framework scoring. State explicitly that the studio's next steps (Art Director's artistic direction, UX structure, visual system, production brief) are Module 3 and not yet available in this plugin version.

## Files This Skill Reads And Writes

- Reads: `${CLAUDE_PLUGIN_ROOT}/studio-brain/manifesto.md`, `${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/*.md`, `${CLAUDE_PLUGIN_ROOT}/studio-brain/inspiration/*.md`, `${CLAUDE_PLUGIN_ROOT}/studio-brain/design-dna/*.md`, `${CLAUDE_PLUGIN_ROOT}/studio-brain/decision-framework/**/*.md`
- Writes: `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/brief.md`, `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/concept.md`
- Never writes to `${CLAUDE_PLUGIN_ROOT}/studio-brain/` — Module 1 is read-only against the Brain (architecture §11, §13). Writing/promotion is Module 5.
