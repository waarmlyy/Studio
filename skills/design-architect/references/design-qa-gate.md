# Design QA Gate

## Purpose

Fifth stage of `design-architect` (design spec §13) — an independent reasoning stage that reviews
the draft `implementation-specification.md` Implementation Specification Generation already wrote to
disk (never from conversation memory, the same discrete-write discipline Module 3 established for
the identical reason). Never generates new design ideas of its own — creative exploration belongs
exclusively to Direction Generation, implementation detail belongs exclusively to Implementation
Specification Generation, this stage belongs exclusively to validation.

## When This Runs

Immediately after Implementation Specification Generation writes or re-writes the draft
(`references/spec-generation.md`), every time — including the first pass and every correction pass.

## Process

1. Read `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/implementation-specification.md`
   from disk in full. Never rely on what this conversation remembers writing.
2. Run **Objective validation** — structural presence and shape checks; "determinism" and
   "completeness" below are reasoning judgments about the content, not mechanical checks, and are
   labeled honestly rather than as guaranteed:
   - Implementation completeness — every one of the fourteen sections (Task 4) is populated with
     concrete content, not a placeholder.
   - Determinism — no section leaves a reader able to identify multiple still-valid options (design
     spec §9's rule).
   - Internal consistency — no section contradicts another (e.g. a token value used two different
     ways, a component named in `## Component Decisions` that never appears in `## Block-by-Block
     Implementation Notes` where the brief calls for it).
   - Design Constraints compliance — the draft itself does not violate its own `## Design
     Constraints` list.
   - Component Resolver compliance — every `## Component Decisions` entry's `Executable
     resolution:` is Mandatory-tier only (never a Preferred/Optional provider).
   - Accessibility targets present — WCAG level, contrast ratio, keyboard navigation, focus order,
     screen-reader expectations, reduced-motion policy all stated.
   - Responsive rules present — an adaptation strategy stated for every block named in
     `## Layout Rules`/`## Block-by-Block Implementation Notes`.
   - Token consistency, including state variants — every interactive token/component states
     hover/focus/active/disabled/error values, not only a base value.
   - Motion consistency — `## Motion Specification` reads as one coherent language, not
     contradictory or arbitrary per-element choices.
   - Content & Microcopy Specification present and covering every user-visible string named in
     `## Interaction Specification`'s flows.
3. Run **Design quality validation** — requires reasoning, always includes written justification,
   never a bare pass/fail: originality, conversion quality, visual hierarchy, trust-building,
   clarity, cognitive load, perceived quality, balance between creativity and usability.
4. For every issue found (either category), record a standardized finding: Severity, Category,
   Affected section, Explanation, Why it matters, Suggested correction — the same shape this
   project's own code-review process uses, applied to a design specification instead of code.
5. **Decision:**
   - **No findings:** pass. `Approved` — continue to Handoff.
   - **Findings found, this is attempt 1 or 2 of the correction budget:** fail. Hand the complete
     findings list back to Implementation Specification Generation for a targeted correction pass —
     never generate a replacement specification here; this stage only names what is wrong.
   - **Findings found, this is attempt 3 (2 correction attempts already exhausted):** stop. `QA
     exhausted` — continue to Handoff with the full findings history from all attempts and a concise
     explanation of why automatic convergence was not achieved. `QA exhausted` does not imply the
     specification is wrong — only that this module's own quality bar was not met within its
     correction budget; the remaining issue may be a genuine judgment call for the user.

## Output

A decision plus findings, not a file write (design spec §5, §13 — this stage never writes): either
**pass** (`Approved`, continue to Handoff) or **fail with findings** (continue the correction loop,
or escalate as `QA exhausted` once the budget is spent).

## Consumes

- The draft `implementation-specification.md`, read from disk
  (`references/spec-generation.md`'s output).

## Produces

- A pass/fail decision plus standardized findings, consumed by the Bounded Correction Loop
  (`SKILL.md` Sequencing) and by Handoff's `## QA History` (`references/handoff.md`).
