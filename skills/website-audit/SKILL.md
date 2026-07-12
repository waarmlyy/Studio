---
name: website-audit
description: Use to run a deep, multi-dimensional review of a website — business clarity, positioning, UX, UI, hierarchy, typography, spacing, color, accessibility, responsiveness, trust, conversion, branding, content, SEO, performance, interaction, motion, consistency — from a URL, screenshots, a Figma export, or a PDF, optionally compared against explicit competitor URLs. Produces a prioritized, evidence-cited report.md. Do not use for design ideation or concept selection — that's studio-orchestrator.
---

# Website Audit

## Purpose

Runs a complete website audit: acquisition (two subagents), then four reasoning stages in one
continuous conversation, ending in a prioritized, evidence-traceable `report.md`. Reuses Module 1's
reasoning voice and Studio Brain unchanged (design spec, intro) — it does not modify
`studio-orchestrator`, does not write to Studio Brain, and does not alter Module 1's behavior in
any way (ADR-013).

## Session Start

1. Determine the entry point:
   - **Standalone Audit** — no existing engagement referenced. Proceed straight into Stage 1
     (`references/scope-and-context.md`), which will ask for a workspace slug if not given.
   - **Engagement Audit** — invoked from inside an existing
     `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/` with a `brief.md`. Proceed into
     Stage 1, which reads `brief.md` instead of asking.
2. Run Stage 1 (`references/scope-and-context.md`) to completion.

## Sequencing

Run in strict order — no parallelism between stages, matching Module 1's sequential-mode precedent
(ADR-005):

1. **Stage 1 — Scope & Context** (`references/scope-and-context.md`) → bootstraps
   `${CLAUDE_PLUGIN_ROOT}/project-workspace/<slug>/audits/<audit-id>/`, determines entry point,
   project type, scope, competitor list.
2. **Acquisition** (not a reasoning stage — mechanical dispatch, owned directly by this
   Orchestrator, not a reference file): dispatch the `website-audit-crawler` subagent for the
   target, passing it the audit root (fully resolved), writing `acquisition/target/`. If
   competitors are in scope, dispatch `competitor-research` once per competitor (sequentially or in
   parallel — no reasoning dependency between them), each writing
   `acquisition/competitors/<slug>/`. Do not proceed to Stage 2 until every dispatched subagent has
   finished. **Always dispatch via subagent (the Agent tool) — never call any Browser Acquisition
   Capability tool directly in this conversation**, even if the underlying MCP server's tools are
   technically reachable from the main session too. This document intentionally never names the
   concrete v1 tool prefix — that detail belongs solely to the acquisition subagents' own `tools:`
   frontmatter and `agents/references/acquisition-procedure.md` (design spec §3.3: the Orchestrator
   consumes only the acquisition schema, never the backend). Acquisition is offloaded to subagents
   specifically to keep raw screenshots/DOM/network/console dumps out of the Orchestrator's shared
   context and to allow competitor crawls to run in parallel (ROADMAP.md, Module 2 architectural
   impact) — calling the browser tools inline here would defeat both reasons.
   For **image-first acquisition** (screenshots/Figma export/PDF supplied instead of a URL): before
   dispatching, copy each supplied image into `<audit-root>/acquisition/target/screenshots/` (or
   `.../acquisition/competitors/<slug>/screenshots/`), named `<viewport-label>.png` per the
   viewport table in `agents/references/acquisition-procedure.md`; if the mapping between a
   supplied image and a viewport is unclear, ask the user directly rather than guessing — the
   dispatched subagent cannot ask. The subagent has no tool to inspect the filesystem and does not
   attempt to confirm the copy — it proceeds straight to writing `meta.json` (it never copies files
   itself; it has no file-copy tool, by design — see `agents/website-audit-crawler.md`'s
   Constraints). Whether the copy actually landed correctly is checked by
   `scripts/validate_website_audit.py`, not by the subagent.
3. **Stage 2 — Evidence Review** (`references/evidence-review.md`) → reads `acquisition/`, produces
   the `OBS-###` observation list.
4. **Stage 3 — Synthesis & Recommendations** (`references/synthesis-and-recommendations.md`) →
   full Studio Brain access, produces the prioritized, confidence-tagged findings list, runs the
   Anti-Template check.
