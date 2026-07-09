# AI Design Studio — Product Vision & Technical Architecture

Status: draft, pending user review
Date: 2026-07-09
Scope: top-level architecture. Each module gets its own spec → plan → implementation cycle.

## 1. Vision

We are not building another AI website generator. We are building an AI Design Studio that
functions like a world-class digital agency: strategy before visuals, understanding before
implementation, thinking before execution.

Every project moves through:

```
Business → Users → Strategy → Ideas → UX → Visual Identity → Frontend → Quality Review
```

The studio never jumps directly to UI generation. Every visual decision must trace back to a
business or user reason. Every recommendation is explained — the studio teaches while it works,
functioning as a Senior Art Director, UX Lead, Creative Director, and Frontend Architect at once.

This is an internal productivity system for the user's own agency/freelance work, built as a
Claude Code plugin. It may evolve into a SaaS product later, but that is explicitly out of scope
for now — nothing in this architecture should be designed around a future multi-tenant product at
the cost of present-day usability.

## 2. Core Philosophy

- **Strategy before visuals.** The studio must never make visual decisions based on aesthetics alone.
- **Every decision is justified.** For every important recommendation: why this, what alternatives
  exist, why they're weaker, how it affects business/users/conversion/trust/branding/implementation.
- **Never template-looking.** Existing generic design skills are tools, not the studio's
  intelligence — their output is always critiqued, improved, or replaced, never accepted blindly.
- **Build incrementally.** Each module is production-ready and immediately useful in real client
  work before the next one starts.

## 3. Architecture Overview

```
Studio Orchestrator
    │
    ├─ Thinking Modes (run in the main conversation thread, share full context)
    │   ├─ Business Consultant   ┐
    │   ├─ Discovery             │  Module 1 (MVP)
    │   ├─ Strategy              │
    │   ├─ Creative Director     ┘
    │   ├─ UX Architect          ┐
    │   ├─ Visual Director       │  Module 3
    │   └─ Production Planner    ┘
    │
    ├─ Subagents (isolated context, heavy or parallelizable work)
    │   ├─ Website Audit + Competitor Research     → Module 2
    │   ├─ Frontend Engineer                       → Module 4
    │   ├─ Design Critique / A11y / Performance     → Module 4
    │   └─ Knowledge Extraction                    → Module 5
    │
    ├─ Existing Claude Skills (execution tools, not intelligence)
    │   premium-landing, landing-pro, ui-ux-pro-max, frontend-design, etc.
    │   Invoked by Frontend Engineer / Visual Director when useful. The Orchestrator
    │   always critiques their output; generic/template output is improved or replaced.
    │
    ├─ MCP integrations (tools)
    │   Figma MCP, 21st.dev/Magic MCP — invoked when available and useful.
    │   (Next.js, Tailwind, shadcn/ui, Framer Motion are the *output stack* the
    │   Frontend Engineer writes code in — not MCP servers. Corrected from the
    │   original brief, which conflated the two.)
    │
    └─ Studio Brain (permanent, curated, cross-project knowledge)
        Storage = markdown files  →  Access = filesystem today, MCP bridge optional later
        →  Visualization = Obsidian (opened as a vault over the same folder)
```

### Why one Orchestrator instead of 8 separate agents

The original brief implicitly proposed one subagent per role. We deviated from that on purpose.

Subagents get an isolated context window and return a single final answer — that breaks the
studio's core value: business, discovery, strategy, and creative decisions must visibly build on
each other, and the studio must be able to explain its reasoning and challenge its own earlier
assumptions as the project progresses. A Business Consultant subagent has no visibility into what
the Discovery subagent learned five minutes ago.

Instead, the strategic/creative reasoning lives in **one Orchestrator** that switches thinking
modes while keeping full project context — this reads as one continuous, self-questioning
conversation with a senior agency lead, not a sequence of disconnected reports.

Subagents are reserved for work that is genuinely self-contained, heavy, or benefits from
parallelism: crawling and analyzing a website, generating a large amount of frontend code,
running a narrow accessibility/performance check, or extracting lessons from a finished project.
None of that needs the Orchestrator's conversational context, and isolating it keeps the main
thread focused on design reasoning instead of code or raw audit data.

### Role reconciliation

The original 8-role brief doesn't map 1:1 onto this architecture. Explicit mapping:

| Original role | Where it lives now |
|---|---|
| Business Consultant | Thinking Mode |
| Discovery Specialist | Thinking Mode |
| *(new)* Strategy | Thinking Mode — bridges Discovery and Creative Director; was implicit before |
| Creative Director | Thinking Mode |
| UX Architect | Thinking Mode |
| Visual Director | Thinking Mode |
| *(new)* Production Planner | Thinking Mode — turns the approved direction into a concrete brief for Frontend Engineer |
| Frontend Engineer | Subagent — code generation is heavy and self-contained |
| Quality Reviewer | Split into 3 subagents: Design Critique, Accessibility Review, Performance Review — narrower, parallelizable |
| Design Mentor | **Removed as a stage.** Teaching is a cross-cutting behavior of every thinking mode, not a final step. A separate mentor stage would just repeat what should already be happening throughout. |

## 4. Repository Structure

Two artifacts with different lifecycles must not be mixed:

- **Studio Brain** — permanent, curated, cross-project knowledge. Lives for years.
- **Project Workspace** — one client engagement's working files. Lives from kickoff to delivery, then gets archived.

