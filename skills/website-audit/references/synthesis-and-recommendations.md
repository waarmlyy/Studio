# Stage 3 — Synthesis & Recommendations

## Purpose

Turn Stage 2's objective observations into prioritized, principle-grounded recommendations — the
only stage in Website Audit with full Studio Brain access (design spec §4).

## When This Runs

After Stage 2 has produced the complete `OBS-###` observation list for the target and every
competitor in scope.

## Consult Studio Brain

Read `${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/_index.md` and filter to rows relevant to the
observations at hand (not limited to one `#stage` tag, unlike Module 1's modes — an audit can touch
any principle); open full notes (`P-###-slug.md`) only for the ones that turn out relevant. Also
read `${CLAUDE_PLUGIN_ROOT}/studio-brain/decision-framework/project-types/` for the project type
identified in Stage 1, to know which dimensions matter most for this kind of project.

## Process

**Step 1 — map observations to findings.** For each observation (or cluster of related
observations) that warrants a recommendation, draft a finding: what's wrong, why, user impact,
business impact, how to fix it, and which Studio Brain principle(s) it maps to. Not every
observation needs a recommendation — a neutral or positive observation can stay just an
observation.

**Step 2 — prioritize by Impact × Effort.** Assign each finding a priority — Critical, High,
Medium, or Low — using Impact × Effort, not the Decision Framework (design spec §4: an audit has a
fixed list of findings to prioritize, not alternative candidates to choose between, so the Decision
Framework's comparative scoring doesn't apply here).

**Step 3 — assign Confidence, independent of priority.** For each finding, assign:
- **High** — directly verifiable from acquisition data alone (failed contrast ratio, missing alt
  text, broken link, a metric over a stated threshold).
- **Medium** — evidence-based but requires interpretation against a principle or convention (e.g.
  visual hierarchy is unclear).
- **Low** — a judgment call reasonable practitioners could disagree on (e.g. tone feels off-brand).

Confidence and priority are independent axes (design spec §4) — a Critical-priority issue can be
High or Medium confidence; a Low-priority polish item can still be High confidence. Do not infer
one from the other.

**Step 4 — cite evidence.** Every finding records a `Based on:` line listing the `OBS-###` ID(s) it
draws on (exact format: `docs/PROJECT_WORKSPACE_CONTRACT.md` § `## Recommendations`). A finding
with no `Based on:` observation is not written down — same evidence discipline as Stage 2's
observations.

**Step 5 — run the Anti-Template check.** Reused from Module 1's Critical Reviewer / Idea
Generation Engine philosophy (architecture spec §6/§5) — run it against the *recommendations*, not
the raw observations: does the set of recommendations feel generic, or does it reflect what's
actually specific about this site and its real competitors? If a recommendation could apply to any
site in the category, say so and sharpen it or drop it.

## Output

Held in the shared conversation context. A list of findings, each with what's-wrong / why / user
impact / business impact / how-to-fix / principle(s) / `Based on:` OBS IDs / `Confidence:`, grouped
by priority (Critical / High / Medium / Low).

## Consumes

- The `OBS-###` observation list (Stage 2)
- Project type, audit scope (Stage 1)
- `studio-brain/principles/`, `studio-brain/decision-framework/project-types/`

## Produces

- The prioritized, confidence-tagged findings list, consumed by Stage 4 (transcribed into
  `report.md`'s `## Recommendations`)
