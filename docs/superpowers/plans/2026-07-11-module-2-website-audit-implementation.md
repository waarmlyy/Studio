# Website Audit (Module 2) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the `website-audit` skill and its two acquisition subagents (`website-audit-crawler`, `competitor-research`) so the studio can run a deep, multi-dimensional, evidence-cited audit of a live site (or supplied screenshots/Figma export/PDF), optionally against explicit competitor URLs, producing a prioritized `report.md` where every finding traces back to a specific acquisition artifact.

**Architecture:** Two acquisition subagents (Module 2's first subagents — isolated context, heavy/parallel work that doesn't need the Orchestrator's shared conversation) produce a schema-defined `acquisition/` bundle via a bundled Chrome DevTools MCP server. One `website-audit` Orchestrator skill then runs four reasoning stages — Scope & Context, Evidence Review, Synthesis & Recommendations, Report Assembly — in a single shared conversation, reusing `studio-orchestrator`'s reasoning voice and Studio Brain unchanged (ADR-013: zero changes to Module 1). Every observation gets a sequential `OBS-###` ID and a `Source:` citation into `acquisition/`; every recommendation cites the `OBS-###` IDs it's built on and a `Confidence` level independent of priority. A new stdlib-only validator checks acquisition schema compliance, `report.md` structure, and every cross-reference between the two. Source of truth: [Module 2 design spec](../specs/2026-07-10-module-2-website-audit-design.md), frozen and user-approved (including the two corrections made during this plan's own writing — see Global Constraints).