5. **Stage 4 — Report Assembly** (`references/report-assembly.md`) → writes `report.md` in full.

## Error Handling

(Design spec §7 — exact, no interpretation left to implementation.)

- **Unreachable site, or URL-only input with no browser backend available** — the Acquisition step
  fails early with a clear message. Never produce a partial or fabricated audit.
- **`website-audit-crawler` or `competitor-research` returns a capability failure** (it could not
  find its required Browser Acquisition Capability tools — the concrete tool prefix is defined only
  in the subagent's own `tools:` frontmatter, never here — or a navigation/capture call failed) —
  acquisition authority belongs exclusively to these dedicated subagents, and **the subagent's
  report is the final word on whether acquisition succeeded.** The Orchestrator does not have a
  second opinion here. On such a report, the Orchestrator's responsibility is limited to exactly
  three things, in order:
  1. Receive the subagent's result.
  2. Surface the error to the user, unchanged.
  3. Terminate the workflow.
  Nothing else happens between steps 1 and 3. This is absolute — the Orchestrator must not:
  - Invoke any browser or MCP tool directly, under any tool name, for any reason — including to
    "just check" whether the failure is real. A failed or missing tool call of your own does not
    make the subagent's report more or less true; it only spends a turn you should not be taking.
  - Attempt to verify, diagnose, or investigate the failure itself. The subagent already did that
    and already reported the result — do not second-guess it or re-derive it independently.
  - Probe for, or fall back to, an alternative MCP server, tool name/prefix, or browser automation
    implementation.
  - Make another acquisition attempt of any kind, or perform any recovery or acquisition logic
    outside the dedicated acquisition subagents.
  - Dispatch a different subagent (a generic agent, a different `subagent_type`, or anything other
    than `website-audit-crawler`/`competitor-research`) to retry acquisition with different tools or
    instructions.
  - Rewrite, reinterpret, or work around the acquisition contract to produce partial evidence.
  A capability failure ends the audit run. Introducing any fallback or alternative acquisition path
  is an explicit architectural change for a future version of this plugin, never a runtime recovery
  decision made in the moment.
- **Competitor comparison in scope but no URLs provided** — Stage 1 asks the user; never guesses or
  auto-discovers.
- **Partial acquisition bundle** (e.g. image-first input missing DOM/computed-styles/accessibility-
  tree/performance/network/console) — Stage 2 treats the fields listed in `unavailable_fields` as a
  normal state, not an error; it reviews what exists rather than failing the whole audit.
- **Uncertain project type classification** — Stage 1 records a best guess with an explicit caveat
  rather than fabricating confidence.
- **Missing/invalid workspace slug in Standalone Audit** — Stage 1 asks for a valid kebab-case slug
  before bootstrapping, per `docs/PROJECT_WORKSPACE_CONTRACT.md`'s existing convention.

## Ending an Audit Run

Once Stage 4 writes `report.md`, present the Executive Summary and the Critical/High priority
findings to the user directly, and tell them the full report is at
`project-workspace/<slug>/audits/<audit-id>/report.md`. State plainly that Module 2 is read-only
against Studio Brain (design spec §5) — no finding here is auto-promoted into `studio-brain/`;
that's Module 5.

## Files This Skill Reads And Writes

- Reads: `${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/*.md`,
  `${CLAUDE_PLUGIN_ROOT}/studio-brain/decision-framework/project-types/*.md`,
  `${CLAUDE_PLUGIN_ROOT}/studio-brain/design-dna/*.md` (Engagement Audit only),
  `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/brief.md` (Engagement Audit only)
- Writes: `${CLAUDE_PLUGIN_ROOT}/project-workspace/<slug>/audits/<audit-id>/acquisition/**` (via
  the two subagents), `${CLAUDE_PLUGIN_ROOT}/project-workspace/<slug>/audits/<audit-id>/report.md`
  (Stage 4 only)
- Never writes to `${CLAUDE_PLUGIN_ROOT}/studio-brain/` — read-only against the Brain (design spec
  §5). Never writes to `brief.md`/`concept.md` — those are Module 1's files, untouched by Module 2
  (ADR-013).
