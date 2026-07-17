# Direction Generation

## Purpose

Second stage of `design-architect` (design spec §7) — the creative heart of the pipeline. Generates
several strategically distinct creative directions from Module 3's constraints, each a defensible,
evidence-backed argument, then pauses for the user to choose exactly one (User Selection, design
spec §8) before any implementation-specification work begins.

## When This Runs

Immediately after Setup passes (`references/setup.md`).

## Process

1. **Generate 4–6 directions, quality over quantity.** Each must represent a genuinely different
   product strategy — never differing only by color, typography, or decorative skin (e.g. Premium
   Editorial, Trust-focused Corporate, Conversion-first SaaS, Luxury Minimal, Emotional
   Storytelling, Interactive Experience — illustrative examples, not a fixed taxonomy). If the
   business genuinely supports only three meaningfully distinct strategies, generate three —
   padding to a target count with near-duplicates is a defect, not thoroughness.
2. For every direction, write out, as a defensible argument rather than a description: design
   philosophy, target audience, emotional impression, visual language, art direction, color
   strategy, typography strategy, layout philosophy, component philosophy, motion philosophy, UX
   principles, conversion strengths, weaknesses/tradeoffs, suggested imagery/illustration/iconography
   style, suggested component libraries, suggested animation style, and real-world references — and
   explicitly answer: why this direction, why for this audience, why better than the obvious
   alternative, what business problem it solves, what risk it introduces, and how it builds trust,
   reduces friction, guides attention, and supports conversion. A direction with no conversion
   rationale never receives the top recommendation, however visually strong.
3. **Gather evidence, fixed priority order, never reordered:**
   - **Real-world references (primary).** Use `WebSearch`/`WebFetch` directly — no subagent — to
     find real websites, sections, interactions, animations, typography, palettes, and component
     libraries that actually exist. For every reference state: what exactly is being referenced,
     why it works, what principle is being borrowed, and what should explicitly *not* be copied.
   - **Component ecosystem recommendations.** Tier every recommendation as **mandatory** (shadcn/ui —
     what Module 4 can build today), **preferred** (e.g. 21st.dev), or **optional** (e.g. Magic UI,
     Aceternity UI, Origin UI) — state why it fits, why an alternative is worse, expected
     UX/conversion impact, and implementation complexity, for every recommendation regardless of
     tier.
   - **AI-generated moodboards (optional).** Atmosphere/color/lighting/composition only — never a
     substitute for the two evidence layers above.
   Cite every reference as `(verified: <source>)` when it came from an actual search/fetch this
   turn, or `(internal knowledge, unverified)` when it did not — never claim verification that
   didn't happen. If a search tool is unavailable in this session, continue on internal knowledge
   and say so plainly.
4. **Generate proactive interaction ideas even when not asked** — this is one of this stage's
   highest-value capabilities. For every idea (e.g. a before/after scroll transformation, a
   product-reveal interaction, a storytelling section, premium hover interactions), state: why it
   improves UX, why it fits this business, expected conversion impact, implementation complexity,
   maintenance complexity, performance impact, accessibility considerations, and a recommendation
   level (Recommended / Optional / Experimental).
5. **Synthesize, don't imitate** — real-world references inspire the solution; they never define
   it. The goal is something recognizably original while remaining grounded in proven,
   evidence-backed patterns.
6. Present all directions to the user and explicitly ask them to select exactly one. This is a hard
   architectural boundary (design spec §8) — no implementation-specification work, not even
   preliminary, begins before this selection.
   - **If the user selects one:** the selection is now frozen — continue to Implementation
     Specification Generation (`references/spec-generation.md`) with that direction's full detail.
   - **If the user finds none acceptable:** this is not a failure — regenerate the direction set
     once, incorporating the user's explicit feedback about what was wrong with the prior set
     (bounded to one regeneration round). If the user still selects nothing after that, stop and
     wait for explicit guidance — do not force a choice or loop further.

## Output

A decision plus content, not a file write (design spec §5 — only Implementation Specification
Generation and Handoff write to disk): the frozen selected direction, in full, passed forward in
context.

## Consumes

- The blueprint loaded by Setup (`## Artistic Direction`, `## UX Structure`, `## Visual System`,
  `## Production Brief`)

## Produces

- The user-selected direction (name + full per-direction detail from Step 2), consumed by
  Implementation Specification Generation (`references/spec-generation.md`).
