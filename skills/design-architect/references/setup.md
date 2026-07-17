# Setup / Preconditions

## Purpose

First stage of `design-architect` (design spec §6) — combines a mechanical check (do Module 3's
four sections exist) with a judgment call (is there *enough* information across them to produce a
high-quality set of creative directions). Unlike Module 4's purely mechanical Setup, this stage
cannot fail silently: every rejection is a structured, actionable report (design spec §5's stated
departure from Module 4's shape).

## When This Runs

First, immediately when `studio-orchestrator`'s Sequencing invokes this skill after Production
Planner completes (design spec §2).

## Process

1. Resolve `client-slug` from the ongoing conversation — this stage runs in the same session
   Production Planner just finished in, so it should already be known; ask only if genuinely
   ambiguous.
2. Check `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/concept.md` contains all four of:
   `## Artistic Direction`, `## UX Structure`, `## Visual System`, `## Production Brief`.
   - **Any missing:** this alone is enough to reject — proceed to Step 4 with a gap entry per
     missing section (`Depends on: Direction Generation`, `How to resolve: complete Module 3's
     remaining thinking modes`).
   - **All present:** continue to Step 3.
3. Read all four sections in full, plus `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/brief.md`,
   into context. Reason about whether each section carries enough **specific, concrete** content —
   not just presence — for Direction Generation to produce strategically distinct, defensible
   directions (design spec §7). This is a judgment call, not a mechanical check — the same
   discipline Module 4's Blueprint Gate applies to implementation-readiness, applied here one stage
   earlier, to creative-direction-readiness. Examples of a real gap: `## Artistic Direction` names a
   mood in one vague adjective with no rhythm, hierarchy, or metaphor context; `## Visual System`
   names a color without any strategy for how it's used; `## Production Brief`'s component
   inventory is present but has no stated business goal for what any of it should accomplish.
   Examples that are **not** gaps: a section that is concrete and specific but simply spare (a small
   business with a genuinely small site) — thinness caused by an honestly small scope is not the
   same defect as thinness caused by missing reasoning.
4. If any gap is found (structural or judgment-based): stop here. Do not invoke Direction
   Generation. Hand Handoff a structured gap list — for each gap: what is missing, why this
   module's work specifically requires it, which downstream stage depends on it (always "Direction
   Generation" for a content gap, since that is the first stage that needs the material), and how
   the user can resolve it (usually: return to the relevant Module 3 mode and add the missing
   specificity).
5. If no gap is found: continue directly to Direction Generation (`references/direction-generation.md`)
   in the same turn.

## Output

A decision, not a file write — matching Handoff's exclusive write ownership (design spec §5, §15):
either **pass** (continue to Direction Generation) or **reject**, handing Handoff a structured gap
list that becomes `## Missing Information` with `Status: Insufficient input — returned to Module 3`.

## Consumes

- `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/brief.md` (full)
- `${CLAUDE_PLUGIN_ROOT}/project-workspace/<client-slug>/concept.md`'s `## Artistic Direction`, `##
  UX Structure`, `## Visual System`, `## Production Brief`

## Produces

- Nothing on disk. Passes the loaded blueprint forward to Direction Generation
  (`references/direction-generation.md`) in the same conversation, or a gap list forward to Handoff
  (`references/handoff.md`) on rejection.
