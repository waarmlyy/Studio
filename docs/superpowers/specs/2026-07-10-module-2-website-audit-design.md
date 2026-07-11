# Module 2 — Website Audit: Design Spec

Status: draft, pending user review
Date: 2026-07-10
Scope: full design for Module 2 (architecture spec §12 scoped it only at a high level; this
document is its own spec → plan → implementation cycle, per that section's own note).
Depends on: Module 1, frozen at `v0.1.1`. Read-only with respect to Module 1 and Studio Brain —
see §9.
Companions:
[2026-07-09-ai-design-studio-architecture-design.md](./2026-07-09-ai-design-studio-architecture-design.md)
§12, [PROJECT_WORKSPACE_CONTRACT.md](../../PROJECT_WORKSPACE_CONTRACT.md)

## 1. Purpose & Scope

Input: a URL, screenshots, a Figma export, or a PDF. Output: a deep, multi-dimensional review
covering business clarity, positioning, UX, UI, hierarchy, typography, spacing, color,
accessibility, responsiveness, trust, conversion, branding, content, SEO, performance,
interaction, motion, and consistency. For every finding: what's wrong, why, user impact, business
impact, how to fix it, priority.

Module 2 is the first module to introduce subagents. It reuses Module 1's reasoning voice and
Studio Brain unchanged — it does not invent its own judgment layer, and per the post-freeze
governance policy (ADR-013) it does not modify Module 1's Orchestrator, Studio Brain taxonomy, or
`_index.md` mechanism. Where Module 2 needs something Module 1 doesn't provide (e.g. a contract
for a new file type), it extends additively rather than altering existing behavior — detailed in
§9.

## 2. Two Entry Points, One Pipeline

Website Audit supports two ways in, converging into the identical internal workflow after
bootstrap:

- **Standalone Audit** — no existing client engagement. The user supplies a URL/images and,
  if not given, the Orchestrator asks for a short kebab-case workspace slug. Stage 1 bootstraps
  `project-workspace/<slug>/` directly — `brief.md`/`concept.md` are never created or required.
  Project type and Design DNA are asked for directly, since there's no engagement history to read
  them from.
- **Engagement Audit** — invoked from within an existing `project-workspace/<client-slug>/` that
  already has `brief.md`/`concept.md`. Stage 1 reads those files to populate project type, Design
  DNA reference, and scope automatically instead of asking.

The only difference between the two is how Stage 1 populates its inputs. Stages 2–4, the
acquisition subagents, the output schema, and the report contract are identical regardless of
entry point — there is exactly one audit pipeline, never two implementations to maintain.

Standalone workspaces are first-class and permanent, not temporary scratch space — they persist
under `project-workspace/<slug>/` exactly like engagement workspaces and can later be converted
into a full engagement (a future `brief.md` added to the same slug) without any migration step.

## 3. Acquisition Layer

Two subagents, both acquisition-only: they produce observations, never conclusions, never touch
Studio Brain, and never make business or UX judgments. This mirrors ADR-001's reasoning for a
single Orchestrator — subagents lose shared context, so all interpretation stays centralized in
the Website Audit Orchestrator skill (§4).

### 3.1 Website Audit Crawler

Given a URL or a set of images/Figma export/PDF, produces a normalized acquisition bundle (§3.5)
for one site. This is intentionally the *only* acquisition subagent for anything web-page-shaped
in v1 — accessibility, performance, SEO signals, etc. are all fields inside its single output, not
separate subagents. Splitting it later, if a real technical constraint demands it, is far cheaper
than merging several subagents back into one, so v1 stays minimal on purpose.

### 3.2 Competitor Research

Given a list of explicit competitor URLs, runs the same acquisition process per competitor and
returns one observation-set per competitor — never a pre-merged or synthesized comparison. Cross-
site synthesis is a reasoning task and belongs exclusively to Stage 3 (§4).

Competitor sourcing is deterministic in v1: only URLs the user explicitly provides. There is no
automatic competitor discovery. If a comparison is in scope but no URLs are available, the
Orchestrator asks the user for them rather than guessing. An independent "Discover Competitors"
acquisition subagent may be added later, but it stays decoupled from the analysis workflow — it
would only ever produce a list of URLs for the user to confirm, never feed competitor data
directly into Stage 2.

