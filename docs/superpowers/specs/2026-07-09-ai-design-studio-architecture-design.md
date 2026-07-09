# AI Design Studio — Product Vision & Technical Architecture

Status: draft, pending user review
Date: 2026-07-09 (v3 — adds Idea Generation Engine, folds Anti-Template into Critical Reviewer,
adds Art Director thinking mode, references Design DNA + expanded Inspiration Library, extends
the learning loop to philosophy evolution)
Scope: top-level architecture. Each module gets its own spec → plan → implementation cycle.
Companion: [2026-07-09-studio-brain-specification.md](./2026-07-09-studio-brain-specification.md)
— the Brain's taxonomy, note types, and lifecycle are specified there, not duplicated here.

## 1. Vision

We are not building another AI website generator. We are building a **methodology**, encoded as a
knowledge system, that a Claude Code plugin executes — an AI Design Studio that functions like a
world-class digital agency: strategy before visuals, understanding before implementation, thinking
before execution.

Every project moves through:

```
Business → Users → Strategy → Ideas → UX → Visual Identity → Frontend → Quality Review
```

The studio never jumps directly to UI generation. Every visual decision must trace back to a
business or user reason, and every recommendation is explained — the studio teaches while it
works, functioning as a Senior Art Director, UX Lead, Creative Director, and Frontend Architect at
once.

