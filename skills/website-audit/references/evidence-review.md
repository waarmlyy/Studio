# Stage 2 — Evidence Review

## Purpose

Turn the raw `acquisition/` bundle into objective, traceable observations — no judgments, no
priorities, no recommendations (design spec §4). This is the boundary between acquisition (never
interprets) and synthesis (Stage 3, interprets).

## When This Runs

After the Orchestrator's Acquisition step has produced `acquisition/target/` and, if in scope,
`acquisition/competitors/<slug>/` for each competitor.

## Process

**Step 1 — read acquisition, target first.** Open every file in `acquisition/target/` not listed in
its `unavailable_fields`. Then repeat for each competitor's `acquisition/competitors/<slug>/`, in
the order they were listed in Stage 1.

Not fully Brain-blind: carry forward project type, Design DNA reference, and audit scope from
Stage 1 — these shape what counts as a relevant observation (design spec §4). Do **not** read
`${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/`, `${CLAUDE_PLUGIN_ROOT}/studio-brain/inspiration/`,
or the Decision Framework — that's Stage 3's job.

**Step 2 — write objective observations.** For each noteworthy thing found in the acquisition data,
write one observation: what was observed, stated as fact, with zero judgment language ("is",
"measures", "shows" — never "is bad", "should", "poorly"). Assign it the next sequential ID —
`OBS-001`, `OBS-002`, ... — unique across the whole run, target first then competitors in Stage 1's
listed order (design spec §4). Cite the specific acquisition artifact(s) the observation is based
on, as a `Source:` line (exact format: `docs/PROJECT_WORKSPACE_CONTRACT.md` § `## Observations`).
An observation with no traceable source is not written down — if you can't point to the exact file
(and, where relevant, the exact element/metric within it), it isn't an observation, it's a guess.

**Step 3 — cover the full scope.** Walk the acquisition data with the 19 audit dimensions from
design spec §1 in mind (business clarity, positioning, UX, UI, hierarchy, typography, spacing,
color, accessibility, responsiveness, trust, conversion, branding, content, SEO, performance,
interaction, motion, consistency) — or the narrowed subset from Stage 1 if scope was narrowed. Not
every dimension will have a corresponding acquisition field (e.g. business clarity/positioning read
from screenshots and DOM copy, not a dedicated JSON file) — read what's actually observable from
the available evidence for each, and skip a dimension only when the acquisition bundle genuinely
has nothing observable for it.

## Output

Held in the shared conversation context. A list of `OBS-###` observations, each with its
description and `Source:` citation(s), grouped by site (target, then each competitor by display
name).

## Consumes

- `acquisition/target/*` and `acquisition/competitors/<slug>/*` (all non-unavailable-flagged files)
- Project type, Design DNA reference, audit scope (from Stage 1)

## Produces

- The `OBS-###` observation list, consumed by Stage 3 (maps observations to recommendations) and
  Stage 4 (transcribes verbatim into `report.md`'s `## Observations`)
