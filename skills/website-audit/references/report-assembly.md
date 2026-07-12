# Stage 4 — Report Assembly

## Purpose

The sole writer of `report.md`. Assembles Stages 1–3's in-context output into the final, frozen
deliverable in one pass (design spec §4, §5) — unlike `brief.md`/`concept.md` in Module 1, no
earlier stage appends to this file directly.

## When This Runs

After Stage 3 has produced the complete, prioritized, confidence-tagged findings list.

## Process

**Step 1 — write `## Scope & Context`.** Transcribe Stage 1's output into the exact format defined
in `docs/PROJECT_WORKSPACE_CONTRACT.md` § `## Scope & Context`. `Competitors included:` must use
the exact same display names Stage 1 assigned and Stage 2/3 used — this is what the structural
validator cross-checks against `## Observations`'s `### Competitor:` subsections.

**Step 2 — write `## Observations`.** Transcribe Stage 2's `OBS-###` list verbatim, grouped
`### Target` then `### Competitor: <name>` per competitor, in the exact format defined in
`docs/PROJECT_WORKSPACE_CONTRACT.md` § `## Observations`. Do not edit, soften, or drop an
observation — Stage 4 assembles, it does not re-review.

**Step 3 — write `## Recommendations`.** Transcribe Stage 3's findings, grouped under the four
fixed priority headings `### Critical`, `### High`, `### Medium`, `### Low` in that order (a
priority with no findings still gets its heading, followed by `None.`), in the exact format defined
in `docs/PROJECT_WORKSPACE_CONTRACT.md` § `## Recommendations`.

**Step 4 — write `## Executive Summary` last.** Using everything above (now written), write a short
prose summary: the headline finding, the overall state of the site, and the top 3–5 priorities by
name. This is written last but placed first in the file (design spec §4).

**Step 5 — assemble in order.** Write `report.md` with sections in this exact order: `##
Executive Summary`, `## Scope & Context`, `## Observations`, `## Recommendations`.

## Output

`${CLAUDE_PLUGIN_ROOT}/project-workspace/<slug>/audits/<audit-id>/report.md` — created once, in
full, never edited in place afterward (design spec §5). Re-running the same audit later creates a
new `<audit-id>` folder, not an edit to this one.

## Consumes

- Stage 1's scope/context output
- Stage 2's `OBS-###` observation list
- Stage 3's prioritized, confidence-tagged findings list

## Produces

- `report.md`, the audit run's final deliverable, presented to the user by the Orchestrator
  (`SKILL.md`)