### 3.3 Browser Acquisition Capability

Website Audit depends on an abstract **Browser Acquisition Capability**, not on any specific
technology. The capability is defined by what it must produce, not by how:

- screenshots (across a defined set of viewports)
- DOM snapshot
- computed styles
- accessibility tree
- performance metrics
- network log
- console log

Any backend that can produce these — Chrome DevTools MCP, Claude-in-Chrome, a Playwright-based
implementation, or a future integration — is interchangeable. The Crawler subagent is the only
component that knows which backend is in use; the Orchestrator and every reasoning stage consume
only the documented acquisition schema (§3.5) and never know or care which backend produced it.

**Image-first path.** When screenshots, a Figma export, or a PDF are supplied directly (no live
URL, or a URL the user doesn't want crawled live), the Crawler skips the browser entirely and
builds the acquisition bundle from the supplied images. Fields a browser could produce but images
cannot — DOM snapshot, network log, console log — are explicitly marked unavailable in that
bundle's metadata rather than fabricated or silently omitted. Both paths converge into the exact
same normalized schema and the exact same Stage 2 onward pipeline.

**Degradation rules** (exact, no interpretation left to implementation):
- If screenshots, a Figma export, or a PDF are provided, continue with image-based acquisition.
- If only a URL is provided and no browser backend is available, fail early with a clear message
  explaining that browser acquisition is unavailable. Website Audit never silently produces a
  partial or fabricated audit in this case.

### 3.4 Acquisition Directory Is an API Contract

`acquisition/` is a documented schema, not an implementation detail of whichever subagent wrote
it. Layout, per audit run:

```
project-workspace/<slug>/audits/<audit-id>/
  acquisition/
    target/
      meta.json           # url or source type, backend used (or "image-based"), timestamp, viewports
      screenshots/
      dom.html             # omitted + flagged unavailable in meta.json for image-first acquisitions
      computed-styles.json
      accessibility-tree.json
      performance.json     # omitted + flagged unavailable for image-first acquisitions
      network.json          # omitted + flagged unavailable for image-first acquisitions
      console.json           # omitted + flagged unavailable for image-first acquisitions
    competitors/
      <competitor-slug>/
        (identical schema to target/)
  report.md
```

`<audit-id>` is `YYYY-MM-DD-HHMMSS` (local time of the audit run) — sortable, unique per run,
requires no counter or lookup.

### 3.5 Acquisition Artifact Schemas

`acquisition/` is a contract other stages consume without ever reading subagent internals, so
every file's structure is defined here, not left to whichever backend happens to write it. Fields
marked *(optional)* are the ones image-first acquisition cannot produce — see `meta.json`'s
`unavailable_fields`.

**`meta.json`** — one per site (`target/` or each `competitors/<slug>/`):
```json
{
  "schema_version": "1.0",
  "source_type": "url | image | figma | pdf",
  "url": "string, or null for image-first acquisition",
  "backend": "chrome-devtools-mcp | claude-in-chrome | playwright | image-based",
  "created_at": "ISO 8601 timestamp",
  "viewports": ["desktop-1440", "tablet-768", "mobile-375"],
  "unavailable_fields": ["dom", "computed-styles", "accessibility-tree", "performance", "network", "console"]
}
```
For image-first acquisition, `unavailable_fields` lists all six non-screenshot fields, not just four — `computed-styles.json` and `accessibility-tree.json` require live DOM/CSSOM access a flat image cannot provide, the same reasoning already applied to `dom.html`/`performance.json`/`network.json`/`console.json`. Found and corrected during Module 2 plan-writing (this section's example previously listed only four fields, an internal inconsistency with §3's acquisition-is-observation-only, never-fabricated rule) — only `screenshots/` and `meta.json` exist for image-first acquisition.
`schema_version` is bumped whenever a breaking change is made to any schema in this section — it
lets Stage 2 refuse or adapt to acquisition bundles from an older or newer Crawler version instead
of assuming today's shape forever. `backend` records which Browser Acquisition Capability backend
produced the bundle (§3.3), or `"image-based"` when no browser was involved. `unavailable_fields`
lists which of the fields below are absent from this bundle, so Stage 2 checks this list instead
of inferring absence from a missing file.

**`screenshots/`** — one PNG per viewport listed in `meta.json`, named `<viewport>.png` (e.g.
`desktop-1440.png`). Always present, including for image-first acquisition (the supplied images
become this folder's contents).

**`dom.html`** *(optional)* — the serialized `outerHTML` of the page at its primary (first-listed)
viewport, captured once per site, not once per viewport.

**`computed-styles.json`** — resolved styles for a representative sample of structurally
significant elements (headings, body text, primary CTA/buttons, nav, hero), not a full dump of
every DOM node:
```json
{
  "viewport": "desktop-1440",
  "elements": [
    { "selector": "header h1", "styles": { "font-size": "48px", "color": "#111111", "font-weight": "700" } }
  ]
}
```

**`accessibility-tree.json`** — the raw accessibility tree only: roles, names, and states. No
severity labels or pass/fail judgments — deciding what's a violation is Stage 2/3's job, not the
Crawler's, per the acquisition-is-observation-only rule (§3):
```json
{
  "viewport": "desktop-1440",
  "nodes": [
    { "role": "button", "name": "Submit", "focusable": true, "disabled": false, "children": [] }
  ]
}
```

**`performance.json`** *(optional)*:
```json
{
  "viewport": "mobile-375",
  "metrics": { "lcp_ms": 2400, "cls": 0.05, "inp_ms": 180, "ttfb_ms": 320, "load_time_ms": 1800 }
}
```

**`network.json`** *(optional)*:
```json
{
  "requests": [
    { "url": "string", "method": "GET", "status": 200, "resource_type": "script", "size_bytes": 45210, "duration_ms": 120 }
  ]
}
```

**`console.json`** *(optional)*:
```json
{
  "entries": [
    { "level": "error | warning | log", "message": "string", "source": "string, or null" }
  ]
}
```

### 3.6 Immutability

`acquisition/` is frozen the moment the Crawler/Competitor Research subagents finish writing it.
No reasoning stage, including Stage 4, ever edits a file inside `acquisition/`. This is the same
immutable-snapshot principle applied to the audit as a whole (§5) — evidence, once gathered, is a
historical record, not a working document.

## 4. Reasoning Layer

All reasoning lives in one skill, `website-audit` (the Website Audit Orchestrator), in a single
shared conversational context — no subagents are involved in reasoning, for the same reason
Module 1 has one Orchestrator instead of eight. The skill is staged by *reasoning responsibility*,
not by the 19 audit dimensions, so each stage owns one cognitive task instead of one topic:

**Stage 1 — Scope & Context.** Bootstraps the workspace per entry point (§2). Determines project
type and, if available, the Design DNA reference. Determines audit scope — full multi-dimensional
review or a narrower ask — and whether competitor comparison is in scope (collecting URLs from
the user if so, per §3.2). This is the only stage where standalone vs. engagement audits differ.

**Stage 2 — Evidence Review.** Reads the acquisition bundle for the target and, separately, for
each competitor. Not fully Brain-blind: it reads lightweight context carried forward from Stage 1
— project type, Design DNA, audit scope — because those differences shape what counts as a
relevant observation in the first place (a SaaS product, a luxury brand, and a local plumber
site are read against different signals). It does **not** read principles, inspiration, or
decision-making heuristics. Output is observations only — no recommendations, no priorities, no
judgments of good/bad.

Every observation gets a sequential ID — `OBS-001`, `OBS-002`, ... — unique within the audit run
(target first, then competitors in the order listed in `## Scope & Context`), and cites the
specific acquisition artifact(s) it's based on (e.g. `target/screenshots/mobile-375.png`, or
`target/accessibility-tree.json` → node `role: button, name: "Submit"`). An observation with no
traceable source is not written down.

**Stage 3 — Synthesis & Recommendations.** Full Studio Brain access. Maps Stage 2's observations
to principles and criteria, produces recommendations, and prioritizes them by **Impact × Effort**
(Critical / High / Medium / Low) rather than the Decision Framework — the Decision Framework
compares alternative candidates before a choice; an audit already has a fixed list of findings to
prioritize, not alternatives to choose between. Runs the Anti-Template check (reused from Module
1's Critical Reviewer / Idea Generation Engine philosophy — architecture spec §6/§5) against the
recommendations, not the raw observations.

Each recommendation cites the `OBS-###` ID(s) it's built on and carries its own **Confidence**
level, independent of priority:
- **High** — directly verifiable from acquisition data alone (failed contrast ratio, missing alt
  text, broken link, a metric over a stated threshold).
- **Medium** — evidence-based but requires interpretation against a principle or convention (e.g.
  visual hierarchy is unclear).
- **Low** — a judgment call reasonable practitioners could disagree on (e.g. tone feels off-brand).

Confidence and priority are independent axes — a Critical-priority issue can be High or Medium
confidence; a Low-priority polish item can still be High confidence. This is what distinguishes
objective problems from more interpretive conclusions.

**Stage 4 — Report Assembly.** Writes the Executive Summary last, using Stage 3's output, then
assembles the final `report.md` (§6). The Executive Summary is written last but appears first in
the file.

## 5. Output Structure

Every audit run is an immutable, point-in-time snapshot:

```
project-workspace/<slug>/audits/<audit-id>/
  acquisition/   (§3.4, frozen by the subagents)
  report.md      (§6, frozen once Stage 4 completes)
```

Re-running an audit — for the same target, days or months later — creates a new `<audit-id>`
folder. `report.md` is never edited in place; this keeps every run a complete, comparable
historical artifact instead of a living document that erases its own history.

Module 2 v1 is **read-only with respect to Studio Brain**: no writes, no auto-promotion of
findings into `studio-brain/`. Candidate findings live only inside the audit artifacts. A later
module (Module 5, the Learning Loop) can read historical audits under `audits/` and decide which
findings deserve promotion — that judgment is explicitly out of scope here.

**Deferred, not v1:** a convenience `audits/index.md` listing runs per workspace. Natural to add
once Module 5 needs to scan audit history programmatically; not needed for a single audit's
lifecycle today, so it isn't built now.

## 6. `report.md` Contract

`report.md` is a new file type inside `project-workspace/<slug>/`, so its contract belongs in
`docs/PROJECT_WORKSPACE_CONTRACT.md` alongside `brief.md`/`concept.md` (implementation adds a new
section there — additive, not a change to Module 1's existing `brief.md`/`concept.md` contracts;
see §9). Structurally validated the same way, by section presence, via
`scripts/validate_brain_note.py`.

### `## Executive Summary`
- **Owner:** Stage 4 (Report Assembly)
- **Required:** Yes. Written last, placed first in the file.
- **Format:** short prose — headline finding, overall state, top 3–5 priorities by name.

### `## Scope & Context`
- **Owner:** Stage 1 (Scope & Context)
- **Required:** Yes
- **Format:** entry point (standalone/engagement), target URL or source type, project type, audit
  scope (full or narrowed), competitors included (if any).

### `## Observations`
- **Owner:** Stage 2 (Evidence Review)
- **Required:** Yes
- **Format:** subsection per site — `### Target` then `### Competitor: <name>` per competitor.
  Each observation is one `OBS-###` entry with a `Source:` line citing the acquisition artifact(s)
  it's based on (§3.5, §4). Observations only, no priority or recommendation language.

### `## Recommendations`
- **Owner:** Stage 3 (Synthesis & Recommendations)
- **Required:** Yes
- **Format:** grouped by priority — `### Critical`, `### High`, `### Medium`, `### Low`. Each
  finding: what's wrong, why, user impact, business impact, how to fix it, the principle(s) it
  maps to, a `Based on:` line listing the `OBS-###` ID(s) it draws on, and a `Confidence:` level
  (High/Medium/Low, §4).

## 7. Error Handling

- **Unreachable site, or URL-only input with no browser backend available** — fail early with a
  clear message (§3.3). Never produce a partial or fabricated audit.
- **Competitor comparison in scope but no URLs provided** — Stage 1 asks the user; never guesses
  or auto-discovers (§3.2).
- **Partial acquisition bundle** (e.g. image-first input missing DOM/network/console) — Stage 2
  treats the explicitly-flagged-unavailable fields as such, not as an error; it reviews what
  exists rather than failing the whole audit, the same way Module 1 treats an empty
  `design-dna/` folder as a normal state, not an error.
- **Uncertain project type classification** — Stage 1 records a best guess with an explicit
  caveat rather than fabricating confidence.
- **Missing/invalid workspace slug in Standalone Audit** — Stage 1 asks the user for a valid
  kebab-case slug before bootstrapping, following the same convention `PROJECT_WORKSPACE_CONTRACT.md`
  already defines for engagement slugs.

## 8. Testing & Validation Strategy

A three-level pyramid — each level catches a different class of failure the others structurally
cannot:

**Level 1 — Structural validation.** Acquisition schema validation (including checking each
bundle's `meta.json.schema_version` against the version this repo's validator supports),
`report.md` section presence, cross-reference checks (e.g. every competitor named in `## Scope &
Context` has a matching subsection in `## Observations`; every `OBS-###` cited in `##
Recommendations` exists in `## Observations`; every source an observation cites exists in
`acquisition/`). Fast, deterministic, runs on every change.

**Level 2 — Deterministic fixture.** A small static website checked into the repository as a test
fixture, with deliberate, known findings baked in (an accessibility issue, a performance issue,
etc.). Exercises the complete acquisition → reasoning → report pipeline end to end, fully
reproducible, suitable for CI. This validates our logic.

**Level 3 — Live smoke test.** Run manually before releases (optionally in CI). Uses one or two
stable public websites to verify the Browser Acquisition Capability still works against the real
web. Not deterministic and not used as a regression baseline — it validates our integration, the
same way Module 1's live `--plugin-dir` testing caught the `${CLAUDE_PLUGIN_ROOT}` path-resolution
bug that structural validation alone could never have found.

The fixture (Level 2) is the primary acceptance gate for logic changes; the live smoke test
(Level 3) is the acceptance gate for "does this still work against the real internet," run before
each release rather than on every change.

## 9. Relationship to Module 1 & Governance

Module 2 does not modify Module 1's Orchestrator, Studio Brain taxonomy, or `_index.md` mechanism
— none of the four evidence-driven change conditions (ADR-013) are triggered by anything in this
design. Where Module 2 needs a contract Module 1 didn't anticipate, it extends the existing
canonical location additively:

- `docs/PROJECT_WORKSPACE_CONTRACT.md` gains a new `report.md` section (§6) alongside its existing
  `brief.md`/`concept.md` sections. This is a new file type, not a change to how Module 1's own
  files are read or written.
- Studio Brain is read-only from Module 2 (§5) — no taxonomy or write-path changes.

No ADR is required for Module 2 itself. If implementation surfaces a real limitation in Module 1
(per ADR-013's four conditions), that gets its own ADR at that time rather than being folded in
here speculatively.

## 10. Out of Scope for v1

Explicitly deferred, not because they're unimportant, but because none is needed for a working
first version and each is cheap to add later without rework:

- Automatic competitor discovery (§3.2) — only explicit URLs in v1.
- Studio Brain auto-promotion of audit findings (§5) — Module 5's job.
- `audits/index.md` convenience listing (§5).
- Splitting the Crawler into multiple specialized subagents (§3.1) — only if a real constraint
  demands it.
- A hard dependency on any specific browser backend (§3.3) — the capability abstraction is the
  point.

## 11. New Plugin Surface Area

For the implementation plan: this design adds a `skills/website-audit/` skill (the Orchestrator,
staged per §4), a new `agents/` directory at the plugin root (first use — Module 1 has none) with
`website-audit-crawler.md` and `competitor-research.md`, a Level 2 test fixture site, and a new
section in `docs/PROJECT_WORKSPACE_CONTRACT.md`. Detailed task breakdown is for the implementation
plan, not this spec.
