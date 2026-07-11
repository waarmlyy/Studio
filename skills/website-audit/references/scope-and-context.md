# Stage 1 — Scope & Context

## Purpose

Bootstraps the audit run and determines what it covers, before any acquisition or reasoning
happens. The only stage where Standalone vs. Engagement entry points differ (design spec §2, §4).

## When This Runs

First stage of every Website Audit run, immediately after the Orchestrator (`SKILL.md`) has
determined the entry point.

## Process

**Step 1 — resolve entry point and inputs.**
- **Standalone Audit:** no existing engagement. If the user hasn't given a workspace slug, ask for
  a short kebab-case one. Bootstrap `${CLAUDE_PLUGIN_ROOT}/project-workspace/<slug>/` directly if
  it doesn't exist — `brief.md`/`concept.md` are never created or required for a standalone audit
  (design spec §2). Ask the user directly for project type and, if they have one, a Design DNA
  reference.
- **Engagement Audit:** invoked from inside an existing
  `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/` that already has `brief.md`. Read
  `## Project Type Classification` from `brief.md` for project type, and check
  `${CLAUDE_PLUGIN_ROOT}/studio-brain/design-dna/` for a relevant reference, instead of asking.

**Step 2 — create the audit run directory.** Compute `<audit-id>` as `YYYY-MM-DD-HHMMSS` (local
time, sortable, unique per run — design spec §3.4). Create
`${CLAUDE_PLUGIN_ROOT}/project-workspace/<slug>/audits/<audit-id>/`.

**Step 3 — determine scope.** Ask (or infer from context, for an Engagement Audit) whether this is
a full multi-dimensional review (business clarity, positioning, UX, UI, hierarchy, typography,
spacing, color, accessibility, responsiveness, trust, conversion, branding, content, SEO,
performance, interaction, motion, consistency — design spec §1) or a narrower ask, and record which.

**Step 4 — determine competitor scope.** Ask whether competitor comparison is in scope. If yes, ask
for explicit competitor URLs — never discover or guess them (design spec §3.2). For each competitor
URL, assign a short kebab-case slug (derived from the domain, e.g. `rival.example` → `rival`;
disambiguate collisions with `-2`, `-3`, ...) and a human-readable display name. The display name
is used later for `### Competitor: <name>` in `## Observations` and must match `Competitors
included:` in `## Scope & Context` exactly — see
`docs/PROJECT_WORKSPACE_CONTRACT.md` § `## Scope & Context`. Keep the URL, slug, and display name
together for the rest of the run — Acquisition needs the URL and slug, Stage 2/4 need the display
name.

## Output

Held in the shared conversation context (not written to a file — Stage 4 is `report.md`'s sole
writer, design spec §4). Produces, for the rest of the run:
- Entry point (Standalone or Engagement)
- Target: URL, or source type + description for image-first
- Project type
- Audit scope (full or narrowed, with description if narrowed)
- Competitor list: zero or more `{url, slug, display_name}` triples

## Consumes

- `brief.md`'s `## Project Type Classification` (Engagement Audit only)
- `studio-brain/design-dna/` (Engagement Audit only, if non-empty)

## Produces

- The run context above, consumed directly by the Orchestrator's Acquisition step (`SKILL.md`) and
  by Stage 2, Stage 3, Stage 4
- Eventually written into `report.md`'s `## Scope & Context` by Stage 4
