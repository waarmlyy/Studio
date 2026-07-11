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

0. **Capability check, before anything else.** Confirm at least one
   `mcp__plugin_ai-design-studio_chrome-devtools__*` tool is actually available to you. If none is
   available, stop immediately — do not proceed to step 1, do not attempt any other tool or
   technique. See Degradation Rules below for exactly what "stop" means.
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
2. **You do not copy the supplied images yourself — you have no file-copy tool, by design.** The
   Orchestrator places each supplied image into `screenshots/`, named `<viewport-label>.png`,
   before dispatching you (resolving any unclear image-to-viewport mapping with the user directly;
   see `skills/website-audit/SKILL.md`'s Acquisition step). You have no tool to inspect the
   filesystem, so do not attempt to confirm `screenshots/`'s contents — proceed directly to Step 3.
   Whether the expected files actually landed is checked downstream, by the Orchestrator's own copy
   step and by `scripts/validate_website_audit.py`, not by you.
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
- A URL supplied, the required `mcp__plugin_ai-design-studio_chrome-devtools__*` browser tooling is
  unavailable, or navigation fails → **terminate immediately** and report the failure up to the
  calling Orchestrator stage (design spec §3.3, §7), stating plainly which capability is missing or
  what navigation error occurred.
- **On any capability failure, write zero files.** This is absolute, not a judgment call: no
  `meta.json`, no status marker, no failure receipt, no placeholder, no partial bundle artifact of
  any kind under `acquisition/<target|competitors/slug>/` — not even one that honestly labels
  itself as failed. The only valid output on failure is the error report returned directly to the
  calling Orchestrator in your final response; nothing is written to disk. A capability failure and
  a successful acquisition are the only two outcomes, and the difference between them must be
  visible from the presence or absence of the entire directory's contents, not from a status field
  inside a file that shouldn't exist.
- **Never substitute a different implementation for the missing capability.** This is absolute, not
  a judgment call: no Playwright, no Puppeteer, no `chromium`/`google-chrome`/any other browser
  binary discovered on the machine, no Bash-based probing for an alternative browser automation
  path, and no other improvised technique — regardless of whether it would technically produce
  schema-valid output. The Browser Acquisition Capability is v1-locked to
  `mcp__plugin_ai-design-studio_chrome-devtools__*` tools only; a different backend is only
  legitimate if a future version of this document explicitly names it as a supported acquisition
  path. Producing evidence through an undocumented execution path is worse than producing no
  evidence at all — failing fast and loudly is the correct, expected behavior when the required
  capability is missing, not a fallback of last resort.