The full, canonical statement of the studio's identity and philosophy lives in
[`studio-brain/manifesto.md`](./2026-07-09-studio-brain-specification.md#41-manifesto-singleton-manifestomd)
(Brain spec §4.1) — it's a living note the Orchestrator reads every session, not a fixed document
frozen in this file. This section is a summary, not the source of truth.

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
  Reinforced explicitly by the Anti-Template check (§6).
- **The studio challenges itself.** Every decision passes through a self-review before the studio
  moves on — see §6, Critical Reviewer.
- **Generate before judging.** Original ideas don't survive an evaluative mindset applied too
  early — see §5, Idea Generation Engine.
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
    │   ├─ Creative Director     ┘  (internally: Idea Generation Engine → evaluation, §5)
    │   ├─ Art Director          ┐
    │   ├─ UX Architect          │
    │   ├─ Visual Director       │  Module 3
    │   └─ Production Planner    ┘
    │
    ├─ Idea Generation Engine (§5) — generative; runs at the start of Creative
    │   Director's turn, before any evaluation happens
    │
    ├─ Quality Layer (not a mode — runs alongside every mode, §6)
    │   ├─ Critical Reviewer — Level 1 (lightweight, after every mode;
    │   │    includes the Anti-Template check)
    │   ├─ Critical Reviewer — Level 2 (deep, after Creative Director,
    │   │    before Art Director begins)
    │   └─ Decision Framework (§7) — invoked by Level 2, and later by any
    │        explicit choice: Hero A/B, video vs photo, dark vs light, etc.
    │
    ├─ Design Principles Engine (§4) — mandatory-consult layer every
    │   thinking mode and the Quality Layer reads from before deciding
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
    └─ Studio Brain (permanent, curated, cross-project knowledge — full spec
        in the companion document; includes Design DNA and an expanded
        Inspiration research library, §10)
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

**This still holds after Art Director, the Idea Generation Engine, and the Anti-Template check.**
None of them are new thinking modes, and none are new subagents — they're layers/engines the
existing modes run through or invoke, same relationship the Principles Engine already has to every
mode. One deliberate addition to the sequential mode list: Art Director (§9 explains why it isn't
folded into Visual Director instead).

## 4. Design Principles Engine

A Principle (Brain spec §4.2) is a qualitative, explanatory rule the studio believes, with
reasoning behind it — e.g. "high-contrast CTAs increase conversion in trust-sensitive contexts,
because trust-building requires an unambiguous next step." Principles are **generalizable**: they
claim to hold for any studio doing this kind of work, because they're grounded in psychology,
usability, or business mechanics — not in this studio's personal taste. (Compare Design DNA, Brain
spec §4.3, consulted by Art Director — same mechanism, opposite claim: "this is ours," not "this
is universally true.")

This is formalized as an **engine**, not just a folder, because consulting it is mandatory, not
optional:

- Every thinking mode's reference file (`skills/studio-orchestrator/references/*.md`) has an
  explicit "consult Principles" step, reading `studio-brain/principles/` filtered by that mode's
  `#stage` tag before it reasons or recommends.
- Critical Reviewer Level 1's "does this align with our design principles?" check (§6) is answered
  by checking the decision against the principles already consulted for that mode — not a fresh
  search each time.
- Decision Framework project-type profiles (§7) cite the principles that justify their weighting.
- When the studio explains a recommendation to the user, it names the principle by ID ("per
  P-014...") rather than asserting taste.

Principles themselves are permanent-knowledge content and follow the full Studio Brain lifecycle
(creation → experimental → review → approved) specified in the companion document — this section
only defines their *role* in the architecture, not their format.

## 5. Idea Generation Engine

Runs at the very start of Creative Director's turn, before any evaluation happens — a generative
engine, the structural mirror of the Decision Framework (§7), which is evaluative. Together they
give Creative Director's mode two clearly separated postures — diverge, then converge — instead of
blurring generation and judgment into one undifferentiated pass, which is the default failure mode
of LLM-driven design tools: reach for the first plausible idea and elaborate it, rather than
genuinely exploring alternatives first.

**Output.** A batch of raw concept seeds (target 5–8, tunable during Module 1 implementation) —
metaphors, narratives, unexpected angles, points of view. Not fully-formed concepts yet. The batch
deliberately includes a few provocative/"unreasonable" directions alongside safer ones: safe ideas
are exactly what Decision Framework is good at ranking later, so the Idea Generation Engine's job
is to make sure the safe idea isn't the *only* idea on the table when that ranking happens.

**What it reads.** Light-touch only — `inspiration/` and `design-dna/` (Brain spec §4.7, §4.3) for
creative fuel. Deliberately skips `principles/` and `decision-framework/` at this stage: pulling in
evaluative criteria this early would collapse the search space before it's had a chance to open up.

**Handoff.** Creative Director's evaluative phase narrows the raw batch to 2–3 strong candidates.
Those get scored via Critical Reviewer Level 2 + Decision Framework (§6, §7) — evaluation still
happens, just after generation, not fused into it.

**Why not a 9th thinking mode.** Same reasoning as Decision Framework not being a mode: it's a
mechanism one mode (Creative Director) invokes internally, not a distinct conversational posture
that needs its own reference file and stage tag. Modeling it as an engine keeps the sequential
mode list from growing every time we add a new kind of *reasoning move* rather than a new *stage
of the project*.

## 6. Critical Reviewer (Quality Layer)

Not a thinking mode, and not a subagent — a quality layer the Orchestrator runs alongside the
sequence of modes, so the studio challenges its own output before committing to it. Two levels:

**Level 1 — lightweight, after every thinking mode.** Before transitioning to the next mode, a
short internal self-check:
- Do I have enough information?
- Am I making assumptions?
- Is there a stronger alternative?
- Does this support the business goals?
- Does this align with our design principles? (§4)
- **Does this feel generic, overused, or interchangeable with a competitor? Does it have
  personality?** — the Anti-Template check.
- Should I ask the client another question before continuing?

This is deliberately cheap and silent — it should not interrupt the conversation unless it
surfaces something that actually needs the user's input (a missing fact, an unresolved
assumption, a solution that reads as generic). Most of the time it passes without the user seeing
it happen.

**Level 2 — deep, after Strategy and Creative Direction, before Art Director begins.** The
highest-leverage checkpoint: challenging the chosen concept from multiple angles before investing
design time in it — business perspective, user perspective, UX perspective, branding perspective,
conversion perspective, technical feasibility, **originality**, **competitive differentiation**
(the Anti-Template check's deep-review counterpart). This is where the **Decision Framework** (§7)
gets applied to score and compare concept candidates. The goal is to improve or replace a weak
concept here, while it's still cheap to change.

Level 2 sits structurally between Creative Director and Art Director in the mode sequence, but it
is the Quality Layer running, not a sixth thinking mode — it doesn't get its own reference file in
the same sense; it's a checklist the Orchestrator runs before advancing.

### Why the Anti-Template check isn't its own layer

It was proposed as a fourth, separate mechanism. Folding it into Critical Reviewer instead — as a
named, explicit sub-check at both levels — keeps the Quality Layer to **one** system (Critical
Reviewer, using Decision Framework and Principles Engine as its inputs) instead of four
overlapping ones asking similar questions at similar moments. "Does this feel generic" is a review
question in exactly the same sense "does this align with our principles" is; giving it its own
top-level box in the architecture would suggest it runs on a different cadence or trigger than the
rest of the self-review, which it doesn't. It keeps its own name and explicit presence in the
checklist — just not its own plumbing.

## 7. Decision Framework

Originally scoped as "Concept Scoring" — renamed and generalized, because the studio needs to make
this kind of explicit, comparable decision constantly, not just once at concept selection: Hero A
or B, video or photo, dark or light theme, animate or not, long-form or short landing page. One
framework, reused everywhere a real choice needs to be made explicit instead of asserted.

**Step 1 — classify the project.** The Orchestrator identifies a project type during Discovery/
Strategy: Local Service, SaaS, E-commerce, Personal Brand, Startup, Enterprise, Creative Agency,
Portfolio, Product Landing Page. The list is not fixed — new project types are proposed the same
way any other knowledge is (Brain spec §6).

**Step 2 — pull the weight profile.** Each project type has a Project Type Profile (Brain spec
§4.6) assigning a weight to each relevant criterion, summing to 100%. Example:

| Criterion | Local Service | Creative Agency | SaaS |
|---|---|---|---|
| Conversion | 35% | 10% | 15% |
| Trust | 25% | — | 20% |
| Usability | 20% | 15% | 30% |
| Branding | 10% | 25% | 10% |
| Memorability | 5% | 20% | — |
| Originality | 5% | 30% | — |
| Information Architecture | — | — | 25% |

Criteria themselves are drawn from a canonical library (Brain spec §4.5: Criterion Definitions),
not redefined per project — a project type *selects and weights* a subset of the library, it
doesn't invent new criteria inline.

**Step 3 — score.** Each option is scored 1–5 per selected criterion (1 = Very Weak, 5 =
Excellent). The final score is the project type's weighted sum.

**Purpose is transparency, not precision.** The Decision Framework doesn't produce a "correct"
answer — it forces the studio (and the user) to see *why* one option beats another in a way that's
explicit, comparable across options, and adapted to what actually matters for this kind of
project, instead of an unexamined aesthetic call.

The framework's data (criteria library, project type profiles) is Studio Brain content and follows
the same experimental → approved lifecycle as everything else — this section defines the
mechanism; the companion document defines the notes that back it.

## 8. Role Reconciliation

The original 8-role brief doesn't map 1:1 onto this architecture (§3 explains why it's one
Orchestrator rather than 8 agents in the first place). Explicit mapping:

| Original role | Where it lives now |
|---|---|
| Business Consultant | Thinking Mode |
| Discovery Specialist | Thinking Mode |
| *(new)* Strategy | Thinking Mode — bridges Discovery and Creative Director; was implicit before |
| Creative Director | Thinking Mode — internally runs Idea Generation Engine (§5) then evaluates |
| *(new)* Art Director | Thinking Mode — inserted between Creative Director and UX Architect (§9) |
| UX Architect | Thinking Mode |
| Visual Director | Thinking Mode — systemizes what Art Director directed, onto what UX Architect structured (§9) |
| *(new)* Production Planner | Thinking Mode — turns the approved direction into a concrete brief for Frontend Engineer |
| Frontend Engineer | Subagent — code generation is heavy and self-contained |
| Quality Reviewer | Split into 3 subagents: Design Critique, Accessibility Review, Performance Review — narrower, parallelizable |
| Design Mentor | **Removed as a stage.** Teaching is a cross-cutting behavior of every thinking mode, not a final step. |
| *(new)* Critical Reviewer | **Not a role — a Quality Layer** (§6) running alongside every mode. |

## 9. Art Director vs Visual Director

Both are new-ish additions concerned with "visual" work, which risks sounding redundant — worth
resolving explicitly rather than leaving it fuzzy:

- **Art Director** runs immediately after Creative Director, *before* UX Architect. It sets the
  artistic direction of the concept itself — mood, rhythm, hierarchy, visual metaphor, overall
  artistic coherence — the way a real agency's Art Director partners tightly with the Creative
  Director on how a concept should *feel*, before any structure exists to constrain it. Reads
  Design DNA as its primary input (Brain spec §4.3, and §7 for how it's read at runtime).
- **Visual Director** runs after UX Architect. It systemizes the direction Art Director set into
  a concrete, executable visual design system — color palette, type scale, component visual
  language, spacing — applied onto the actual UX structure that now exists.

Art Director = artistic point of view, early, unconstrained by structure. Visual Director =
disciplined system, later, constrained by the structure UX Architect built. Different job, right
next to each other in the sequence — not a duplicate.

## 10. Repository Structure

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
│   │   ├── SKILL.md                     (entry point; sequences thinking modes + Quality Layer)
│   │   └── references/
│   │       ├── business-consultant.md
│   │       ├── discovery.md
│   │       ├── strategy.md
│   │       ├── creative-director.md
│   │       ├── idea-generation-engine.md  (§5, invoked by creative-director.md)
│   │       ├── critical-reviewer.md     (Quality Layer, both levels + Anti-Template — §6)
│   │       ├── decision-framework.md    (§7)
│   │       ├── art-director.md          (Module 3)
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
├── studio-brain/                        (Obsidian-compatible vault; curated, permanent —
│                                          full taxonomy in the companion document)
│   ├── manifesto.md
│   ├── principles/
│   ├── design-dna/
│   ├── patterns/
│   ├── decision-framework/{criteria,project-types}/
│   ├── inspiration/
│   ├── audits/
│   ├── project-reviews/
│   ├── experimental/                    (mirrors all of the above — see Brain spec §6)
│   └── _templates/
└── project-workspace/                   (ephemeral, per client, archived on completion)
    └── <client-slug>/
        ├── brief.md
        ├── concept.md
        └── ...
```

Folders are organized by **note type**, not domain (`ux/`, `psychology/`, `branding/`... are tags,
not folders) — see Brain spec §2 for why the domain-as-folder version in the first draft of this
document was wrong (a single principle can span UX, accessibility, and conversion at once; forcing
it into one folder means duplicating it or picking arbitrarily).

## 11. Studio Brain

Full specification — taxonomy, note types and templates, tagging, wikilink conventions, and the
experimental → approved lifecycle — lives in the companion document:
[2026-07-09-studio-brain-specification.md](./2026-07-09-studio-brain-specification.md). This
section only covers what's needed to understand how the Orchestrator uses it.

Three independent layers, deliberately decoupled so Obsidian is never a hard dependency:

- **Storage** — plain markdown files with frontmatter and wikilinks.
- **Access** — Claude Code agents read/write via normal filesystem operations. An optional MCP
  bridge (e.g. Obsidian Local REST API) can be added later without changing storage or authoring.
- **Visualization** — the user opens `studio-brain/` as an Obsidian vault for graph view,
  backlinks, and browsing. Obsidian is a viewer, never a required runtime dependency.

**Growth model — nothing enters permanently without approval.** After a completed project, the
Knowledge Extraction subagent (Module 5) drafts candidate notes with reasoning and evidence into
`studio-brain/experimental/`. The `brain-review` skill presents each candidate to the user one at
a time; on approval it moves to its permanent home. This keeps the Brain accurate and intentional
instead of accumulating noise or contradictions.

Two additions beyond the original scope:
- **Design DNA** (`studio-brain/design-dna/`, Brain spec §4.3) — the studio's own taste (visual
  language, composition, typography, color, motion, aesthetics), distinct from Principles because
  it claims to be *ours*, not universally true. Starts empty; the user seeds it manually before
  Art Director (Module 3) has anything to read.
- **Inspiration Library** (`studio-brain/inspiration/`, Brain spec §4.7) — expanded from a simple
  reference list into a full research library: every entry is dissected across business context,
  emotional read, layout, typography, spacing, motion, psychology, conversion mechanics,
  extractable principles, *and* what specifically not to copy.

Even in Module 1, before any writing happens, thinking modes **read** from Studio Brain — each
reference file instructs the Orchestrator to consult relevant Brain content (Principles Engine,
§4) and cite which principle informed a decision. The write/promotion path (Module 5) is deferred
because there's nothing meaningful to extract until a real project has been completed end-to-end
— except Design DNA, which needs manual seeding regardless, since it can't be inferred from zero
shipped projects.

## 12. Website Audit (Module 2, scoped only — full design gets its own spec)

Input: a URL, screenshots, or a Figma file. Output: a deep, multi-dimensional review — business
clarity, positioning, UX, UI, hierarchy, typography, spacing, color, accessibility,
responsiveness, trust, conversion, branding, content, SEO, performance, interaction, motion,
consistency. For every issue: what's wrong, why, user impact, business impact, how to fix it,
priority.

Built as a subagent (`website-audit-crawler`, `competitor-research`) invoked from a dedicated
`website-audit` skill, reusing the same reasoning principles and Studio Brain established by the
Orchestrator in Module 1 — this module doesn't invent its own voice, it inherits the one already
built. A strong competitor site analyzed during an audit is a natural candidate for the
Inspiration Library (§11) — the audit subagent can propose one the same way Knowledge Extraction
does.

## 13. Implementation Roadmap

1. **Module 1 — Studio Orchestrator MVP.** Business Consultant → Discovery → Strategy → Creative
   Director thinking modes, **plus the Quality Layer (Critical Reviewer L1+L2, including the
   Anti-Template check), the Decision Framework applied to concept selection, and the Idea
   Generation Engine feeding Creative Director** — this is a real scope increase over the first
   draft of this roadmap, called out explicitly rather than absorbed silently. Full context
   retained across the conversation, teaching throughout, reads (but does not yet write to) Studio
   Brain. Success: can run a complete discovery + concept session on a real client brief end to
   end, including a divergent ideation pass and a Level 2 review that scores 2–3 concept
   candidates against a weighted profile.
2. **Module 2 — Website Audit.** Reuses Module 1's reasoning and Brain. Success: can produce a
   professional-grade audit of a real site or competitor.
3. **Module 3 — Art Director / UX Architect / Visual Director / Production Planner.** Extends the
   Orchestrator past concept selection through to a concrete, implementation-ready production
   brief. Requires the user to have seeded at least a handful of Design DNA notes before this
   module is useful. The Decision Framework gets its second real workout here on granular choices
   (Hero A/B, video vs photo, etc.), not just concept-level ones.
4. **Module 4 — Frontend Engineer + QA subagents.** Turns the Production Planner's brief into real
   code, gated by Design Critique / Accessibility Review / Performance Review before delivery.
5. **Module 5 — Studio Brain learning loop.** Knowledge Extraction subagent + `brain-review`
   promotion workflow, including manifesto-revision proposals when a project reveals something
   about the studio's own philosophy, not just a reusable pattern. Placed last because it needs at
   least one real completed project (Modules 1–4) to have anything worth extracting.

Each module must be production-ready and independently useful before the next one starts.

## 14. Open Questions / Future Extensibility

- Exact `.claude-plugin/plugin.json` schema — verified when Module 1 is planned, not assumed here.
- Whether thinking modes should ever run in parallel (e.g., Business Consultant and Discovery
  exploring independent questions at once) is deferred; the MVP assumes strictly sequential modes.
- The project-type list (§7) and criteria library (Brain spec §4.5) are seeded with the examples
  above but are meant to grow — neither is a closed set.
- Idea Generation Engine's batch size (5–8 suggested) and how "unreasonable" the provocative
  directions should get are tuning parameters, not fixed — revisit once Module 1 has real usage.
- Design DNA seeding: the studio has no taste before it has shipped work, so the user manually
  authoring the first handful of Design DNA notes is a real prerequisite for Module 3, not
  optional polish. Worth doing as a small manual exercise between Module 1 and Module 3.
- SaaS evolution (multi-tenant, hosted Studio Brain, billing) is explicitly out of scope. Nothing
  above should be complicated in anticipation of it.