**Tech Stack:** Claude Code plugin (`agents/`, `skills/`, `.mcp.json`), a bundled `chrome-devtools-mcp` MCP server (v1's Browser Acquisition Capability backend — design spec §3.3), Python 3 stdlib only (one validator script, no external dependencies), plain markdown + YAML frontmatter throughout.

## Global Constraints

- **Browser backend for v1: Chrome DevTools MCP, as an implementation detail, not an architecture change.** The design spec (§3.3) deliberately abstracts the Browser Acquisition Capability behind a schema; Chrome DevTools MCP is this plan's concrete v1 choice (user decision, this planning session), bundled via `.mcp.json` (Task 1). Reasoning stages and the acquisition schema never reference the backend name — only `meta.json`'s `backend` field records it. A future Playwright or other backend swap changes only `agents/references/acquisition-procedure.md` and `.mcp.json`, never `skills/website-audit/` or `docs/PROJECT_WORKSPACE_CONTRACT.md`.
- **Two corrections made to the frozen design spec while writing this plan**, both agreed with the user before this plan was written: (1) image-first acquisition marks `computed-styles.json` and `accessibility-tree.json` unavailable alongside `dom.html`/`performance.json`/`network.json`/`console.json` — both genuinely require live DOM/CSSOM access a flat image cannot provide, and fabricating them would violate the acquisition-is-observation-only rule (design spec §3.5, corrected in place — see that file's own inline note). (2) None — the `unavailable_fields` correction is the only spec change; everything else in this plan builds on the spec as originally approved.
- **Zero changes to Module 1.** Nothing in this plan modifies `skills/studio-orchestrator/`, `studio-brain/`'s taxonomy, or any frozen `v0.1.1` file (ADR-013) — none of the four evidence-driven change conditions apply. `docs/PROJECT_WORKSPACE_CONTRACT.md` gains an additive new section (`report.md`, Task 2) alongside its existing `brief.md`/`concept.md` sections, per that same document's own precedent (ADR-012).
- **Module 2 is read-only against Studio Brain** (design spec §5). Stage 3 (`synthesis-and-recommendations.md`) reads `studio-brain/principles/` and `studio-brain/decision-framework/project-types/`; nothing in this plan writes to `studio-brain/`.
- **`${CLAUDE_PLUGIN_ROOT}` convention (ADR-008) applies from the start.** Every `studio-brain/` and `project-workspace/` path referenced inside any skill or agent content (Process/Output/Session Start/"Files This Skill Reads And Writes" sections) is written `${CLAUDE_PLUGIN_ROOT}/studio-brain/...` / `${CLAUDE_PLUGIN_ROOT}/project-workspace/...` — this caused a real Critical bug in Module 1 when missed once. Fixed plugin-internal cross-references (e.g. an agent file pointing at `agents/references/acquisition-procedure.md`) get the same prefix. Paths relative to a subagent's own runtime-supplied "audit root" argument do not — the Orchestrator resolves and passes that root already prefixed, so the subagent never re-derives it.
- **Content language: English** for every shipped file (skills, agents, scripts, fixtures, contract additions), matching the frozen design spec. This plan's own prose is Russian per the session's working language.
- **Plugin manifest / subagent frontmatter schema verified against Claude Code's official docs during this planning session** (`code.claude.com/docs/en/plugins-reference`, `.../en/mcp`, `.../en/sub-agents`) — not guessed. Specifically: `agents/*.md` is auto-discovered, no `plugin.json` entry needed; `tools:`/`disallowedTools:`/`model:` are supported plugin-agent frontmatter fields, `hooks:`/`mcpServers:`/`permissionMode:` are not; a plugin-bundled MCP server's tools are callable as `mcp__plugin_<plugin-name>_<server-name>__<tool-name>` (non-alphanumeric characters replaced with `_`), and the same pattern with `__*` grants every tool from that server in a `tools:` allowlist.
- **`chrome-devtools-mcp` is the real, officially-supported npm package** (`ChromeDevTools/chrome-devtools-mcp` on GitHub, confirmed via npm search during this planning session), invoked `npx chrome-devtools-mcp@latest`. It launches and controls a real Chrome/Chrome-for-Testing instance — Task 14's live validation requires Chrome to be installed on the machine running it.
- **Every task ends with a git commit** of exactly the files that task created or modified, matching this repository's existing convention (see Module 1's plan / `git log`).
- **Real live-plugin validation is mandatory, not optional** (ADR-010, and this project's own standing requirement): Task 14 must be a real `claude --plugin-dir .` session, not a reasoning walkthrough or manual role-play of what the pipeline would probably do.
- **Out of scope for this plan** (design spec §10, explicitly deferred): automatic competitor discovery, Studio Brain auto-promotion of findings, `audits/index.md` convenience listing, splitting the Crawler into multiple specialized subagents, a hard dependency on any specific browser backend beyond v1's implementation choice, plugin.json version bump (a release-time decision, out of scope for an implementation plan).

## report.md Contract (full text lands in Task 2)

`report.md` is new in Module 2 and belongs in `docs/PROJECT_WORKSPACE_CONTRACT.md` alongside `brief.md`/`concept.md`, per that document's own precedent. Four required sections, written by Stage 4 in one pass (not incrementally appended like `brief.md`): `## Executive Summary`, `## Scope & Context`, `## Observations` (per-site subsections, `OBS-###` IDs, `Source:` citations), `## Recommendations` (grouped by `### Critical`/`### High`/`### Medium`/`### Low`, each finding with a `Based on:` OBS-ID line and a `Confidence: High|Medium|Low` line). Every task below references these exact headers and micro-formats rather than re-deriving them — see Task 2 for the complete, authoritative text.

## File Structure

```
studio/
├── .mcp.json                                                  (Task 1 — bundles chrome-devtools MCP)
├── docs/
│   └── PROJECT_WORKSPACE_CONTRACT.md                          (Task 2 — modified, +report.md contract)
├── scripts/
│   └── validate_website_audit.py                              (Task 3 — acquisition; Task 4 — report.md + cross-refs)
├── agents/
│   ├── references/
│   │   └── acquisition-procedure.md                           (Task 5 — shared crawl procedure)
│   ├── website-audit-crawler.md                                (Task 6)
│   └── competitor-research.md                                  (Task 7)
├── skills/
│   └── website-audit/
│       ├── SKILL.md                                            (Task 12)
│       └── references/
│           ├── scope-and-context.md                            (Task 8  — Stage 1)
│           ├── evidence-review.md                              (Task 9  — Stage 2)
│           ├── synthesis-and-recommendations.md                (Task 10 — Stage 3)
│           └── report-assembly.md                              (Task 11 — Stage 4)
└── tests/
    └── fixtures/
        └── website-audit/
            └── sample-site/
                ├── index.html                                  (Task 13 — 3 deliberate findings)
                └── hero.svg
```

`project-workspace/website-audit-fixture-run/` is created and populated by Task 14 (the live end-to-end run), not by any earlier task — it's output, not scaffolding, same convention as Module 1's `project-workspace/acme-plumbing/`.

---

### Task 1: Bundle the chrome-devtools MCP server

**Files:**
- Create: `.mcp.json`
- Test: JSON well-formedness (Step 2) — an MCP server's actual startup can only be verified in a real Claude Code session, folded into Task 14 (Step 3) rather than duplicated here

**Interfaces:**
- Produces: the `chrome-devtools` MCP server. Once the plugin loads, its tools are callable as `mcp__plugin_ai-design-studio_chrome-devtools__<tool-name>` (verified schema — see Global Constraints). Consumed by Task 6 (`website-audit-crawler.md`) and Task 7 (`competitor-research.md`) via their `tools:` frontmatter.

- [ ] **Step 1: Write `.mcp.json`**

```json
{
  "mcpServers": {
    "chrome-devtools": {
      "command": "npx",
      "args": ["chrome-devtools-mcp@latest"]
    }
  }
}
```

- [ ] **Step 2: Verify it's well-formed JSON**

Run: `python3 -m json.tool .mcp.json > /dev/null && echo "PASS: valid JSON" || echo "FAIL: invalid JSON"`
Expected: `PASS: valid JSON`

- [ ] **Step 3: Commit**

```bash
git add .mcp.json
git commit -m "Bundle chrome-devtools MCP server for Website Audit acquisition"
```

---

### Task 2: report.md contract in PROJECT_WORKSPACE_CONTRACT.md

**Files:**
- Modify: `docs/PROJECT_WORKSPACE_CONTRACT.md`
- Test: grep-based section-presence check (Step 2)

**Interfaces:**
- Produces: the authoritative `report.md` contract — exact section headers, exact `OBS-###`/`Source:`/`Based on:`/`Confidence:` micro-formats. Consumed by Task 4 (validator's parsing regexes must match this exactly), Tasks 8–11 (Stage reference files write to this contract), and by any future maintainer per ADR-012's "contract is the arbiter" precedent.

- [ ] **Step 1: Append this content to the end of `docs/PROJECT_WORKSPACE_CONTRACT.md`**

```markdown

## File-Level Rules — report.md

- **`report.md`** — new in Module 2 (Website Audit design spec §6). Created entirely by Stage 4
  (Report Assembly), in one pass, once Stages 1–3 have completed within the same conversation.
  Unlike `brief.md`/`concept.md`, earlier stages do not append their sections incrementally — Stage
  1–3 output lives only in the shared conversation context until Stage 4 assembles the whole file.
  `report.md` is never edited in place once written; a later re-run of the same audit creates a new
  `<audit-id>` folder instead (Module 2 design spec §5).

## report.md Sections

### `## Executive Summary`

- **Owner:** Stage 4 (Report Assembly)
- **Consumers:** The user (final deliverable), presented first even though written last.
- **Required:** Yes
- **Expected format:** short prose — headline finding, overall state, top 3–5 priorities by name.
  No fixed sub-bullets; this is the one `report.md` section that stays free-form prose.
- **Validation rules:** None beyond section presence — content quality is a Stage 4 judgment call,
  not structurally checkable.

### `## Scope & Context`

- **Owner:** Stage 1 (Scope & Context)
- **Consumers:** Stage 2 (reads target/competitor identity), Stage 4 (assembly), the validator
  (`scripts/validate_website_audit.py`, cross-checks `Competitors included:` against `##
  Observations`'s `### Competitor: <name>` subsections)
- **Required:** Yes
- **Expected format:**
  ```
  ## Scope & Context
  - Entry point: Standalone | Engagement
  - Target: <URL, or source type and description for image-first>
  - Project type: <name>
  - Audit scope: Full | Narrowed — <description if narrowed>
  - Competitors included: <comma-separated display names> | None
  ```
- **Validation rules:** `Competitors included:` must be the literal string `None` when no
  competitor is in scope, or a comma-separated list of the exact display names used as
  `### Competitor: <name>` subsection headers in `## Observations` — every name on one side must
  have a match on the other (checked by the validator).

### `## Observations`

- **Owner:** Stage 2 (Evidence Review)
- **Consumers:** Stage 3 (maps observations to principles/recommendations), the validator (OBS-ID
  and source-path cross-checks)
- **Required:** Yes
- **Expected format:** one subsection per site — `### Target`, then `### Competitor: <name>` per
  competitor, in the order listed in `## Scope & Context`. Each observation is a single bullet:
  ```
  ## Observations

  ### Target
  - **OBS-001**: <objective description of what was observed, no judgment or priority language>
    - Source: `target/screenshots/mobile-375.png`

  ### Competitor: <name>
  - **OBS-004**: <observation>
    - Source: `competitors/<slug>/accessibility-tree.json`
  ```
  IDs are sequential (`OBS-001`, `OBS-002`, ...), unique across the whole report, target first then
  competitors in listed order (Module 2 design spec §4). The `Source:` line cites one or more
  acquisition paths as backtick-quoted strings relative to `acquisition/` (comma-separated if more
  than one, e.g. `` `target/screenshots/mobile-375.png`, `target/accessibility-tree.json` ``). An
  observation with no traceable source is not written down.
- **Validation rules:** Every `Source:` path must exist under this audit run's `acquisition/`
  (checked by the validator). Observations only — no priority, recommendation, or "should fix"
  language; that belongs entirely to `## Recommendations`.

### `## Recommendations`

- **Owner:** Stage 3 (Synthesis & Recommendations)
- **Consumers:** The user (primary deliverable, alongside `## Executive Summary`), the validator
  (`Based on:` OBS-ID cross-check, `Confidence:` value check)
- **Required:** Yes
- **Expected format:** grouped under exactly four `### ` priority headings, in this order:
  `### Critical`, `### High`, `### Medium`, `### Low` (a priority with no findings still gets its
  heading, immediately followed by `None.`). Each finding is a `#### <title>` block:
  ```
  ## Recommendations

  ### Critical
  #### <finding title>
  - What's wrong: <...>
  - Why: <...>
  - User impact: <...>
  - Business impact: <...>
  - How to fix: <...>
  - Principle(s): [[P-XXX-slug]]
  - Based on: OBS-001, OBS-004
  - Confidence: High

  ### High
  None.

  ### Medium
  ...

  ### Low
  ...
  ```
- **Validation rules:** Every `Based on:` ID must exist in `## Observations` (checked by the
  validator). `Confidence:` must be exactly `High`, `Medium`, or `Low` (Module 2 design spec §4) —
  every finding requires both a `Based on:` and a `Confidence:` line, checked by the validator.
  Confidence and priority are independent axes (design spec §4) — do not infer one from the other.
```

- [ ] **Step 2: Verify all 4 new section headers are present**

Run:
```bash
for s in "### \`## Executive Summary\`" "### \`## Scope & Context\`" "### \`## Observations\`" "### \`## Recommendations\`"; do
  grep -qF "$s" docs/PROJECT_WORKSPACE_CONTRACT.md && echo "PASS: $s" || echo "FAIL: $s"
done
```
Expected: 4 `PASS:` lines.

- [ ] **Step 3: Commit**

```bash
git add docs/PROJECT_WORKSPACE_CONTRACT.md
git commit -m "Add report.md contract to Project Workspace Contract (Module 2)"
```

---

### Task 3: scripts/validate_website_audit.py — acquisition bundle checks

**Files:**
- Create: `scripts/validate_website_audit.py`
- Test: fixtures under `/tmp/audit-fixture/`

**Interfaces:**
- Produces: `scripts/validate_website_audit.py <audit-dir>`, invoked with a path to
  `project-workspace/<slug>/audits/<audit-id>/`. This task's version validates only
  `acquisition/target/` and `acquisition/competitors/*/` — `report.md` checks are added in Task 4.
  Exit code 0 + `PASS: <audit-dir>` on success; exit code 1 + `FAIL: <audit-dir>` plus one
  `  - <reason>` line per problem otherwise (same convention as `scripts/validate_brain_note.py`).
  Consumed by Task 14.

- [ ] **Step 1: Write the script**

```python
#!/usr/bin/env python3
"""Validate a Website Audit run's acquisition/ bundle and report.md (schema + cross-references)."""
import argparse
import json
import os
import sys

SUPPORTED_SCHEMA_VERSION = "1.0"
REQUIRED_META_KEYS = [
    "schema_version", "source_type", "url", "backend", "created_at", "viewports",
    "unavailable_fields",
]
OPTIONAL_FIELDS = {
    "dom.html": "dom",
    "computed-styles.json": "computed-styles",
    "accessibility-tree.json": "accessibility-tree",
    "performance.json": "performance",
    "network.json": "network",
    "console.json": "console",
}


def validate_meta(site_dir, label, errors):
    meta_path = os.path.join(site_dir, "meta.json")
    if not os.path.isfile(meta_path):
        errors.append(f"{label}: meta.json missing")
        return None
    try:
        with open(meta_path, "r", encoding="utf-8") as f:
            meta = json.load(f)
    except json.JSONDecodeError as e:
        errors.append(f"{label}: meta.json is not valid JSON ({e})")
        return None
    for key in REQUIRED_META_KEYS:
        if key not in meta:
            errors.append(f"{label}: meta.json missing required key '{key}'")
    if meta.get("schema_version") != SUPPORTED_SCHEMA_VERSION:
        errors.append(
            f"{label}: meta.json schema_version '{meta.get('schema_version')}' is not supported "
            f"(expected '{SUPPORTED_SCHEMA_VERSION}')"
        )
    return meta


def validate_site_bundle(site_dir, label, errors):
    meta = validate_meta(site_dir, label, errors)
    if meta is None:
        return
    unavailable = set(meta.get("unavailable_fields", []))
    viewports = meta.get("viewports", [])
    screenshots_dir = os.path.join(site_dir, "screenshots")
    if not os.path.isdir(screenshots_dir):
        errors.append(f"{label}: screenshots/ directory missing")
    else:
        for vp in viewports:
            shot = os.path.join(screenshots_dir, f"{vp}.png")
            if not os.path.isfile(shot):
                errors.append(f"{label}: screenshots/{vp}.png missing")
    for filename, flag in OPTIONAL_FIELDS.items():
        path = os.path.join(site_dir, filename)
        exists = os.path.isfile(path)
        flagged_unavailable = flag in unavailable
        if flagged_unavailable and exists:
            errors.append(f"{label}: {filename} exists but is flagged unavailable in meta.json")
        if not flagged_unavailable and not exists:
            errors.append(f"{label}: {filename} missing and not flagged unavailable in meta.json")


def validate_acquisition(audit_dir, errors):
    acquisition_dir = os.path.join(audit_dir, "acquisition")
    target_dir = os.path.join(acquisition_dir, "target")
    if not os.path.isdir(target_dir):
        errors.append("acquisition/target/ missing")
    else:
        validate_site_bundle(target_dir, "target", errors)
    competitors_dir = os.path.join(acquisition_dir, "competitors")
    if os.path.isdir(competitors_dir):
        for slug in sorted(os.listdir(competitors_dir)):
            site_dir = os.path.join(competitors_dir, slug)
            if os.path.isdir(site_dir):
                validate_site_bundle(site_dir, f"competitors/{slug}", errors)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("audit_dir", help="path to project-workspace/<slug>/audits/<audit-id>/")
    args = parser.parse_args()

    errors = []
    validate_acquisition(args.audit_dir, errors)

    if errors:
        print(f"FAIL: {args.audit_dir}")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print(f"PASS: {args.audit_dir}")
    sys.exit(0)


if __name__ == "__main__":
    main()
```

- [ ] **Step 2: Build a valid full (live-URL) fixture and verify PASS**

Run:
```bash
mkdir -p /tmp/audit-fixture/valid-full/acquisition/target/screenshots
cd /tmp/audit-fixture/valid-full/acquisition/target
cat > meta.json << 'EOF'
{
  "schema_version": "1.0",
  "source_type": "url",
  "url": "https://example.com",
  "backend": "chrome-devtools-mcp",
  "created_at": "2026-07-11T10:00:00Z",
  "viewports": ["desktop-1440", "tablet-768", "mobile-375"],
  "unavailable_fields": []
}
EOF
touch screenshots/desktop-1440.png screenshots/tablet-768.png screenshots/mobile-375.png
touch dom.html
echo '{"viewport": "desktop-1440", "elements": []}' > computed-styles.json
echo '{"viewport": "desktop-1440", "nodes": []}' > accessibility-tree.json
echo '{"viewport": "mobile-375", "metrics": {}}' > performance.json
echo '{"requests": []}' > network.json
echo '{"entries": []}' > console.json
cd /Users/mac/claude_work/studio
python3 scripts/validate_website_audit.py /tmp/audit-fixture/valid-full
```
Expected: `PASS: /tmp/audit-fixture/valid-full`

- [ ] **Step 3: Build a valid image-first fixture and verify PASS**

Run:
```bash
mkdir -p /tmp/audit-fixture/valid-image-first/acquisition/target/screenshots
cd /tmp/audit-fixture/valid-image-first/acquisition/target
cat > meta.json << 'EOF'
{
  "schema_version": "1.0",
  "source_type": "image",
  "url": null,
  "backend": "image-based",
  "created_at": "2026-07-11T10:00:00Z",
  "viewports": ["desktop-1440"],
  "unavailable_fields": ["dom", "computed-styles", "accessibility-tree", "performance", "network", "console"]
}
EOF
touch screenshots/desktop-1440.png
cd /Users/mac/claude_work/studio
python3 scripts/validate_website_audit.py /tmp/audit-fixture/valid-image-first
```
Expected: `PASS: /tmp/audit-fixture/valid-image-first`

- [ ] **Step 4: Build three broken fixtures and verify each FAILs for the right reason**

Run:
```bash
mkdir -p /tmp/audit-fixture/broken-missing-key/acquisition/target/screenshots
cat > /tmp/audit-fixture/broken-missing-key/acquisition/target/meta.json << 'EOF'
{"schema_version": "1.0", "source_type": "url", "backend": "chrome-devtools-mcp", "created_at": "2026-07-11T10:00:00Z", "viewports": [], "unavailable_fields": []}
EOF
python3 scripts/validate_website_audit.py /tmp/audit-fixture/broken-missing-key

mkdir -p /tmp/audit-fixture/broken-schema-version/acquisition/target/screenshots
cat > /tmp/audit-fixture/broken-schema-version/acquisition/target/meta.json << 'EOF'
{"schema_version": "0.9", "source_type": "url", "url": "https://example.com", "backend": "chrome-devtools-mcp", "created_at": "2026-07-11T10:00:00Z", "viewports": [], "unavailable_fields": []}
EOF
python3 scripts/validate_website_audit.py /tmp/audit-fixture/broken-schema-version

mkdir -p /tmp/audit-fixture/broken-contradiction/acquisition/target/screenshots
cd /tmp/audit-fixture/broken-contradiction/acquisition/target
cat > meta.json << 'EOF'
{"schema_version": "1.0", "source_type": "image", "url": null, "backend": "image-based", "created_at": "2026-07-11T10:00:00Z", "viewports": ["desktop-1440"], "unavailable_fields": ["dom", "computed-styles", "accessibility-tree", "performance", "network", "console"]}
EOF
touch screenshots/desktop-1440.png dom.html
cd /Users/mac/claude_work/studio
python3 scripts/validate_website_audit.py /tmp/audit-fixture/broken-contradiction
```
Expected: all three print `FAIL: ...` (exit 1) — `  - target: meta.json missing required key 'url'` for the first, `  - target: meta.json schema_version '0.9' is not supported (expected '1.0')` for the second, `  - target: dom.html exists but is flagged unavailable in meta.json` for the third.

- [ ] **Step 5: Clean up fixtures and commit**

Run: `rm -rf /tmp/audit-fixture`
```bash
git add scripts/validate_website_audit.py
git commit -m "Add acquisition bundle validator (schema_version, required files, degradation flags)"
```

---

### Task 4: extend validate_website_audit.py — report.md + cross-reference checks

**Files:**
- Modify: `scripts/validate_website_audit.py`
- Test: fixtures under `/tmp/audit-fixture/`

**Interfaces:**
- Consumes: the `report.md` contract from Task 2 (exact section/micro-format).
- Produces: the same CLI, now also validating `report.md`'s required sections, the
  `Competitors included:` ↔ `### Competitor:` cross-check, `OBS-###` ID cross-checks (`Based on:`
  must reference an ID defined in `## Observations`), `Source:` path existence, and
  `Confidence:`/`Based on:` presence on every recommendation finding. Consumed by Task 14.

- [ ] **Step 1: Add `import re`, the report-parsing functions, and wire `validate_report` into `main()`**

Add `import re` to the top imports. Add these functions above `main()`:

```python
REQUIRED_REPORT_SECTIONS = ["## Executive Summary", "## Scope & Context", "## Observations", "## Recommendations"]


def split_sections(body):
    sections = {}
    current = None
    buf = []
    for line in body.splitlines():
        if line.startswith("## "):
            if current is not None:
                sections[current] = "\n".join(buf)
            current = line[3:].strip()
            buf = []
        else:
            buf.append(line)
    if current is not None:
        sections[current] = "\n".join(buf)
    return sections


def parse_competitors_included(scope_section):
    m = re.search(r"^- Competitors included:\s*(.+)$", scope_section, re.MULTILINE)
    if not m:
        return None
    value = m.group(1).strip()
    if value.lower() == "none":
        return []
    return [c.strip() for c in value.split(",") if c.strip()]


def parse_observation_ids_and_sources(observations_section):
    ids = set()
    sources = []
    for line in observations_section.splitlines():
        stripped = line.strip()
        m = re.match(r"^-\s+\*\*(OBS-\d{3})\*\*:", stripped)
        if m:
            ids.add(m.group(1))
        m = re.match(r"^-\s+Source:\s*(.+)$", stripped)
        if m:
            sources.extend(re.findall(r"`([^`]+)`", m.group(1)))
    return ids, sources


def parse_competitor_subsections(observations_section):
    return [
        m.group(1).strip()
        for m in re.finditer(r"^###\s+Competitor:\s*(.+)$", observations_section, re.MULTILINE)
    ]


def parse_recommendation_refs(recommendations_section, errors):
    referenced_ids = set()
    for line in re.findall(r"^-\s+Based on:\s*(.+)$", recommendations_section, re.MULTILINE):
        referenced_ids.update(re.findall(r"OBS-\d{3}", line))

    priority_blocks = re.split(r"^### (Critical|High|Medium|Low)$", recommendations_section, flags=re.MULTILINE)
    for i in range(1, len(priority_blocks), 2):
        block = priority_blocks[i + 1]
        for finding in re.split(r"^#### ", block, flags=re.MULTILINE)[1:]:
            if not re.search(r"^- Confidence:\s*(High|Medium|Low)\s*$", finding, re.MULTILINE):
                errors.append("report.md: a Recommendations finding is missing a valid 'Confidence:' line")
            if not re.search(r"^- Based on:\s*OBS-\d{3}", finding, re.MULTILINE):
                errors.append("report.md: a Recommendations finding is missing a 'Based on:' line")
    return referenced_ids


def validate_report(audit_dir, errors):
    report_path = os.path.join(audit_dir, "report.md")
    if not os.path.isfile(report_path):
        errors.append("report.md missing")
        return
    with open(report_path, "r", encoding="utf-8") as f:
        text = f.read()

    for section in REQUIRED_REPORT_SECTIONS:
        if section not in text:
            errors.append(f"report.md missing required section '{section}'")

    sections = split_sections(text)
    scope = sections.get("Scope & Context", "")
    observations = sections.get("Observations", "")
    recommendations = sections.get("Recommendations", "")

    competitors_included = parse_competitors_included(scope)
    if competitors_included is None:
        errors.append("report.md '## Scope & Context' missing a 'Competitors included:' line")
        competitors_included = []

    obs_ids, sources = parse_observation_ids_and_sources(observations)
    competitor_subsections = parse_competitor_subsections(observations)

    for name in competitors_included:
        if name not in competitor_subsections:
            errors.append(
                f"report.md: competitor '{name}' listed in Scope & Context has no matching "
                f"'### Competitor: {name}' subsection in Observations"
            )
    for name in competitor_subsections:
        if name not in competitors_included:
            errors.append(
                f"report.md: '### Competitor: {name}' subsection in Observations has no matching "
                f"entry in Scope & Context's Competitors included"
            )

    for path in sources:
        if not os.path.exists(os.path.join(audit_dir, "acquisition", path)):
            errors.append(f"report.md: observation cites source 'acquisition/{path}' which does not exist")

    referenced_ids = parse_recommendation_refs(recommendations, errors)
    for oid in referenced_ids:
        if oid not in obs_ids:
            errors.append(f"report.md: Recommendations cites '{oid}' which is not defined in Observations")
```

In `main()`, add `validate_report(args.audit_dir, errors)` immediately after the
`validate_acquisition(args.audit_dir, errors)` call.

- [ ] **Step 2: Verify it fails before `report.md` exists**

Run (reuse Task 3's `valid-full` fixture; recreate it if `/tmp` was cleared, per Task 3 Step 2):
```bash
python3 scripts/validate_website_audit.py /tmp/audit-fixture/valid-full
```
Expected: `FAIL: /tmp/audit-fixture/valid-full` including `  - report.md missing`.

- [ ] **Step 3: Build a fully valid audit dir (target + 1 competitor) and verify PASS**

Run:
```bash
rm -rf /tmp/audit-fixture/valid-report
mkdir -p /tmp/audit-fixture/valid-report/acquisition/target/screenshots
mkdir -p /tmp/audit-fixture/valid-report/acquisition/competitors/rival-co/screenshots
cd /tmp/audit-fixture/valid-report/acquisition/target
cat > meta.json << 'EOF'
{"schema_version": "1.0", "source_type": "url", "url": "https://example.com", "backend": "chrome-devtools-mcp", "created_at": "2026-07-11T10:00:00Z", "viewports": ["desktop-1440"], "unavailable_fields": []}
EOF
touch screenshots/desktop-1440.png dom.html
echo '{"viewport": "desktop-1440", "elements": []}' > computed-styles.json
echo '{"viewport": "desktop-1440", "nodes": []}' > accessibility-tree.json
echo '{"viewport": "desktop-1440", "metrics": {}}' > performance.json
echo '{"requests": []}' > network.json
echo '{"entries": []}' > console.json
cd ../../competitors/rival-co
cat > meta.json << 'EOF'
{"schema_version": "1.0", "source_type": "url", "url": "https://rival.example", "backend": "chrome-devtools-mcp", "created_at": "2026-07-11T10:00:00Z", "viewports": ["desktop-1440"], "unavailable_fields": []}
EOF
touch screenshots/desktop-1440.png dom.html
echo '{"viewport": "desktop-1440", "elements": []}' > computed-styles.json
echo '{"viewport": "desktop-1440", "nodes": []}' > accessibility-tree.json
echo '{"viewport": "desktop-1440", "metrics": {}}' > performance.json
echo '{"requests": []}' > network.json
echo '{"entries": []}' > console.json
cd /tmp/audit-fixture/valid-report
cat > report.md << 'EOF'
## Executive Summary
Fixture summary.

## Scope & Context
- Entry point: Standalone
- Target: https://example.com
- Project type: SaaS
- Audit scope: Full
- Competitors included: Rival Co

## Observations

### Target
- **OBS-001**: The primary CTA button has low text/background contrast.
  - Source: `target/computed-styles.json`

### Competitor: Rival Co
- **OBS-002**: Competitor's hero image has no alt text.
  - Source: `competitors/rival-co/accessibility-tree.json`

## Recommendations

### Critical
None.

### High
#### Increase CTA contrast
- What's wrong: CTA text fails contrast against its background.
- Why: Low contrast reduces legibility for low-vision users.
- User impact: Harder to notice and read the primary action.
- Business impact: Lower conversion on the primary call to action.
- How to fix: Darken the text color or lighten the background to meet WCAG AA.
- Principle(s): [[P-006-high-contrast-ctas-trust-sensitive-contexts]]
- Based on: OBS-001
- Confidence: High

### Medium
None.

### Low
None.
EOF
cd /Users/mac/claude_work/studio
python3 scripts/validate_website_audit.py /tmp/audit-fixture/valid-report
```
Expected: `PASS: /tmp/audit-fixture/valid-report`

- [ ] **Step 4: Build four broken report.md variants and verify each FAILs for the right reason**

Run:
```bash
cp -r /tmp/audit-fixture/valid-report /tmp/audit-fixture/broken-dangling-obs
sed -i.bak 's/Based on: OBS-001/Based on: OBS-999/' /tmp/audit-fixture/broken-dangling-obs/report.md
python3 scripts/validate_website_audit.py /tmp/audit-fixture/broken-dangling-obs

cp -r /tmp/audit-fixture/valid-report /tmp/audit-fixture/broken-missing-subsection
sed -i.bak 's/### Competitor: Rival Co/### Competitor: Wrong Name/' /tmp/audit-fixture/broken-missing-subsection/report.md
python3 scripts/validate_website_audit.py /tmp/audit-fixture/broken-missing-subsection

cp -r /tmp/audit-fixture/valid-report /tmp/audit-fixture/broken-source
sed -i.bak 's#target/computed-styles.json#target/does-not-exist.json#' /tmp/audit-fixture/broken-source/report.md
python3 scripts/validate_website_audit.py /tmp/audit-fixture/broken-source

cp -r /tmp/audit-fixture/valid-report /tmp/audit-fixture/broken-confidence
sed -i.bak '/- Confidence: High/d' /tmp/audit-fixture/broken-confidence/report.md
python3 scripts/validate_website_audit.py /tmp/audit-fixture/broken-confidence
```
Expected: all four print `FAIL: ...` — (a) `Recommendations cites 'OBS-999' which is not defined in Observations`; (b) two complementary errors (`Rival Co` missing its subsection, `Wrong Name` missing its Scope & Context entry); (c) `observation cites source 'acquisition/target/does-not-exist.json' which does not exist`; (d) `a Recommendations finding is missing a valid 'Confidence:' line`.

- [ ] **Step 5: Clean up and commit**

Run: `rm -rf /tmp/audit-fixture`
```bash
git add scripts/validate_website_audit.py
git commit -m "Extend validator with report.md section, OBS-ID, and source cross-reference checks"
```

---

### Task 5: agents/references/acquisition-procedure.md — shared acquisition procedure

**Files:**
- Create: `agents/references/acquisition-procedure.md`
- Test: `scripts/validate_brain_note.py` (plain-file mode, no `--type`)

**Interfaces:**
- Consumes: design spec §3.3 (Browser Acquisition Capability field list), §3.4 (directory layout),
  §3.5 (per-file schemas, including this plan's corrected `unavailable_fields`), the
  `chrome-devtools` MCP server bundled in Task 1.
- Produces: the procedure both `website-audit-crawler.md` (Task 6) and `competitor-research.md`
  (Task 7) point to and follow — written once, not duplicated per agent.

- [ ] **Step 1: Verify the validator fails before the file exists**

Run: `python3 scripts/validate_brain_note.py agents/references/acquisition-procedure.md --sections "## Purpose|## Viewports|## Live-URL Acquisition|## Image-First Acquisition|## meta.json|## Degradation Rules"`
Expected: FAIL, file does not exist.

- [ ] **Step 2: Write the file**

```markdown
# Website Audit — Acquisition Procedure

## Purpose

The exact, shared procedure for producing one site's `acquisition/<target|competitors/slug>/`
bundle (design spec §3.4–§3.5). Followed identically by `website-audit-crawler.md` (for the target)
and `competitor-research.md` (for one competitor at a time) — the acquisition process must be the
same regardless of which subagent runs it (design spec §3.2).

Acquisition is observation-only: capture and record, never judge. Do not decide whether something
is "good" or "bad," do not skip a field because it looks fine, do not soften or exaggerate a
captured value. That interpretation is Stage 2/3's job, not this one's (design spec §3).

## Viewports

Always these three, in this order (this order also determines `dom.html`/computed-styles/
accessibility-tree's "primary viewport"):

| Label | Width x Height |
|---|---|
| `desktop-1440` | 1440 x 900 |
| `tablet-768` | 768 x 1024 |
| `mobile-375` | 375 x 812 |

## Live-URL Acquisition

Given a target or competitor URL:

1. Navigate to the URL.
2. For each viewport in the table above, in order: resize/emulate to that viewport, capture a
   screenshot, save it as `screenshots/<viewport-label>.png`.
3. At the primary viewport (`desktop-1440`, first-listed): capture the full page's serialized
   `outerHTML` and save as `dom.html`.
4. At the primary viewport: read resolved styles for a representative structural sample — headings,
   body text, the primary CTA/button, the nav, the hero — and write `computed-styles.json` matching
   design spec §3.5's exact shape (`viewport`, `elements: [{selector, styles}]`).
5. At the primary viewport: capture the accessibility tree (roles, names, states only — no severity
   or pass/fail judgment) and write `accessibility-tree.json` matching §3.5's shape (`viewport`,
   `nodes: [{role, name, focusable, disabled, children}]`).
6. At `mobile-375`: record a performance trace of the page load and extract `lcp_ms`, `cls`,
   `inp_ms`, `ttfb_ms`, `load_time_ms`. Write `performance.json` matching §3.5's shape (`viewport`,
   `metrics: {...}`).
7. Collect the network request log from the page load and write `network.json` matching §3.5's
   shape (`requests: [{url, method, status, resource_type, size_bytes, duration_ms}]`).
8. Collect console messages logged during the page load and write `console.json` matching §3.5's
   shape (`entries: [{level, message, source}]`).
9. Write `meta.json` (see below) with `unavailable_fields: []` — every field was captured.

## Image-First Acquisition

Given supplied screenshots, a Figma export, or a PDF instead of a live URL:

1. Do not invoke any browser tool. Do not attempt to infer or approximate a value a browser would
   have produced — a missing field stays missing, not a guessed placeholder (Studio Brain's
   "genuine curated knowledge, not invented precision" principle applies here too).
2. Copy each supplied image into `screenshots/`, named `<viewport-label>.png` where the source
   clearly maps to one of the three viewports above; if the mapping is unclear, ask the user which
   viewport each image represents rather than guessing.
3. Write `meta.json` (see below) with `unavailable_fields: ["dom", "computed-styles",
   "accessibility-tree", "performance", "network", "console"]` — only `screenshots/` and
   `meta.json` exist for image-first acquisition. Do not create `dom.html`,
   `computed-styles.json`, `accessibility-tree.json`, `performance.json`, `network.json`, or
   `console.json` — their absence, not an empty or fabricated file, is what "unavailable" means.

## meta.json

Write exactly (design spec §3.5):
```json
{
  "schema_version": "1.0",
  "source_type": "url | image | figma | pdf",
  "url": "<the URL>, or null for image-first acquisition",
  "backend": "chrome-devtools-mcp, or \"image-based\" for image-first acquisition",
  "created_at": "<ISO 8601 timestamp, now>",
  "viewports": ["<only the viewport labels actually captured, in order>"],
  "unavailable_fields": ["<see Live-URL vs Image-First Acquisition above>"]
}
```

## Degradation Rules

- Screenshots, a Figma export, or a PDF supplied → Image-First Acquisition, always. Never attempt a
  live crawl of a URL when the user explicitly supplied images instead.
- A URL supplied, browser tooling unavailable or navigation fails → do not silently fall back to a
  partial or fabricated bundle. Stop and report the failure up to the calling Orchestrator stage
  (design spec §3.3, §7) rather than writing an incomplete `acquisition/` folder.
```

- [ ] **Step 3: Verify it passes**

Run: `python3 scripts/validate_brain_note.py agents/references/acquisition-procedure.md --sections "## Purpose|## Viewports|## Live-URL Acquisition|## Image-First Acquisition|## meta.json|## Degradation Rules"`
Expected: PASS.

- [ ] **Step 4: Commit**

```bash
git add agents/references/acquisition-procedure.md
git commit -m "Add shared acquisition procedure reference for Website Audit subagents"
```

---

### Task 6: agents/website-audit-crawler.md — Crawler subagent

**Files:**
- Create: `agents/website-audit-crawler.md`
- Test: grep-based frontmatter check + `validate_brain_note.py` section check

**Interfaces:**
- Consumes: `${CLAUDE_PLUGIN_ROOT}/agents/references/acquisition-procedure.md` (Task 5), the
  `mcp__plugin_ai-design-studio_chrome-devtools__*` tools (Task 1).
- Produces: `acquisition/target/` for one audit run (design spec §3.1, §3.4). Invoked by the
  Orchestrator's Acquisition step (Task 12, `SKILL.md`), which supplies the audit's fully-resolved
  root directory as part of the dispatch prompt.

- [ ] **Step 1: Write the file**

```markdown
---
name: website-audit-crawler
description: Use to acquire a normalized evidence bundle for the target site of a website audit — screenshots, DOM, computed styles, accessibility tree, performance metrics, network log, console log — from a live URL, or from supplied screenshots/Figma export/PDF. Acquisition only: produces raw evidence, never a conclusion, priority, or recommendation.
tools: mcp__plugin_ai-design-studio_chrome-devtools__*, Write, Bash
---

# Website Audit Crawler

## Purpose

Produce the target site's `acquisition/target/` bundle for one audit run. This is the only
acquisition subagent for the target — accessibility, performance, SEO-relevant signals, etc. are
all fields inside this one bundle, not separate subagents (design spec §3.1).

## Input

- A target URL, **or**
- Supplied screenshots / a Figma export / a PDF (image-first path)
- The audit's root directory — a fully resolved path, provided by the Orchestrator's dispatch
  instructions, e.g. `.../project-workspace/<slug>/audits/<audit-id>/`

## Process

Follow `${CLAUDE_PLUGIN_ROOT}/agents/references/acquisition-procedure.md` exactly, writing output
under `<audit-root>/acquisition/target/`.

## Output

`<audit-root>/acquisition/target/` populated per the acquisition procedure and design spec §3.4–
§3.5: `meta.json`, `screenshots/`, and (unless flagged unavailable) `dom.html`,
`computed-styles.json`, `accessibility-tree.json`, `performance.json`, `network.json`,
`console.json`.

## Constraints

- Never write to any path outside `<audit-root>/acquisition/target/`.
- Never read or write Studio Brain (`${CLAUDE_PLUGIN_ROOT}/studio-brain/`) — acquisition has no
  interpretation layer (design spec §3).
- Never invent a value for a field the acquisition path can't produce — leave it out and flag it in
  `unavailable_fields` instead (acquisition procedure, Image-First Acquisition).
```

- [ ] **Step 2: Verify frontmatter fields are present**

Run:
```bash
head -5 agents/website-audit-crawler.md | grep -q "^name: website-audit-crawler" && echo "PASS: name present"
head -5 agents/website-audit-crawler.md | grep -q "^description:" && echo "PASS: description present"
head -5 agents/website-audit-crawler.md | grep -q "^tools:" && echo "PASS: tools present"
```
Expected: 3 `PASS:` lines.

- [ ] **Step 3: Verify body sections are present**

Run: `python3 scripts/validate_brain_note.py agents/website-audit-crawler.md --sections "## Purpose|## Input|## Process|## Output|## Constraints"`
Expected: PASS.

- [ ] **Step 4: Commit**

```bash
git add agents/website-audit-crawler.md
git commit -m "Add website-audit-crawler subagent (target acquisition)"
```

---

### Task 7: agents/competitor-research.md — Competitor Research subagent

**Files:**
- Create: `agents/competitor-research.md`
- Test: same pattern as Task 6

**Interfaces:**
- Consumes: `${CLAUDE_PLUGIN_ROOT}/agents/references/acquisition-procedure.md` (Task 5), the
  `mcp__plugin_ai-design-studio_chrome-devtools__*` tools (Task 1).
- Produces: `acquisition/competitors/<competitor-slug>/` for one competitor. Invoked once per
  competitor URL by the Orchestrator's Acquisition step (Task 12).

- [ ] **Step 1: Write the file**

```markdown
---
name: competitor-research
description: Use to acquire a normalized evidence bundle for one explicit competitor URL in a website audit, using the identical acquisition process as the target crawl. Invoked once per competitor. Acquisition only — never produces a conclusion, comparison, or recommendation; cross-site synthesis happens later, in reasoning.
tools: mcp__plugin_ai-design-studio_chrome-devtools__*, Write, Bash
---

# Competitor Research

## Purpose

Produce one competitor's `acquisition/competitors/<competitor-slug>/` bundle, using the exact same
acquisition process as the target crawl (design spec §3.2). Competitor sourcing is deterministic —
this subagent only ever receives an explicit URL the user provided; it never discovers competitors
on its own (design spec §3.2).

## Input

- One competitor URL (or supplied images for that competitor, image-first path)
- The competitor's kebab-case slug (assigned by Stage 1 — see
  `${CLAUDE_PLUGIN_ROOT}/skills/website-audit/references/scope-and-context.md`)
- The audit's root directory — a fully resolved path, provided by the Orchestrator's dispatch
  instructions

## Process

Follow `${CLAUDE_PLUGIN_ROOT}/agents/references/acquisition-procedure.md` exactly, writing output
under `<audit-root>/acquisition/competitors/<competitor-slug>/`.

## Output

`<audit-root>/acquisition/competitors/<competitor-slug>/`, identical schema to
`acquisition/target/` (design spec §3.4). Returns one bundle per invocation — never a pre-merged or
synthesized comparison across competitors (design spec §3.2; cross-site synthesis is Stage 3's
job).

## Constraints

- Never write to any path outside `<audit-root>/acquisition/competitors/<competitor-slug>/`.
- Never read or write Studio Brain (`${CLAUDE_PLUGIN_ROOT}/studio-brain/`).
- Never invent a value for a field the acquisition path can't produce.
- Never compare this competitor to the target or to another competitor — that's a reasoning task,
  out of scope for acquisition (design spec §3, §3.2).
```

- [ ] **Step 2: Verify frontmatter fields are present**

Run:
```bash
head -5 agents/competitor-research.md | grep -q "^name: competitor-research" && echo "PASS: name present"
head -5 agents/competitor-research.md | grep -q "^description:" && echo "PASS: description present"
head -5 agents/competitor-research.md | grep -q "^tools:" && echo "PASS: tools present"
```
Expected: 3 `PASS:` lines.

- [ ] **Step 3: Verify body sections are present**

Run: `python3 scripts/validate_brain_note.py agents/competitor-research.md --sections "## Purpose|## Input|## Process|## Output|## Constraints"`
Expected: PASS.

- [ ] **Step 4: Commit**

```bash
git add agents/competitor-research.md
git commit -m "Add competitor-research subagent (per-competitor acquisition)"
```

---

### Task 8: skills/website-audit/references/scope-and-context.md — Stage 1

**Files:**
- Create: `skills/website-audit/references/scope-and-context.md`
- Test: `scripts/validate_brain_note.py` (plain-file mode)

**Interfaces:**
- Consumes: `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/brief.md`'s
  `## Project Type Classification` (Engagement Audit only), `${CLAUDE_PLUGIN_ROOT}/studio-brain/design-dna/`
  (Engagement Audit only, if non-empty).
- Produces: the run's scope/context, consumed by the Orchestrator's Acquisition step, Stage 2,
  Stage 3, and Stage 4 (which transcribes it into `report.md`'s `## Scope & Context`).

- [ ] **Step 1: Verify the validator fails before the file exists**

Run: `python3 scripts/validate_brain_note.py skills/website-audit/references/scope-and-context.md --sections "## Purpose|## When This Runs|## Process|## Output|## Consumes|## Produces"`
Expected: FAIL.

- [ ] **Step 2: Write the file**

```markdown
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
```

- [ ] **Step 3: Verify it passes**

Run: `python3 scripts/validate_brain_note.py skills/website-audit/references/scope-and-context.md --sections "## Purpose|## When This Runs|## Process|## Output|## Consumes|## Produces"`
Expected: PASS.

- [ ] **Step 4: Commit**

```bash
git add skills/website-audit/references/scope-and-context.md
git commit -m "Add Website Audit Stage 1 — Scope & Context reference"
```

---

### Task 9: skills/website-audit/references/evidence-review.md — Stage 2

**Files:**
- Create: `skills/website-audit/references/evidence-review.md`
- Test: `scripts/validate_brain_note.py` (plain-file mode)

**Interfaces:**
- Consumes: `acquisition/target/*` and `acquisition/competitors/<slug>/*` (all files not flagged
  unavailable), Stage 1's scope/context.
- Produces: the `OBS-###` observation list, consumed by Stage 3 and transcribed verbatim into
  `report.md`'s `## Observations` by Stage 4.

- [ ] **Step 1: Verify the validator fails before the file exists**

Run: `python3 scripts/validate_brain_note.py skills/website-audit/references/evidence-review.md --sections "## Purpose|## When This Runs|## Process|## Output|## Consumes|## Produces"`
Expected: FAIL.

- [ ] **Step 2: Write the file**

```markdown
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
```

- [ ] **Step 3: Verify it passes**

Run: `python3 scripts/validate_brain_note.py skills/website-audit/references/evidence-review.md --sections "## Purpose|## When This Runs|## Process|## Output|## Consumes|## Produces"`
Expected: PASS.

- [ ] **Step 4: Commit**

```bash
git add skills/website-audit/references/evidence-review.md
git commit -m "Add Website Audit Stage 2 — Evidence Review reference"
```

---

### Task 10: skills/website-audit/references/synthesis-and-recommendations.md — Stage 3

**Files:**
- Create: `skills/website-audit/references/synthesis-and-recommendations.md`
- Test: `scripts/validate_brain_note.py` (plain-file mode)

**Interfaces:**
- Consumes: the `OBS-###` observation list (Stage 2), project type/audit scope (Stage 1),
  `${CLAUDE_PLUGIN_ROOT}/studio-brain/principles/`,
  `${CLAUDE_PLUGIN_ROOT}/studio-brain/decision-framework/project-types/`.
- Produces: the prioritized, confidence-tagged findings list, transcribed into `report.md`'s
  `## Recommendations` by Stage 4.

- [ ] **Step 1: Verify the validator fails before the file exists**

Run: `python3 scripts/validate_brain_note.py skills/website-audit/references/synthesis-and-recommendations.md --sections "## Purpose|## When This Runs|## Consult Studio Brain|## Process|## Output|## Consumes|## Produces"`
Expected: FAIL.

- [ ] **Step 2: Write the file**

```markdown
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
```

- [ ] **Step 3: Verify it passes**

Run: `python3 scripts/validate_brain_note.py skills/website-audit/references/synthesis-and-recommendations.md --sections "## Purpose|## When This Runs|## Consult Studio Brain|## Process|## Output|## Consumes|## Produces"`
Expected: PASS.

- [ ] **Step 4: Commit**

```bash
git add skills/website-audit/references/synthesis-and-recommendations.md
git commit -m "Add Website Audit Stage 3 — Synthesis & Recommendations reference"
```

---

### Task 11: skills/website-audit/references/report-assembly.md — Stage 4

**Files:**
- Create: `skills/website-audit/references/report-assembly.md`
- Test: `scripts/validate_brain_note.py` (plain-file mode)

**Interfaces:**
- Consumes: Stage 1's scope/context, Stage 2's `OBS-###` list, Stage 3's findings list.
- Produces: `report.md`, the audit's final deliverable.

- [ ] **Step 1: Verify the validator fails before the file exists**

Run: `python3 scripts/validate_brain_note.py skills/website-audit/references/report-assembly.md --sections "## Purpose|## When This Runs|## Process|## Output|## Consumes|## Produces"`
Expected: FAIL.

- [ ] **Step 2: Write the file**

```markdown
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
```

- [ ] **Step 3: Verify it passes**

Run: `python3 scripts/validate_brain_note.py skills/website-audit/references/report-assembly.md --sections "## Purpose|## When This Runs|## Process|## Output|## Consumes|## Produces"`
Expected: PASS.

- [ ] **Step 4: Commit**

```bash
git add skills/website-audit/references/report-assembly.md
git commit -m "Add Website Audit Stage 4 — Report Assembly reference"
```

---

### Task 12: skills/website-audit/SKILL.md — Orchestrator entry point

**Files:**
- Create: `skills/website-audit/SKILL.md`
- Test: grep frontmatter check + references/agents-exist check

**Interfaces:**
- Consumes: all 4 reference files (Tasks 8–11), both agent files (Tasks 6–7).
- Produces: the loadable skill itself, auto-discovered from `skills/*/SKILL.md`.

- [ ] **Step 1: Write the file**

```markdown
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
   finished. **Always dispatch via subagent (the Agent tool) — never call any
   `mcp__plugin_ai-design-studio_chrome-devtools__*` tool directly in this conversation**, even
   though the bundled MCP server's tools are technically reachable from the main session too.
   Acquisition is offloaded to subagents specifically to keep raw screenshots/DOM/network/console
   dumps out of the Orchestrator's shared context and to allow competitor crawls to run in parallel
   (ROADMAP.md, Module 2 architectural impact) — calling the browser tools inline here would defeat
   both reasons.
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
```

- [ ] **Step 2: Verify frontmatter**

Run:
```bash
head -3 skills/website-audit/SKILL.md | grep -q "^name: website-audit" && echo "PASS: name present"
head -3 skills/website-audit/SKILL.md | grep -q "^description:" && echo "PASS: description present"
```
Expected: 2 `PASS:` lines.

- [ ] **Step 3: Verify all 4 reference files and both agent files it points to exist**

Run:
```bash
for f in scope-and-context evidence-review synthesis-and-recommendations report-assembly; do
  test -f "skills/website-audit/references/$f.md" && echo "PASS: $f.md exists" || echo "FAIL: $f.md missing"
done
for f in website-audit-crawler competitor-research; do
  test -f "agents/$f.md" && echo "PASS: $f.md exists" || echo "FAIL: $f.md missing"
done
```
Expected: 6 `PASS:` lines.

- [ ] **Step 4: Commit**

```bash
git add skills/website-audit/SKILL.md
git commit -m "Add Website Audit SKILL.md entry point"
```

---

### Task 13: Level 2 test fixture site

**Files:**
- Create: `tests/fixtures/website-audit/sample-site/index.html`
- Create: `tests/fixtures/website-audit/sample-site/hero.svg`
- Test: HTML/SVG well-formedness + 3-deliberate-finding presence check (Step 2)

**Interfaces:**
- Produces: a small, self-contained static site with 3 deliberate, deterministic findings —
  missing alt text (accessibility), a low-contrast CTA (computed styles), a console error (console
  log). Consumed by Task 14's live end-to-end validation.

Design note: design spec §8 Level 2 calls for "deliberate, known findings baked in (an
accessibility issue, a performance issue, etc.)" — "etc." is read here as "not an exhaustive
required list." A deliberately slow or oversized asset would not reliably trigger a *performance*
finding when served from `localhost` with no real network latency, so this fixture leans on three
findings that are correct by construction regardless of serving conditions, rather than
manufacturing a flaky one. `performance.json`/`network.json` still get captured and
schema-validated by Task 14 either way — they're just not asserted as containing a "bad" number.

- [ ] **Step 1: Write the fixture files**

`tests/fixtures/website-audit/sample-site/hero.svg`:
```xml
<svg xmlns="http://www.w3.org/2000/svg" width="200" height="120" viewBox="0 0 200 120">
  <rect width="200" height="120" fill="#4a4a4a"/>
  <text x="100" y="65" font-family="sans-serif" font-size="16" fill="#ffffff" text-anchor="middle">Fixture Hero</text>
</svg>
```

`tests/fixtures/website-audit/sample-site/index.html`:
```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Fixture Co — Website Audit Test Fixture</title>
  <style>
    body { font-family: sans-serif; margin: 0; padding: 0; }
    header { padding: 24px; border-bottom: 1px solid #eee; }
    .hero { padding: 48px 24px; }
    .cta {
      /* Deliberate finding: low-contrast CTA (light gray text on white) */
      color: #e0e0e0;
      background: #ffffff;
      border: none;
      padding: 12px 24px;
      font-size: 16px;
      cursor: pointer;
    }
    footer { padding: 24px; color: #666; font-size: 14px; }
  </style>
</head>
<body>
  <header>
    <strong>Fixture Co</strong>
  </header>
  <main class="hero">
    <!-- Deliberate finding: image with no alt text -->
    <img src="hero.svg" width="200" height="120">
    <h1>We fix plumbing problems fast.</h1>
    <p>Licensed, insured, 12 years serving this county.</p>
    <button class="cta">Book Now</button>
  </main>
  <footer>&copy; 2026 Fixture Co.</footer>
  <script>
    // Deliberate finding: a console error on load
    console.error("Fixture: simulated third-party script failure");
  </script>
</body>
</html>
```

- [ ] **Step 2: Verify well-formedness and the three deliberate findings**

Run:
```bash
python3 -c "import xml.dom.minidom as m; m.parseString(open('tests/fixtures/website-audit/sample-site/hero.svg').read())" && echo "PASS: hero.svg is well-formed XML"
grep -q '<img src="hero.svg" width="200" height="120">' tests/fixtures/website-audit/sample-site/index.html && ! grep -q 'alt=' tests/fixtures/website-audit/sample-site/index.html && echo "PASS: img has no alt attribute"
grep -q 'color: #e0e0e0' tests/fixtures/website-audit/sample-site/index.html && echo "PASS: low-contrast CTA present"
grep -q 'console.error' tests/fixtures/website-audit/sample-site/index.html && echo "PASS: console error present"
```
Expected: 4 `PASS:` lines.

- [ ] **Step 3: Commit**

```bash
git add tests/fixtures/website-audit/
git commit -m "Add Level 2 test fixture site with 3 deliberate findings"
```

---

### Task 14: End-to-end live validation (real `claude --plugin-dir`, per ADR-010)

**Files:**
- Create: `project-workspace/website-audit-fixture-run/audits/<audit-id>/**` (produced by invoking
  the skill, not authored directly)
- Test: `scripts/validate_website_audit.py` (Task 4) + manual checklist against design spec §1/§8

**Interfaces:**
- Consumes: the entire plugin built in Tasks 1–13.
- Produces: one real, committed audit run proving the whole pipeline works end to end against a
  real (if local) URL, through the real Claude Code plugin dispatch mechanism — not a role-play.
  Per ADR-010 ("Every future module's 'dry run' or 'verify end to end' task must include at least
  one real `claude --plugin-dir` invocation before being considered done, not just a reasoning
  walkthrough") and this project's own standing live-validation requirement, a manual role-play
  substituting for this step is not acceptable.

- [ ] **Step 1: Serve the fixture site locally**

Run (leave running in a background terminal for the rest of this task):
```bash
cd tests/fixtures/website-audit/sample-site && python3 -m http.server 8899
```

- [ ] **Step 2: Invoke the plugin in a fresh, real Claude Code session**

In a new terminal, from the repo root:
```bash
claude --plugin-dir .
```
Start a new conversation and ask for a Standalone Audit:

> Run a Website Audit on http://localhost:8899/. This is a standalone audit, not tied to an
> existing engagement. Use workspace slug `website-audit-fixture-run`. No competitor comparison
> needed.

Let the Orchestrator run Stage 1 → Acquisition → Stage 2 → Stage 3 → Stage 4 to completion without
interrupting it, answering any genuine follow-up question it asks (e.g. project type, if it asks —
answer "Local Service").

- [ ] **Step 3: Confirm the `chrome-devtools` MCP server actually initialized and was actually called**

Inspect the session's tool-call trace (or run with `claude --debug --plugin-dir .` for the initial
load) and confirm:
1. The `chrome-devtools` MCP server started with no errors.
2. At least one `mcp__plugin_ai-design-studio_chrome-devtools__*` tool call actually happened
   (e.g. `navigate_page`, `take_screenshot`) — not skipped or faked.

If the server failed to start, fix `.mcp.json` (Task 1) before continuing — do not proceed with a
manually-constructed acquisition bundle as a substitute.

- [ ] **Step 4: Run the structural validator against the real output**

Run:
```bash
AUDIT_DIR=$(ls -d project-workspace/website-audit-fixture-run/audits/*/ | head -1)
python3 scripts/validate_website_audit.py "$AUDIT_DIR"
```
Expected: `PASS: <audit-dir>`. If it FAILs, fix the relevant reference/agent file from Tasks 5–12
(not the output directly — regenerate by re-running Step 2), then re-run this step.

- [ ] **Step 5: Confirm the fixture's 3 deliberate findings actually surfaced**

Read the produced `report.md` and confirm:
1. `## Observations` includes an `OBS-###` citing the missing `alt` attribute on the hero image,
   sourced from `target/accessibility-tree.json` or `target/dom.html`.
2. `## Observations` includes an `OBS-###` citing the CTA's low text/background contrast, sourced
   from `target/computed-styles.json`.
3. `## Observations` includes an `OBS-###` citing the console error, sourced from
   `target/console.json`.
4. `## Recommendations` includes at least one finding whose `Based on:` cites one of the three
   `OBS-###` IDs above, with `Confidence: High` (all three are directly verifiable from acquisition
   data alone, per Stage 3's Confidence rubric).
5. `## Executive Summary` mentions at least one of the three findings.

If any of the five is missing, fix the relevant reference file (Tasks 8–11) and re-run Step 2 — do
not hand-patch `report.md` directly, since it's meant to be a real pipeline artifact, not a
hand-edited fixture.

- [ ] **Step 6: Stop the local server and commit the real run as a fixture**

```bash
# stop the python3 -m http.server process from Step 1
git add project-workspace/website-audit-fixture-run/
git commit -m "Add Website Audit fixture run — validates Module 2 end-to-end via real claude --plugin-dir session"
```

---

## Self-Review

**Spec coverage.** Design spec §1 (Purpose & Scope) → Tasks 8–9 (19 dimensions walked in Stage 2).
§2 (Two Entry Points) → Task 8. §3.1–§3.3 (Crawler, Competitor Research, Browser Acquisition
Capability) → Tasks 5–7. §3.4–§3.5 (acquisition directory contract, artifact schemas) → Tasks 3, 5.
§3.6 (Immutability) → Task 5's Constraints, Task 6/7's Constraints. §4 (Reasoning Layer, 4 stages) →
Tasks 8–11. §5 (Output Structure, read-only Brain) → Task 12. §6 (`report.md` contract) → Task 2.
§7 (Error Handling) → Task 12's Error Handling section. §8 (Testing & Validation, 3 levels) → Level
1: Tasks 3–4; Level 2: Task 13; Level 3 (a live smoke test against the real web) is explicitly
deferred past this plan per §8's own text ("run manually before releases," not part of a single
module's implementation plan) — Task 14 covers Level 2 (deterministic fixture) with a *real*
`claude --plugin-dir` session per ADR-010, which is stricter than §8's Level 2 requires but not a
substitute for a pre-release Level 3 run against the real internet. §9 (Relationship to Module 1) →
Global Constraints' "Zero changes to Module 1." §11 (New Plugin Surface Area) → matches this plan's
File Structure exactly (`skills/website-audit/`, `agents/`, no other surface added).

**Placeholder scan.** No task step says "add appropriate content," "similar to Task N," or leaves a
code block incomplete — every script, agent, and reference file is written in full inside its task.

**Type/interface consistency.** `OBS-###` format (`\*\*OBS-\d{3}\*\*`), `Source:`/`Based on:`/
`Confidence:` line formats, and the four `## `/`### `/`#### ` heading levels are identical across
Task 2 (contract), Tasks 8–11 (reference file Process sections), and Task 4 (validator regexes) —
verified by construction, since Task 4's fixtures (Task 4 Step 3) are hand-written directly against
Task 2's contract text. `unavailable_fields` values (`dom`, `computed-styles`,
`accessibility-tree`, `performance`, `network`, `console`) match exactly between the corrected
design spec §3.5, Task 3's `OPTIONAL_FIELDS` dict, and Task 5's acquisition procedure. Agent tool
name `mcp__plugin_ai-design-studio_chrome-devtools__*` is identical across Task 1 (server key
`chrome-devtools`), Task 6, and Task 7.

**Scope check.** Single module, single plan, matching Module 1's precedent — no decomposition into
sub-plans needed. Every file this plan creates lives under Module 2's explicit boundary (design
spec §11); Module 3+ surface is not touched.

## Execution Handoff

Plan complete and saved to `docs/superpowers/plans/2026-07-11-module-2-website-audit-implementation.md`. Two execution options:

1. **Subagent-Driven (recommended)** — I dispatch a fresh subagent per task, review between tasks, fast iteration
2. **Inline Execution** — Execute tasks in this session using executing-plans, batch execution with checkpoints

Which approach?