```
studio/                                  (this repo — the plugin itself)
├── .claude-plugin/
│   └── plugin.json                      (Claude Code plugin manifest — exact schema
│                                          verified during Module 1 implementation)
├── skills/
│   ├── studio-orchestrator/
│   │   ├── SKILL.md                     (entry point; sequences thinking modes)
│   │   └── references/
│   │       ├── business-consultant.md
│   │       ├── discovery.md
│   │       ├── strategy.md
│   │       ├── creative-director.md
│   │       ├── ux-architect.md          (Module 3)
│   │       ├── visual-director.md       (Module 3)
│   │       └── production-planner.md    (Module 3)
│   ├── website-audit/                   (Module 2)
│   │   └── SKILL.md
│   └── brain-review/                    (Module 5 — promotion workflow)
│       └── SKILL.md
├── agents/
│   ├── website-audit-crawler.md         (Module 2)
│   ├── competitor-research.md           (Module 2)
│   ├── frontend-engineer.md             (Module 4)
│   ├── design-critique.md               (Module 4)
│   ├── accessibility-review.md          (Module 4)
│   ├── performance-review.md            (Module 4)
│   └── knowledge-extraction.md          (Module 5)
├── studio-brain/                        (Obsidian-compatible vault; curated, permanent)
│   ├── principles/
│   ├── ux/  ui/  psychology/  branding/  typography/
│   ├── conversion/  design-systems/  motion/  accessibility/
│   ├── patterns/  audits/  project-reviews/
│   ├── experimental/                    (staged, not yet approved — see §5)
│   └── _templates/
└── project-workspace/                   (ephemeral, per client, archived on completion)
    └── <client-slug>/
        ├── brief.md
        ├── concept.md
        └── ...
```

## 5. Studio Brain

Three independent layers, deliberately decoupled so Obsidian is never a hard dependency:

- **Storage** — plain markdown files with frontmatter and wikilinks, inside `studio-brain/`.
- **Access** — Claude Code agents read/write via normal filesystem operations (Read/Write/Grep).
  An optional MCP bridge (e.g. Obsidian Local REST API) can be added later without changing
  storage or how content is authored.
- **Visualization** — the user opens `studio-brain/` as an Obsidian vault for graph view,
  backlinks, and browsing. Obsidian is a viewer, never a required runtime dependency.

**Growth model — nothing enters permanently without approval.** After a completed project, the
Knowledge Extraction subagent (Module 5) drafts candidate notes — lessons, patterns, rules — with
reasoning and evidence, and writes them to `studio-brain/experimental/`. A `brain-review` skill
then presents each candidate to the user one at a time: content, rationale, source project. On
approval, the note moves into its permanent taxonomy folder with proper tags/wikilinks; on
rejection it's dropped (or kept with a rejection note, to avoid re-proposing the same idea). This
keeps the Brain accurate and intentional instead of accumulating noise or contradictions.

Even in Module 1, before any writing happens, thinking modes **read** from Studio Brain — each
reference file (e.g. `business-consultant.md`) instructs the Orchestrator to consult relevant
Brain folders and cite which principle informed a decision. The write/promotion path (Module 5)
is deferred because there's nothing meaningful to extract until a real project has been completed
end-to-end.

## 6. Website Audit (Module 2, scoped only — full design gets its own spec)

Input: a URL, screenshots, or a Figma file. Output: a deep, multi-dimensional review — business
clarity, positioning, UX, UI, hierarchy, typography, spacing, color, accessibility,
responsiveness, trust, conversion, branding, content, SEO, performance, interaction, motion,
consistency. For every issue: what's wrong, why, user impact, business impact, how to fix it,
priority.

Built as a subagent (`website-audit-crawler`, `competitor-research`) invoked from a dedicated
`website-audit` skill, reusing the same reasoning principles and Studio Brain established by the
Orchestrator in Module 1 — this module doesn't invent its own voice, it inherits the one already
built.

## 7. Implementation Roadmap

1. **Module 1 — Studio Orchestrator MVP.** Business Consultant → Discovery → Strategy → Creative
   Director thinking modes, full context retained across the conversation, teaching throughout,
   reads (but does not yet write to) Studio Brain. Success: can run a complete discovery + concept
   session on a real client brief end to end.
2. **Module 2 — Website Audit.** Reuses Module 1's reasoning and Brain. Success: can produce a
   professional-grade audit of a real site or competitor.
3. **Module 3 — UX Architect / Visual Director / Production Planner.** Extends the Orchestrator
   past concept selection through to a concrete, implementation-ready production brief.
4. **Module 4 — Frontend Engineer + QA subagents.** Turns the Production Planner's brief into real
   code, gated by Design Critique / Accessibility Review / Performance Review before delivery.
5. **Module 5 — Studio Brain learning loop.** Knowledge Extraction subagent + `brain-review`
   promotion workflow. Placed last because it needs at least one real completed project (Modules
   1–4) to have anything worth extracting.

Each module must be production-ready and independently useful before the next one starts.

## 8. Open Questions / Future Extensibility

- Exact `.claude-plugin/plugin.json` schema — verified when Module 1 is planned, not assumed here.
- Whether thinking modes should ever run in parallel (e.g., Business Consultant and Discovery
  exploring independent questions at once) is deferred; the MVP assumes strictly sequential modes.
- SaaS evolution (multi-tenant, hosted Studio Brain, billing) is explicitly out of scope. Nothing
  above should be complicated in anticipation of it.
