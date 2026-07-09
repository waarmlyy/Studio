# Studio Brain — Specification

Status: draft, pending user review
Date: 2026-07-09
Companion to: [2026-07-09-ai-design-studio-architecture-design.md](./2026-07-09-ai-design-studio-architecture-design.md)

## 1. Purpose

Studio Brain is not project work. It is the permanent, cross-project knowledge layer that makes
the studio a methodology rather than a wrapper around a model — the intelligence lives here, in
curated, versioned, human-approved notes, not in a prompt that gets rewritten every session. A
new thinking mode, a new project type, a new subagent — all of them get smarter by reading Brain,
not by the underlying model changing.

Design constraints (unchanged from the architecture document, restated here as the canonical
detail):

- **Storage** = plain markdown files with YAML frontmatter, inside `studio-brain/`.
- **Access** = normal filesystem operations (Read/Write/Grep) today; an optional MCP bridge
  (e.g. Obsidian Local REST API) may be added later without touching storage or authoring format.
- **Visualization** = the user opens `studio-brain/` as an Obsidian vault. Obsidian is a viewer,
  never a required runtime dependency — the Brain must work with plain filesystem access alone.

## 2. Taxonomy — folder = note type, domain = tag

The first architecture draft organized folders by domain (`ux/`, `ui/`, `psychology/`,
`branding/`...). That's the wrong axis: a single principle about color contrast is
simultaneously UI, accessibility, and conversion — forcing it into one domain folder means either
duplicating it or picking an arbitrary home. Folders instead follow **note type** (which
determines the note's structure/template); domain becomes a **tag**, so one note can belong to as
many domains as actually apply.

```
studio-brain/
├── manifesto.md                    (singleton — studio identity & philosophy, §4.1)
├── principles/                     (Principle notes — the Principles Engine, §4.2)
├── patterns/                       (Pattern notes — reusable solutions, §4.3)
├── decision-framework/
│   ├── criteria/                   (Criterion Definition notes, §4.4)
│   └── project-types/              (Project Type Profile notes, §4.5)
├── inspiration/                    (Inspiration Reference notes, §4.6)
├── audits/                         (Audit Finding notes, from the Website Audit module, §4.7)
├── project-reviews/                (Project Review / retrospective notes, §4.8)
├── experimental/                   (staging area — mirrors every folder above, §6)
│   ├── principles/
│   ├── patterns/
│   ├── decision-framework/
│   ├── inspiration/
│   ├── audits/
│   └── project-reviews/
└── _templates/                     (one template file per note type, mirrors §4)
```

Nothing is ever written directly into the approved folders. Every new note — regardless of who or
what created it — is born in the matching `experimental/` subfolder and only moves to its
permanent home after explicit approval (§6).

## 3. Tagging system

Frontmatter fields are the source of truth; tags mirror the cross-cutting fields so Obsidian's tag
pane and graph view stay useful. Four tag namespaces:

| Namespace | Values | Purpose |
|---|---|---|
| `#domain/*` | ux, ui, psychology, branding, typography, conversion, design-systems, motion, accessibility, seo, performance | What subject the note is about |
| `#stage/*` | business, discovery, strategy, creative-director, ux-architect, visual-director, production-planner | Which thinking mode(s) should consult this note |
| `#project-type/*` | local-service, saas, ecommerce, personal-brand, startup, enterprise, creative-agency, portfolio, product-landing | Which project types this note is most relevant to (omit if universal) |
| `#status/*` | experimental, approved, deprecated | Mirrors the `status` frontmatter field |

A note can carry multiple `#domain` and `#stage` tags. `#project-type` is optional — most
Principles and Patterns are universal; Decision Framework notes almost always carry one.

## 4. Note types & templates

Every note has YAML frontmatter plus a fixed set of body sections. Filenames are kebab-case.
Principles and Criteria additionally get a short numeric ID (cited inline in reasoning, e.g. "per
P-014"); other note types are referenced by wikilink title since they read more narratively.

### 4.1 Manifesto (singleton: `manifesto.md`)

The studio's identity and philosophy — what kind of work it exists to produce. Read by the
Orchestrator at the start of every session. This is the canonical, evolvable version; the
architecture document's Vision section is a short pointer to it, not a duplicate.

```yaml
---
type: manifesto
status: approved
updated: 2026-07-09
---
```
Body sections: `## What We Build` / `## What We Refuse To Build` / `## How We Think` / `## How We
Talk To Clients` / `## Definition Of Done`.

### 4.2 Principle (`principles/P-###-slug.md`)

A qualitative, explanatory rule the studio believes, with reasoning — the atomic unit of the
Principles Engine (architecture §5).

```yaml
---
id: P-014
type: principle
title: High-contrast CTAs increase conversion in trust-sensitive contexts
status: approved
domain: [conversion, ui]
stage: [creative-director, visual-director]
project_types: [local-service, saas]
confidence: high
source_projects: ["[[acme-plumbing-2026-03]]"]
related: ["[[P-009-cta-placement]]"]
created: 2026-07-09
promoted: 2026-07-12
tags: [#domain/conversion, #domain/ui, #stage/visual-director, #status/approved]
---
```
Body sections: `## Statement` / `## Reasoning` / `## Evidence` / `## Exceptions`.

### 4.3 Pattern (`patterns/slug.md`)

A reusable, concrete solution (a layout, an interaction, a content structure) — more specific than
a Principle, less specific than a finished design.

```yaml
---
type: pattern
title: Sticky mobile CTA bar
status: approved
domain: [ux, conversion]
stage: [ux-architect, production-planner]
project_types: [local-service, ecommerce]
related_principles: ["[[P-014-high-contrast-cta]]"]
source_projects: ["[[acme-plumbing-2026-03]]"]
tags: [#domain/ux, #domain/conversion, #stage/ux-architect]
---
```
Body sections: `## Problem It Solves` / `## Implementation` / `## When Not To Use It` / `## Related Examples`.

### 4.4 Criterion Definition (`decision-framework/criteria/C-slug.md`)

One scoring axis in the Decision Framework's canonical criteria library (architecture §5).

```yaml
---
id: C-conversion
type: criterion-definition
title: Conversion Potential
status: approved
scale: "1-5 (1 = Very Weak, 5 = Excellent)"
description: How strongly this option is likely to move the user toward the primary business goal.
tags: [#status/approved]
---
```

### 4.5 Project Type Profile (`decision-framework/project-types/PT-slug.md`)

Which criteria matter for a given project type, and how much — the weights the Decision Framework
applies once the Orchestrator classifies a project.

```yaml
---
id: PT-saas
type: project-type-profile
title: SaaS
status: approved
weights:
  usability: 30
  information-architecture: 25
  trust: 20
  conversion: 15
  branding: 10
related_principles: ["[[P-021-progressive-disclosure]]"]
tags: [#project-type/saas, #status/approved]
---
```
Weights must sum to 100. New project types, or reweighted existing ones, go through the same
experimental → approved cycle as everything else.

### 4.6 Inspiration Reference (`inspiration/slug.md`)

An analyzed example of a strong digital experience — not a moodboard clipping, an analysis.

```yaml
---
type: inspiration
title: Linear.app — onboarding flow
status: approved
domain: [ux, motion]
project_types: [saas, startup]
source_url: "https://linear.app"
related_principles: ["[[P-033-progressive-onboarding]]"]
tags: [#domain/ux, #domain/motion, #project-type/saas]
---
```
Body sections: `## What It Is` / `## Why It Works` / `## Extractable Principle` / `## Where This Applies`.

### 4.7 Audit Finding (`audits/slug.md`)

Output of the Website Audit module (Module 2) — one specific, reusable finding, distinct from the
one-off audit report itself (which lives in the relevant `project-workspace/`).

```yaml
---
type: audit-finding
title: Low-contrast body text on mobile hurts readability
status: experimental
domain: [accessibility, ui]
source_projects: ["[[competitor-audit-acme-2026-07]]"]
tags: [#domain/accessibility, #domain/ui, #status/experimental]
---
```

### 4.8 Project Review (`project-reviews/slug.md`)

A completed project's retrospective — written by the Knowledge Extraction subagent (Module 5).
This is the note that typically spawns several Principle/Pattern candidates in `experimental/`.

```yaml
---
type: project-review
title: Acme Plumbing — retrospective
status: approved
project_type: local-service
outcome: shipped
proposed_knowledge: ["[[P-014-high-contrast-cta]]", "[[sticky-mobile-cta-bar]]"]
tags: [#project-type/local-service]
---
```
Body sections: `## What Worked` / `## What Didn't` / `## Client Feedback` / `## Reusable Lessons`.

## 5. Wikilink conventions

- Filenames are the wikilink target: `[[P-014-high-contrast-cta]]`, optionally aliased for
  readability in prose: `[[P-014-high-contrast-cta|high-contrast CTAs]]`.
- Every note's `related` / `related_principles` / `source_projects` frontmatter fields are
  wikilinks — this is what makes the Obsidian graph view and backlinks meaningful, and what lets
  an agent doing a filesystem grep discover connected notes.
- Links are asymmetric to declare (a Pattern points to the Principle that justifies it) but
  symmetric to read (Obsidian backlinks surface the reverse direction automatically).

## 6. Knowledge lifecycle

**Creation.** Three entry points, all writing into `experimental/`, never directly into an
approved folder:
1. **Knowledge Extraction subagent** (Module 5) — drafts Project Review + candidate
   Principles/Patterns after a project completes.
2. **Orchestrator, inline** — during Level 2 Deep Review (architecture §5), if it notices
   something worth capturing mid-session, it drafts a candidate note on the spot rather than
   waiting for the project to end.
3. **Manual** — the user can write directly into `experimental/` from Obsidian. This is a
   convention, not an enforced one — the user owns the filesystem and may promote their own notes
   directly if they choose; the staging area exists to keep agent-proposed knowledge honest, not
   to gate the user.

**Review & promotion** — the `brain-review` skill (Module 5) walks `experimental/` one note at a
time: shows content, rationale, and source project(s). Four outcomes per note:
- **Approve** — move to the matching permanent folder, set `status: approved`, `promoted: <date>`.
- **Reject** — delete, or keep with a `status: rejected` note (so the same idea isn't re-proposed
  next project) — user's call at review time.
- **Edit then approve** — user edits content inline before promotion.
- **Keep experimental** — not enough evidence yet; stays staged until another project corroborates
  or contradicts it.

**Deprecation.** A later project never silently overwrites an approved note. A contradiction
produces a new experimental note proposing the revision, linked via `related` to the note it
challenges. At review time the user decides: deprecate the old note (`status: deprecated`, kept
for history, not read by thinking modes) in favor of the new one, or reconcile both as
context-dependent exceptions rather than a true contradiction.

**Hygiene.** Periodic, user-triggered consolidation pass over the whole Brain — same idea as this
environment's own `consolidate-memory` skill: merge near-duplicate notes, flag experimental notes
that have sat unreviewed across several projects, surface contradictions nobody has resolved yet.
Not a Module in its own right — folds into Module 5's scope once there's enough Brain content for
it to matter.

## 7. How the Orchestrator reads Studio Brain

- **Session start** — reads `manifesto.md`.
- **Every thinking mode** — its reference file (architecture §4, `skills/studio-orchestrator/references/*.md`)
  includes an explicit "consult Brain" step: read `principles/` filtered by that mode's `#stage`
  tag, plus any `patterns/` tagged for the current project type.
- **Level 1 lightweight review** (after every mode) — "does this align with our design
  principles?" is answered by checking against the principles just consulted, not a fresh search.
- **Level 2 deep review + Decision Framework** (after Creative Director) — reads
  `decision-framework/project-types/` to classify the project and pull its weight profile, and
  `decision-framework/criteria/` to score each concept.
- **Website Audit (Module 2)** — reads `audits/` for prior findings on similar issues, writes new
  candidates to `experimental/audits/`.

## 8. Explicitly out of scope for this document

- The actual `studio-brain/` folder and its seed content — created during Module 1/Module 2
  implementation, not by this spec.
- The `brain-review` skill's UI/UX — designed when Module 5 is planned.
- Any MCP bridge to a running Obsidian instance — noted as future-compatible (§1), not designed here.
