# Studio Orchestrator MVP (Module 1) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a Claude Code plugin skill (`studio-orchestrator`) that sequences a client engagement through Business Consultant → Discovery → Strategy → Creative Director thinking modes, backed by a Quality Layer (Critical Reviewer L1+L2, including the Anti-Template check), the Decision Framework, the Idea Generation Engine, and read-only access to a seeded Studio Brain — ending with a justified, scored concept selection.

**Architecture:** One Orchestrator skill (`skills/studio-orchestrator/SKILL.md`) sequences four thinking-mode reference files in the main conversation thread, each reading/writing plain-markdown project-workspace files and consulting a curated `studio-brain/` knowledge base. No subagents, no code generation, no MCP — Module 1 is pure prompt/knowledge content plus a small structural validator script. Source of truth: [architecture v3](../specs/2026-07-09-ai-design-studio-architecture-design.md) and [Studio Brain spec v2](../specs/2026-07-09-studio-brain-specification.md), both frozen and user-approved.

**Tech Stack:** Claude Code plugin (`.claude-plugin/plugin.json`, `skills/`, `studio-brain/`, `project-workspace/`), Python 3 stdlib only (one validator script, no external dependencies), plain markdown + YAML frontmatter throughout.

## Global Constraints

- **Not code — prompt/knowledge content.** Every deliverable in this plan is a markdown file (skill instructions or Studio Brain notes) read by an LLM, not executable application code. "Tests" in this plan are therefore: (a) a small structural validator script (`scripts/validate_brain_note.py`) that checks frontmatter and required sections are present, run via `pytest`-equivalent pass/fail, and (b) a final end-to-end dry run (Task 16) that actually invokes the skill against a fixed sample client brief and checks the resulting files against the Module 1 success criterion in architecture §13.
- **Plugin name:** `ai-design-studio` (kebab-case, per Claude Code's plugin naming convention — verified requirement, only `name` is mandatory in `plugin.json`).
- **Component discovery is automatic.** Skills are discovered from `skills/*/SKILL.md`, agents from `agents/*.md` — no need to list them explicitly in `plugin.json` (verified against Claude Code's plugin manifest schema; only `name` is required in the manifest itself).
- **Sequential modes only.** Business Consultant → Discovery → Strategy → Creative Director run strictly in order — no parallelism (architecture §14, Open Questions).
- **Module 1 is read-only against Studio Brain.** Nothing in this plan writes to `studio-brain/`. All writes go to `project-workspace/<client-slug>/`. Brain write/promotion is Module 5 (architecture §11, §13).
- **Seed Brain notes are `status: approved`, not `experimental`.** They are deliberate scaffolding required for Module 1 to function at all (Principles Engine and Decision Framework are mandatory-consult per architecture §4, §7), authored via Brain spec §6's "Manual" creation channel with the user's approval of this plan standing in for direct authorship — not exploratory candidates from a knowledge-extraction process. `_templates/` files use `status: experimental` as their placeholder default, since that's what a real new note starts as.
- **Content language: English**, matching both approved spec documents (architecture v3, Brain spec v2) verbatim. This plan's own prose is Russian per the session's working language, but all file content it produces is English.
- **Out of scope for this plan (explicitly deferred):** Art Director, UX Architect, Visual Director, Production Planner (Module 3); any subagent (Module 2/4/5); Website Audit (Module 2); Design DNA seed content (explicitly deferred to "between Module 1 and Module 3" per architecture §14 Open Questions — `studio-brain/design-dna/` stays empty and the Idea Generation Engine must handle that gracefully); `studio-brain/experimental/` staging folders (no writer exists until Module 5).
- **Every task ends with a git commit** of exactly the files that task created/modified, following the existing repo's commit style (see `git log` for the three prior commits).

## Project Workspace Contract

Defined once here; every task below references these exact section headers rather than re-deriving them.

`project-workspace/<client-slug>/brief.md` — cumulative, sections appended in this order as modes complete:
- `## Business Context` (Business Consultant)
- `## Target Users` (Business Consultant)
- `## Constraints` (Business Consultant)
- `## Discovery Findings` (Discovery)
- `## Strategic Positioning` (Strategy)
- `## Project Type Classification` (Strategy)

`project-workspace/<client-slug>/concept.md` — created by Creative Director's turn:
- `## Concept Seeds` (Idea Generation Engine)
- `## Concept Candidates` (Creative Director, evaluative phase)
- `## Critical Review Notes` (Critical Reviewer Level 2)
- `## Decision Framework Scoring` (Decision Framework)
- `## Selected Concept` (Creative Director, final)

Critical Reviewer **Level 1** runs after every mode but is silent/internal by design — it does not write to either file unless it surfaces something needing the user's input, in which case that happens as a normal conversational turn, not a file write.

## File Structure

```
studio/
├── scripts/
│   └── validate_brain_note.py       (Task 1 — structural validator, stdlib-only)
├── .claude-plugin/
│   └── plugin.json                  (Task 1)
├── skills/
│   └── studio-orchestrator/
│       ├── SKILL.md                 (Task 15)
│       └── references/
│           ├── business-consultant.md      (Task 8)
│           ├── discovery.md                (Task 9)
│           ├── strategy.md                 (Task 10)
│           ├── decision-framework.md       (Task 11)
│           ├── idea-generation-engine.md   (Task 12)
│           ├── critical-reviewer.md        (Task 13)
│           └── creative-director.md        (Task 14)
└── studio-brain/
    ├── manifesto.md                        (Task 2)
    ├── principles/                         (Task 5 — 8 seed notes)
    ├── decision-framework/
    │   ├── criteria/                       (Task 3 — 7 seed notes)
    │   └── project-types/                  (Task 4 — 3 seed notes)
    ├── inspiration/                        (Task 6 — 2 seed notes)
    └── _templates/                         (Task 7 — 8 template skeletons)
```

`project-workspace/acme-plumbing/` is created and populated by Task 16 (the dry run), not by any earlier task — it's output, not scaffolding.

---

### Task 1: Plugin scaffold + structural validator script

**Files:**
- Create: `scripts/validate_brain_note.py`
- Create: `.claude-plugin/plugin.json`
- Test: none (this task produces the test tool itself; self-verified by running it against a throwaway fixture)

**Interfaces:**
- Produces: `scripts/validate_brain_note.py`, invoked as `python3 scripts/validate_brain_note.py <file> [--type TYPE] [--keys k1,k2,...] [--sections "## A|## B"]`. Exit code 0 + `PASS: <file>` on success; exit code 1 + `FAIL: <file>` plus one `  - <reason>` line per problem on failure. When `--type` is given, checks frontmatter (`type: <TYPE>` plus each `--keys` entry present as `<key>:`) and checks `--sections` against the body only. When `--type` is omitted, checks `--sections` against the whole file (for plain reference files with no frontmatter contract).

- [ ] **Step 1: Write the validator script**

```python
#!/usr/bin/env python3
"""Validate a Studio Brain note or skill reference file's structure."""
import sys
import argparse


def split_frontmatter(text):
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].strip() != "---":
        return None, text
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return "".join(lines[1:i]), "".join(lines[i + 1:])
    return None, text


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("file")
    parser.add_argument("--type", default=None, help="expected frontmatter 'type:' value")
    parser.add_argument("--keys", default="", help="comma-separated required frontmatter keys")
    parser.add_argument("--sections", default="", help="pipe-separated required '## Heading' strings")
    args = parser.parse_args()

    try:
        with open(args.file, "r", encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        print(f"FAIL: {args.file}")
        print("  - file does not exist")
        sys.exit(1)

    errors = []
    frontmatter, body = split_frontmatter(text)

    if args.type is not None:
        if frontmatter is None:
            errors.append("Expected a '---' frontmatter block, found none")
            frontmatter = ""
        if f"type: {args.type}" not in frontmatter:
            errors.append(f"Frontmatter missing 'type: {args.type}'")
        for key in [k for k in args.keys.split(",") if k]:
            if f"{key}:" not in frontmatter:
                errors.append(f"Frontmatter missing required key '{key}'")
        search_text = body
    else:
        search_text = text

    for section in [s for s in args.sections.split("|") if s]:
        if section not in search_text:
            errors.append(f"Missing required section '{section}'")

    if errors:
        print(f"FAIL: {args.file}")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print(f"PASS: {args.file}")
    sys.exit(0)


if __name__ == "__main__":
    main()
```

- [ ] **Step 2: Verify it fails correctly on a missing file**

Run: `python3 scripts/validate_brain_note.py studio-brain/principles/does-not-exist.md --type principle`
Expected: `FAIL: studio-brain/principles/does-not-exist.md` / `  - file does not exist`, exit code 1.

- [ ] **Step 3: Verify it passes on a correct fixture**

Run:
```bash
mkdir -p /tmp/validator-fixture
cat > /tmp/validator-fixture/ok.md << 'EOF'
---
type: principle
id: P-999
---
## Statement
test
EOF
python3 scripts/validate_brain_note.py /tmp/validator-fixture/ok.md --type principle --keys id --sections "## Statement"
rm -rf /tmp/validator-fixture
```
Expected: `PASS: /tmp/validator-fixture/ok.md`, exit code 0.

- [ ] **Step 4: Write the plugin manifest**

```json
{
  "name": "ai-design-studio",
  "displayName": "AI Design Studio",
  "version": "0.1.0",
  "description": "A methodology-driven AI design studio: strategy before visuals, every decision justified, never template-looking."
}
```

- [ ] **Step 5: Commit**

```bash
git add scripts/validate_brain_note.py .claude-plugin/plugin.json
git commit -m "Add plugin manifest and Brain note structural validator"
```

---

### Task 2: Studio Brain — manifesto.md

**Files:**
- Create: `studio-brain/manifesto.md`
- Test: `scripts/validate_brain_note.py` (from Task 1)

**Interfaces:**
- Consumes: architecture §1 (Vision) and §2 (Core Philosophy) — content below is a direct restatement into the manifesto's fixed sections, not new invented philosophy.
- Produces: `studio-brain/manifesto.md`, read by the Orchestrator (`SKILL.md`, Task 15) at the start of every session.

- [ ] **Step 1: Verify the validator fails before the file exists**

Run: `python3 scripts/validate_brain_note.py studio-brain/manifesto.md --type manifesto --keys status,updated --sections "## What We Build|## What We Refuse To Build|## How We Think|## How We Talk To Clients|## Definition Of Done"`
Expected: FAIL, file does not exist.

- [ ] **Step 2: Write the manifesto**

```markdown
---
type: manifesto
status: approved
updated: 2026-07-09
---

## What We Build

- Commercial web design work where every visual decision traces back to a business or user reason — never aesthetics for their own sake.
- Work that teaches while it's produced: the client understands why a decision was made, not just what was decided.
- Projects that move through business understanding, discovery, strategy, and ideation before any UI exists.

## What We Refuse To Build

- Template-looking output that could belong to any competitor in the category. If a concept could be relabeled with someone else's logo and still fit, it isn't finished.
- Visual decisions justified only by "it looks good" — every recommendation must survive "why this, what else did we consider, why is this stronger."
- Work that skips straight to UI generation because a client is impatient. The sequence exists because skipping it produces unjustified, forgettable design.

## How We Think

- Strategy before visuals, always.
- Generate before judging — original ideas don't survive an evaluative mindset applied too early.
- Every important decision is challenged before the studio commits to it, including its own.
- A studio's taste (Design DNA) and a studio's evidence-based rules (Principles) are different things and must not be confused with each other.

## How We Talk To Clients

- Plainly, and with reasoning shown, not asserted. "We chose X over Y because Z" rather than "we recommend X."
- Push back on vague answers instead of filling gaps with invented confidence — an unflagged assumption is a risk, not a convenience.
- Name what the project will deliberately not be, not just what it will be — positioning sharpens through exclusion.

## Definition Of Done

For Module 1's scope: a complete, justified concept — grounded in real business and user understanding, survived a multi-angle critical review, and scored transparently against what actually matters for this kind of project. Not a finished website; a defensible direction worth building.
```

- [ ] **Step 3: Verify it passes**

Run: `python3 scripts/validate_brain_note.py studio-brain/manifesto.md --type manifesto --keys status,updated --sections "## What We Build|## What We Refuse To Build|## How We Think|## How We Talk To Clients|## Definition Of Done"`
Expected: PASS.

- [ ] **Step 4: Commit**

```bash
git add studio-brain/manifesto.md
git commit -m "Seed Studio Brain manifesto from approved architecture philosophy"
```

---

### Task 3: Studio Brain — Criterion Definitions (7 seed notes)

**Files:**
- Create: `studio-brain/decision-framework/criteria/C-conversion.md`
- Create: `studio-brain/decision-framework/criteria/C-trust.md`
- Create: `studio-brain/decision-framework/criteria/C-usability.md`
- Create: `studio-brain/decision-framework/criteria/C-branding.md`
- Create: `studio-brain/decision-framework/criteria/C-memorability.md`
- Create: `studio-brain/decision-framework/criteria/C-originality.md`
- Create: `studio-brain/decision-framework/criteria/C-information-architecture.md`
- Test: `scripts/validate_brain_note.py` (from Task 1)

**Interfaces:**
- Consumes: the exact criterion names used in architecture §7's worked example table.
- Produces: 7 Criterion Definition notes, consumed by Task 4 (Project Type Profiles reference these IDs in their `weights`) and Task 11 (`decision-framework.md` reference file's Step 3).

- [ ] **Step 1: Write all 7 files**

`studio-brain/decision-framework/criteria/C-conversion.md`:
```markdown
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

`studio-brain/decision-framework/criteria/C-trust.md`:
```markdown
---
id: C-trust
type: criterion-definition
title: Trust
status: approved
scale: "1-5 (1 = Very Weak, 5 = Excellent)"
description: How strongly this option builds credibility and reduces perceived risk for a skeptical first-time visitor.
tags: [#status/approved]
---
```

`studio-brain/decision-framework/criteria/C-usability.md`:
```markdown
---
id: C-usability
type: criterion-definition
title: Usability
status: approved
scale: "1-5 (1 = Very Weak, 5 = Excellent)"
description: How easily and efficiently a user can accomplish their goal without confusion or friction.
tags: [#status/approved]
---
```

`studio-brain/decision-framework/criteria/C-branding.md`:
```markdown
---
id: C-branding
type: criterion-definition
title: Branding
status: approved
scale: "1-5 (1 = Very Weak, 5 = Excellent)"
description: How strongly this option reinforces a distinct, memorable identity rather than generic category convention.
tags: [#status/approved]
---
```

`studio-brain/decision-framework/criteria/C-memorability.md`:
```markdown
---
id: C-memorability
type: criterion-definition
title: Memorability
status: approved
scale: "1-5 (1 = Very Weak, 5 = Excellent)"
description: How likely a visitor is to specifically recall this experience after leaving it.
tags: [#status/approved]
---
```

`studio-brain/decision-framework/criteria/C-originality.md`:
```markdown
---
id: C-originality
type: criterion-definition
title: Originality
status: approved
scale: "1-5 (1 = Very Weak, 5 = Excellent)"
description: How distinct this option is from what competitors in the client's actual category are already doing (per P-007 — measured against the real competitive set, not design in general).
tags: [#status/approved]
---
```

`studio-brain/decision-framework/criteria/C-information-architecture.md`:
```markdown
---
id: C-information-architecture
type: criterion-definition
title: Information Architecture
status: approved
scale: "1-5 (1 = Very Weak, 5 = Excellent)"
description: How clearly this option organizes content so users can find and understand what matters to them.
tags: [#status/approved]
---
```

- [ ] **Step 2: Verify all 7 pass**

Run for each file (no `--sections`, this note type has none per Brain spec §4.5):
```bash
for f in studio-brain/decision-framework/criteria/*.md; do
  python3 scripts/validate_brain_note.py "$f" --type criterion-definition --keys id,title,status,scale,description
done
```
Expected: 7 `PASS:` lines, no `FAIL:`.

- [ ] **Step 3: Commit**

```bash
git add studio-brain/decision-framework/criteria/
git commit -m "Seed Decision Framework criterion library (7 criteria)"
```

---

### Task 4: Studio Brain — Project Type Profiles (3 seed notes)

**Files:**
- Create: `studio-brain/decision-framework/project-types/PT-local-service.md`
- Create: `studio-brain/decision-framework/project-types/PT-creative-agency.md`
- Create: `studio-brain/decision-framework/project-types/PT-saas.md`
- Test: `scripts/validate_brain_note.py` (from Task 1)

**Interfaces:**
- Consumes: `C-conversion`, `C-trust`, `C-usability`, `C-branding`, `C-memorability`, `C-originality`, `C-information-architecture` (Task 3 IDs, referenced by key name in `weights`), and the exact weight table from architecture §7.
- Produces: 3 Project Type Profile notes, consumed by Task 10 (`strategy.md`'s classification step) and Task 11 (`decision-framework.md`'s Step 2).

- [ ] **Step 1: Write all 3 files**

`studio-brain/decision-framework/project-types/PT-local-service.md`:
```markdown
---
id: PT-local-service
type: project-type-profile
title: Local Service
status: approved
weights:
  conversion: 35
  trust: 25
  usability: 20
  branding: 10
  memorability: 5
  originality: 5
related_principles: ["[[P-001-specificity-builds-trust]]", "[[P-006-high-contrast-ctas-trust-sensitive-contexts]]"]
tags: [#project-type/local-service, #status/approved]
---
```

`studio-brain/decision-framework/project-types/PT-creative-agency.md`:
```markdown
---
id: PT-creative-agency
type: project-type-profile
title: Creative Agency
status: approved
weights:
  originality: 30
  branding: 25
  memorability: 20
  usability: 15
  conversion: 10
related_principles: ["[[P-007-originality-measured-against-actual-competitors]]"]
tags: [#project-type/creative-agency, #status/approved]
---
```

`studio-brain/decision-framework/project-types/PT-saas.md`:
```markdown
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
related_principles: []
tags: [#project-type/saas, #status/approved]
---
```

- [ ] **Step 2: Verify each profile's weights sum to 100**

Run:
```bash
python3 -c "
import re
for f in ['studio-brain/decision-framework/project-types/PT-local-service.md',
          'studio-brain/decision-framework/project-types/PT-creative-agency.md',
          'studio-brain/decision-framework/project-types/PT-saas.md']:
    text = open(f).read()
    weights_block = text.split('weights:')[1].split('related_principles:')[0]
    nums = [int(n) for n in re.findall(r':\s*(\d+)', weights_block)]
    total = sum(nums)
    print(f, total, 'OK' if total == 100 else 'MISMATCH')
"
```
Expected: `... 100 OK` for all three lines.

- [ ] **Step 3: Verify structural validity**

```bash
for f in studio-brain/decision-framework/project-types/*.md; do
  python3 scripts/validate_brain_note.py "$f" --type project-type-profile --keys id,title,status,weights
done
```
Expected: 3 `PASS:` lines.

- [ ] **Step 4: Commit**

```bash
git add studio-brain/decision-framework/project-types/
git commit -m "Seed Decision Framework project type profiles (local-service, creative-agency, saas)"
```

---

### Task 5: Studio Brain — Principles seed set (8 notes)

**Files:**
- Create: `studio-brain/principles/P-001-specificity-builds-trust.md`
- Create: `studio-brain/principles/P-002-vague-value-proposition-is-a-business-risk.md`
- Create: `studio-brain/principles/P-003-ask-about-failure-modes-before-happy-path.md`
- Create: `studio-brain/principles/P-004-competitors-are-data-not-templates.md`
- Create: `studio-brain/principles/P-005-name-what-you-will-not-do.md`
- Create: `studio-brain/principles/P-006-high-contrast-ctas-trust-sensitive-contexts.md`
- Create: `studio-brain/principles/P-007-originality-measured-against-actual-competitors.md`
- Create: `studio-brain/principles/P-008-concept-must-compress-to-one-sentence.md`
- Test: `scripts/validate_brain_note.py` (from Task 1)

**Interfaces:**
- Produces: 8 Principle notes covering `#stage/business` (P-001, P-002), `#stage/discovery` (P-002, P-003, P-004), `#stage/strategy` (P-001, P-004, P-005), `#stage/creative-director` (P-006, P-007, P-008) — every Module 1 thinking mode has at least 2 principles to consult. Consumed by Tasks 8–10, 14 ("Consult Studio Brain" steps) and by Task 4's `related_principles`.

This task is split into 4 sub-steps of 2 principles each to keep individual steps reviewable.

- [ ] **Step 1: Write P-001 and P-002 (business/discovery/strategy)**

`studio-brain/principles/P-001-specificity-builds-trust.md`:
```markdown
---
id: P-001
type: principle
title: Specificity builds trust faster than superlatives, especially for local service businesses
status: approved
domain: [branding, conversion]
stage: [business, strategy]
project_types: [local-service]
confidence: high
source_projects: []
related: []
created: 2026-07-09
tags: [#domain/branding, #domain/conversion, #stage/business, #stage/strategy, #project-type/local-service, #status/approved]
---

## Statement
A specific, checkable claim ("licensed, 12 years in this county, same-day response") builds more trust in a single sentence than a superlative claim ("the best plumbers in town") ever does.

## Reasoning
Superlatives are unfalsifiable and every competitor uses the same ones, so they carry no information a skeptical visitor can act on. Specific, checkable claims give the visitor something concrete to evaluate, which is what trust-building actually requires in a category where the buyer can't assess quality before purchase.

## Evidence
Consistent with how local-service buyers describe their decision process during discovery interviews: they look for a specific reason to believe, not a confidence claim.

## Exceptions
Doesn't apply where the brand itself is the proof (a well-known national brand can lean on reputation alone) — mainly relevant for lesser-known local and regional businesses.
```

`studio-brain/principles/P-002-vague-value-proposition-is-a-business-risk.md`:
```markdown
---
id: P-002
type: principle
title: A vague value proposition is a business risk, not a copywriting detail
status: approved
domain: [conversion]
stage: [business, discovery]
project_types: []
confidence: high
source_projects: []
related: ["[[P-001-specificity-builds-trust]]"]
created: 2026-07-09
tags: [#domain/conversion, #stage/business, #stage/discovery, #status/approved]
---

## Statement
If the business itself can't state its value proposition in one specific sentence, that ambiguity will surface in the design as unclear hierarchy, competing messages, or a homepage that tries to say everything — treat it as a business problem to resolve during Business Consultant and Discovery, not something a later mode can design around.

## Reasoning
Design can clarify a value proposition, but it can't invent one. A studio that proceeds with a vague value proposition is choosing to inherit its ambiguity into every later decision.

## Evidence
Recurring pattern across engagements where the client's answer to "what's the one outcome this must move" required multiple follow-up questions before it became specific.

## Exceptions
None known — if a client genuinely cannot narrow it, that itself is the finding to report back, not a reason to invent one on their behalf.
```

- [ ] **Step 2: Verify P-001 and P-002 pass**

```bash
python3 scripts/validate_brain_note.py studio-brain/principles/P-001-specificity-builds-trust.md --type principle --keys id,status,domain,stage,confidence --sections "## Statement|## Reasoning|## Evidence|## Exceptions"
python3 scripts/validate_brain_note.py studio-brain/principles/P-002-vague-value-proposition-is-a-business-risk.md --type principle --keys id,status,domain,stage,confidence --sections "## Statement|## Reasoning|## Evidence|## Exceptions"
```
Expected: 2 `PASS:` lines.

- [ ] **Step 3: Commit P-001, P-002**

```bash
git add studio-brain/principles/P-001-specificity-builds-trust.md studio-brain/principles/P-002-vague-value-proposition-is-a-business-risk.md
git commit -m "Seed principles P-001, P-002 (business/discovery/strategy stage)"
```

- [ ] **Step 4: Write P-003 and P-004 (discovery/strategy)**

`studio-brain/principles/P-003-ask-about-failure-modes-before-happy-path.md`:
```markdown
---
id: P-003
type: principle
title: Ask about what has already failed before designing the happy path
status: approved
domain: [ux]
stage: [discovery]
project_types: []
confidence: medium
source_projects: []
related: []
created: 2026-07-09
tags: [#domain/ux, #stage/discovery, #status/approved]
---

## Statement
Understanding a previous website's or agency's specific failure prevents quietly repeating it under a new visual skin.

## Reasoning
A client rarely volunteers what went wrong with a previous attempt unless asked directly — and a redesign that doesn't address the actual prior failure often just repeats it with different colors.

## Evidence
Directly stated in the Discovery process (`references/discovery.md`) as a required question.

## Exceptions
Doesn't apply to a client's first website — there, ask about failed alternatives or workarounds instead (e.g. relying on a Facebook page, referrals only).
```

`studio-brain/principles/P-004-competitors-are-data-not-templates.md`:
```markdown
---
id: P-004
type: principle
title: Competitors are a data source, not a design template
status: approved
domain: [branding]
stage: [discovery, strategy]
project_types: []
confidence: high
source_projects: []
related: ["[[P-007-originality-measured-against-actual-competitors]]"]
created: 2026-07-09
tags: [#domain/branding, #stage/discovery, #stage/strategy, #status/approved]
---

## Statement
Looking at what competitors do is for understanding the category's baseline expectations and gaps — not for deciding what this project should look like.

## Reasoning
A studio that treats competitor sites as a template for its own work produces work that's interchangeable with the category by construction. The point of knowing the competitive set is to find what none of them are doing well, not to converge toward them.

## Evidence
Directly informs the Anti-Template check in Critical Reviewer (`references/critical-reviewer.md`).

## Exceptions
Category conventions that exist for genuine usability reasons (e.g. cart icon placement in e-commerce) are worth keeping — the principle is about differentiation of substance and voice, not novelty for its own sake.
```

- [ ] **Step 5: Verify P-003 and P-004 pass**

```bash
python3 scripts/validate_brain_note.py studio-brain/principles/P-003-ask-about-failure-modes-before-happy-path.md --type principle --keys id,status,domain,stage,confidence --sections "## Statement|## Reasoning|## Evidence|## Exceptions"
python3 scripts/validate_brain_note.py studio-brain/principles/P-004-competitors-are-data-not-templates.md --type principle --keys id,status,domain,stage,confidence --sections "## Statement|## Reasoning|## Evidence|## Exceptions"
```
Expected: 2 `PASS:` lines.

- [ ] **Step 6: Commit P-003, P-004**

```bash
git add studio-brain/principles/P-003-ask-about-failure-modes-before-happy-path.md studio-brain/principles/P-004-competitors-are-data-not-templates.md
git commit -m "Seed principles P-003, P-004 (discovery/strategy stage)"
```

- [ ] **Step 7: Write P-005 and P-006 (strategy/creative-director)**

`studio-brain/principles/P-005-name-what-you-will-not-do.md`:
```markdown
---
id: P-005
type: principle
title: A strategy that names what it will not do is sharper than one that only lists what it will do
status: approved
domain: [branding]
stage: [strategy]
project_types: []
confidence: medium
source_projects: []
related: ["[[P-004-competitors-are-data-not-templates]]"]
created: 2026-07-09
tags: [#domain/branding, #stage/strategy, #status/approved]
---

## Statement
Positioning sharpens through explicit exclusion — stating what a project will deliberately not be or do, alongside what it will.

## Reasoning
A positioning statement that only accumulates inclusions ("we're friendly, and professional, and modern, and affordable...") tends toward describing everyone in the category. Naming a genuine exclusion forces a real choice.

## Evidence
Directly implemented as a required step in Strategy (`references/strategy.md`).

## Exceptions
Early-stage clients with genuinely undifferentiated offerings may not have a real exclusion yet — flag this as a finding rather than inventing one.
```

`studio-brain/principles/P-006-high-contrast-ctas-trust-sensitive-contexts.md`:
```markdown
---
id: P-006
type: principle
title: High-contrast CTAs increase conversion in trust-sensitive contexts
status: approved
domain: [conversion, ui]
stage: [creative-director]
project_types: [local-service, saas]
confidence: high
source_projects: []
related: []
created: 2026-07-09
tags: [#domain/conversion, #domain/ui, #stage/creative-director, #status/approved]
---

## Statement
A high-contrast, unambiguous call to action increases conversion specifically in contexts where the visitor needs to be convinced to trust the business before acting.

## Reasoning
Trust-building requires an unambiguous next step — a low-contrast or hard-to-find CTA adds friction exactly where the visitor is least willing to tolerate it.

## Evidence
Cited as the worked example in Studio Brain specification §4.2.

## Exceptions
Doesn't apply to contexts where a soft, low-pressure CTA is itself the right trust signal (e.g. "just browsing" experiences, high-end brand sites where urgency reads as desperate).
```

- [ ] **Step 8: Verify P-005 and P-006 pass**

```bash
python3 scripts/validate_brain_note.py studio-brain/principles/P-005-name-what-you-will-not-do.md --type principle --keys id,status,domain,stage,confidence --sections "## Statement|## Reasoning|## Evidence|## Exceptions"
python3 scripts/validate_brain_note.py studio-brain/principles/P-006-high-contrast-ctas-trust-sensitive-contexts.md --type principle --keys id,status,domain,stage,confidence --sections "## Statement|## Reasoning|## Evidence|## Exceptions"
```
Expected: 2 `PASS:` lines.

- [ ] **Step 9: Commit P-005, P-006**

```bash
git add studio-brain/principles/P-005-name-what-you-will-not-do.md studio-brain/principles/P-006-high-contrast-ctas-trust-sensitive-contexts.md
git commit -m "Seed principles P-005, P-006 (strategy/creative-director stage)"
```

- [ ] **Step 10: Write P-007 and P-008 (creative-director)**

`studio-brain/principles/P-007-originality-measured-against-actual-competitors.md`:
```markdown
---
id: P-007
type: principle
title: Originality is measured against the client's actual competitive set, not the internet at large
status: approved
domain: [branding, conversion]
stage: [creative-director]
project_types: []
confidence: high
source_projects: []
related: ["[[P-004-competitors-are-data-not-templates]]"]
created: 2026-07-09
tags: [#domain/branding, #domain/conversion, #stage/creative-director, #status/approved]
---

## Statement
A concept only needs to feel distinct within the category the client is actually competing in — not unprecedented across all of design.

## Reasoning
Judging originality against "anything ever made" makes every reasonable concept look derivative and stalls decisions. Judging it against the client's real competitive set is the comparison that actually matters to the business outcome.

## Evidence
Directly informs the Anti-Template check's framing in Critical Reviewer Level 2 (`references/critical-reviewer.md`).

## Exceptions
None — this is the studio's working definition of originality for Decision Framework's Originality criterion.
```

`studio-brain/principles/P-008-concept-must-compress-to-one-sentence.md`:
```markdown
---
id: P-008
type: principle
title: A concept that can't compress to one sentence isn't ready for evaluation
status: approved
domain: [ux, branding]
stage: [creative-director]
project_types: []
confidence: medium
source_projects: []
related: []
created: 2026-07-09
tags: [#domain/ux, #domain/branding, #stage/creative-director, #status/approved]
---

## Statement
If a concept candidate can't be stated in one sentence, it's still multiple ideas fused together, and should be split or clarified before it's scored.

## Reasoning
Evaluating a muddled multi-idea candidate against a clean single-idea candidate isn't a fair comparison, and usually means the muddled one wins on breadth rather than strength.

## Evidence
Directly implemented as a check in Creative Director's evaluative phase (`references/creative-director.md`, Step 3).

## Exceptions
None known within Module 1's scope.
```

- [ ] **Step 11: Verify P-007 and P-008 pass**

```bash
python3 scripts/validate_brain_note.py studio-brain/principles/P-007-originality-measured-against-actual-competitors.md --type principle --keys id,status,domain,stage,confidence --sections "## Statement|## Reasoning|## Evidence|## Exceptions"
python3 scripts/validate_brain_note.py studio-brain/principles/P-008-concept-must-compress-to-one-sentence.md --type principle --keys id,status,domain,stage,confidence --sections "## Statement|## Reasoning|## Evidence|## Exceptions"
```
Expected: 2 `PASS:` lines.

- [ ] **Step 12: Commit P-007, P-008**

```bash
git add studio-brain/principles/P-007-originality-measured-against-actual-competitors.md studio-brain/principles/P-008-concept-must-compress-to-one-sentence.md
git commit -m "Seed principles P-007, P-008 (creative-director stage)"
```

---

### Task 6: Studio Brain — Inspiration Reference seed set (2 notes)

**Files:**
- Create: `studio-brain/inspiration/linear-app-onboarding.md`
- Create: `studio-brain/inspiration/pentagram-agency-homepage.md`
- Test: `scripts/validate_brain_note.py` (from Task 1)

**Interfaces:**
- Consumes: `P-006`, `P-007`, `P-004` wikilink targets (Task 5) via `## Extractable Principles`.
- Produces: 2 Inspiration Reference notes, consumed by Task 12 (`idea-generation-engine.md`'s light-touch read step).

Content note: these two entries are written at qualitative, well-documented-reputation confidence (e.g. "widely recognized for restrained motion"), not fabricated pixel-level specifics (exact spacing/type sizes) the studio hasn't actually measured — consistent with Brain content being genuine curated knowledge, not invented precision.

- [ ] **Step 1: Write both files**

`studio-brain/inspiration/linear-app-onboarding.md`:
```markdown
---
type: inspiration
title: Linear.app — onboarding flow
status: approved
domain: [ux, motion]
project_types: [saas, startup]
source_url: "https://linear.app"
emotional_tone: [calm, confident]
related_principles: []
related_dna: []
tags: [#domain/ux, #domain/motion, #project-type/saas]
---

## Business Context
Linear sells project-management software to software teams who already have strong opinions about tooling and are often actively frustrated with slower, heavier alternatives. The onboarding has to earn credibility with a technically sophisticated, skeptical audience fast.

## Emotional Read
Calm and confident rather than exciting or persuasive. The product behaves as though speed and precision are simply assumed, not sold — the emotional register is closer to "serious tool for serious work" than "delightful app."

## Layout & Composition
Minimal, content-forward screens with generous negative space and a restrained color palette (mostly monochrome with a single accent), so the few UI elements present carry proportionally more weight.

## Typography
A clean, functional sans-serif used consistently at a small number of sizes — variation in hierarchy comes from spacing and weight more than from a large type scale, reinforcing the "tool, not marketing site" feeling.

## Spacing & Rhythm
Tight, consistent spacing that reads as intentional rather than sparse — nothing filler, no decorative padding.

## Motion & Interaction
Restrained, fast, purposeful motion — transitions exist to communicate state changes, not to delight. Widely recognized in the product-design community as an example of keyboard-first, low-friction interaction design.

## Psychology At Play
Signals competence through restraint: an audience of practitioners tends to associate excess visual flourish with substituting for product quality, so minimalism itself functions as a credibility signal here.

## Conversion Mechanics
Onboarding gets a technical user to a working state with minimal setup friction — the "conversion" goal is time-to-first-value, not a persuasive sales narrative.

## Extractable Principles
Relevant to `[[P-006-high-contrast-ctas-trust-sensitive-contexts]]` as a counter-case worth noting: this audience responds to restraint, not high-pressure contrast — a reminder that Decision Framework weighting (SaaS profile leans on Usability and Information Architecture, not Conversion) should govern which principle applies.

## What NOT To Copy
This restraint works because Linear's audience already wants the product and needs frictionless credibility, not persuasion. A business whose visitor arrives skeptical or uninformed (most local-service and creative-agency work) needs more explicit trust-building and persuasion than this reference provides — copying the minimalism alone, without the audience context, would under-serve a colder, less bought-in visitor.
```

`studio-brain/inspiration/pentagram-agency-homepage.md`:
```markdown
---
type: inspiration
title: Pentagram — agency homepage
status: approved
domain: [branding, ui]
project_types: [creative-agency, portfolio]
source_url: "https://www.pentagram.com"
emotional_tone: [confident, bold]
related_principles: []
related_dna: []
tags: [#domain/branding, #domain/ui, #project-type/creative-agency]
---

## Business Context
Pentagram is a globally known, partner-led design agency; visitors are typically prospective clients or collaborators already aware of the agency's reputation, evaluating current work and fit rather than being introduced to the category.

## Emotional Read
Confident and unapologetically bold — the site reads as a portfolio-first statement of authority rather than a persuasive sales pitch, appropriate for an agency whose reputation precedes the visit.

## Layout & Composition
Large-format project imagery and strong grid structure carry most of the communicative weight; work is presented with minimal surrounding copy, letting the projects argue for the agency's capability directly.

## Typography
Bold, editorial typographic choices used as a visual identity element in their own right, not just for readability — type is treated as part of the brand expression.

## Spacing & Rhythm
Generous, gallery-like spacing around individual projects, reinforcing that each piece of work is being presented as a standalone statement rather than one item in a dense catalog.

## Motion & Interaction
Understated — interaction supports browsing large volumes of work efficiently rather than performing motion as a brand statement.

## Psychology At Play
Relies on reputation-transfer: showing strong work with minimal persuasive framing works because the agency's name itself is already doing credibility work most businesses don't have — the portfolio only needs to confirm quality, not establish it from zero.

## Conversion Mechanics
Very light — no aggressive CTA strategy; the implicit ask is "contact us," positioned as something a convinced visitor seeks out rather than something the page pushes.

## Extractable Principles
Directly supports `[[P-004-competitors-are-data-not-templates]]` and `[[P-007-originality-measured-against-actual-competitors]]` — this reference's confidence comes from what it deliberately omits (persuasive copy, prominent CTAs), which only works given Pentagram's specific reputation.

## What NOT To Copy
The near-total absence of persuasive framing and CTA emphasis only works for a business with pre-existing reputation transfer. A newer or lesser-known creative agency copying this restraint without the reputation behind it would likely under-convert — the Creative Agency Decision Framework profile still weights Conversion at 10%, not 0%, precisely because most creative-agency clients aren't Pentagram.
```

- [ ] **Step 2: Verify both pass**

```bash
SECTIONS="## Business Context|## Emotional Read|## Layout & Composition|## Typography|## Spacing & Rhythm|## Motion & Interaction|## Psychology At Play|## Conversion Mechanics|## Extractable Principles|## What NOT To Copy"
python3 scripts/validate_brain_note.py studio-brain/inspiration/linear-app-onboarding.md --type inspiration --keys title,status,domain,source_url --sections "$SECTIONS"
python3 scripts/validate_brain_note.py studio-brain/inspiration/pentagram-agency-homepage.md --type inspiration --keys title,status,domain,source_url --sections "$SECTIONS"
```
Expected: 2 `PASS:` lines.

- [ ] **Step 3: Commit**

```bash
git add studio-brain/inspiration/
git commit -m "Seed Inspiration Reference research library (Linear, Pentagram)"
```

---

### Task 7: Studio Brain — note-type templates (8 files)

**Files:**
- Create: `studio-brain/_templates/principle.md`
- Create: `studio-brain/_templates/design-dna.md`
- Create: `studio-brain/_templates/pattern.md`
- Create: `studio-brain/_templates/criterion-definition.md`
- Create: `studio-brain/_templates/project-type-profile.md`
- Create: `studio-brain/_templates/inspiration.md`
- Create: `studio-brain/_templates/audit-finding.md`
- Create: `studio-brain/_templates/project-review.md`
- Test: none (templates are blank skeletons by definition — nothing to structurally validate beyond visual inspection against Brain spec §4, done in Step 2)

**Interfaces:**
- Consumes: Brain spec §4.2–§4.9 (exact frontmatter fields and body sections per note type). No template for `manifesto` (singleton, already instantiated in Task 2 — a template for a file that can only ever exist once has no purpose).
- Produces: skeleton files for future manual note authoring (any module) and for the Module 5 Knowledge Extraction subagent to follow. Not read by any Module 1 thinking mode.

- [ ] **Step 1: Write all 8 template files**

`studio-brain/_templates/principle.md`:
```markdown
---
id: P-XXX
type: principle
title:
status: experimental
domain: []
stage: []
project_types: []
confidence:
source_projects: []
related: []
created:
tags: []
---

## Statement

## Reasoning

## Evidence

## Exceptions
```

`studio-brain/_templates/design-dna.md`:
```markdown
---
id: DNA-XXX
type: design-dna
title:
status: experimental
axis: []
project_types: []
related_principles: []
related: []
tags: []
---

## Statement

## Why This Is Ours

## Examples

## Where It Doesn't Apply
```

`studio-brain/_templates/pattern.md`:
```markdown
---
type: pattern
title:
status: experimental
domain: []
stage: []
project_types: []
related_principles: []
source_projects: []
tags: []
---

## Problem It Solves

## Implementation

## When Not To Use It

## Related Examples
```

`studio-brain/_templates/criterion-definition.md`:
```markdown
---
id: C-XXX
type: criterion-definition
title:
status: experimental
scale: "1-5 (1 = Very Weak, 5 = Excellent)"
description:
tags: []
---
```

`studio-brain/_templates/project-type-profile.md`:
```markdown
---
id: PT-XXX
type: project-type-profile
title:
status: experimental
weights:
related_principles: []
tags: []
---
```

`studio-brain/_templates/inspiration.md`:
```markdown
---
type: inspiration
title:
status: experimental
domain: []
project_types: []
source_url:
emotional_tone: []
related_principles: []
related_dna: []
tags: []
---

## Business Context

## Emotional Read

## Layout & Composition

## Typography

## Spacing & Rhythm

## Motion & Interaction

## Psychology At Play

## Conversion Mechanics

## Extractable Principles

## What NOT To Copy
```

`studio-brain/_templates/audit-finding.md`:
```markdown
---
type: audit-finding
title:
status: experimental
domain: []
source_projects: []
tags: []
---
```

`studio-brain/_templates/project-review.md`:
```markdown
---
type: project-review
title:
status: experimental
project_type:
outcome:
proposed_knowledge: []
proposed_dna: []
proposed_manifesto_revision: null
tags: []
---

## What Worked

## What Didn't

## Client Feedback

## Reusable Lessons

## How Should Our Philosophy Evolve?
```

- [ ] **Step 2: Verify each template's frontmatter `type:` and section headings match Brain spec §4 exactly**

Run: `grep -c "^type: " studio-brain/_templates/*.md` — expect a count of `1` per file (except `criterion-definition.md`, `project-type-profile.md`, and `audit-finding.md`, which have no body sections, matching their spec examples which show no `## sections`).
Cross-check each file's `## ` headings by eye against the "Body sections:" line in Brain spec §4.2–§4.9 for that type — every heading listed there must appear, in the same order, nothing extra.

- [ ] **Step 3: Commit**

```bash
git add studio-brain/_templates/
git commit -m "Add Studio Brain note-type templates"
```

---

### Task 8: Reference file — business-consultant.md

**Files:**
- Create: `skills/studio-orchestrator/references/business-consultant.md`
- Test: `scripts/validate_brain_note.py` (from Task 1, plain-file mode — no `--type`)

**Interfaces:**
- Consumes: `studio-brain/principles/` filtered by `#stage/business` (P-001, P-002 from Task 5).
- Produces: `## Business Context`, `## Target Users`, `## Constraints` sections in `project-workspace/<client-slug>/brief.md` (per the Project Workspace Contract above). Hands off to Discovery (Task 9), which consumes those three sections.

- [ ] **Step 1: Verify the validator fails before the file exists**

Run: `python3 scripts/validate_brain_note.py skills/studio-orchestrator/references/business-consultant.md --sections "## Purpose|## Process|## Consult Studio Brain|## Output|## Before Handing Off|## Hands Off To"`
Expected: FAIL, file does not exist.

- [ ] **Step 2: Write the file**

```markdown
# Business Consultant

## Purpose

First thinking mode in every new engagement. Establishes why this project exists in business terms before any design conversation starts. Every later mode inherits this mode's output — an unclear business context here propagates as an unjustified design decision later.

## When This Runs

Start of a new client engagement, immediately after the Orchestrator has read `studio-brain/manifesto.md` and confirmed (or created) `project-workspace/<client-slug>/`.

## Process

Ask the client (through the user, who is relaying or answering on the client's behalf) one question at a time, in this order. Do not move to the next question until the current one is answered — do not present all questions as a list.

1. What does this business actually do, in plain terms? Who pays them and why?
2. What is the single business outcome this website/project must move — leads, sales, signups, credibility, something else? If they had to pick one, which one?
3. Who is the target customer? Be specific — not "small businesses" but the actual buyer persona, their situation, what they're worried about when they land on the site.
4. Who are the 2-3 real competitors (or alternatives, including "doing nothing") the client is actually compared against?
5. Has this business tried a website/redesign before? What happened — what worked, what didn't, why did it fail if it failed?
6. What are the hard constraints — budget tier, timeline, existing brand assets, technical constraints, anything non-negotiable?

Push back gently on vague answers ("more customers" is not a business outcome — ask what "more customers" would look like as an action someone takes on the site). Do not accept the first answer if it's clearly a surface-level restatement of the question.

## Consult Studio Brain

Before forming any recommendation or follow-up question, read `studio-brain/principles/` filtered to notes tagged `#stage/business`. Let the reasoning behind those principles inform which follow-up questions matter most — do not just recite them to the client.

## Output

Write to `project-workspace/<client-slug>/brief.md`. Create the file if it doesn't exist. Append these three sections, in this order, at the end of the current content:

```
## Business Context
- What the business does:
- Who pays them and why:
- Primary business outcome this project must move:

## Target Users
- Primary buyer persona:
- What they're worried about / what objection they arrive with:
- Known competitors / alternatives:

## Constraints
- Budget tier:
- Timeline:
- Existing brand assets:
- Non-negotiables:
```

Fill in the actual answers gathered — never leave a field with the literal placeholder text above.

## Before Handing Off

Run the Critical Reviewer Level 1 self-check (`references/critical-reviewer.md`, Level 1 section) silently before moving to Discovery. If it surfaces something that needs the user's input, ask before continuing; otherwise proceed without narrating the check.

## Hands Off To

Discovery (`references/discovery.md`), which reads `## Business Context` and `## Target Users` from `brief.md` as its starting point.
```

- [ ] **Step 3: Verify it passes**

Run: `python3 scripts/validate_brain_note.py skills/studio-orchestrator/references/business-consultant.md --sections "## Purpose|## Process|## Consult Studio Brain|## Output|## Before Handing Off|## Hands Off To"`
Expected: PASS.

- [ ] **Step 4: Commit**

```bash
git add skills/studio-orchestrator/references/business-consultant.md
git commit -m "Add Business Consultant thinking mode reference"
```

---

### Task 9: Reference file — discovery.md

**Files:**
- Create: `skills/studio-orchestrator/references/discovery.md`
- Test: `scripts/validate_brain_note.py` (from Task 1, plain-file mode)

**Interfaces:**
- Consumes: `## Business Context`, `## Target Users` from `brief.md` (Task 8's output); `studio-brain/principles/` filtered by `#stage/discovery` (P-002, P-003, P-004 from Task 5).
- Produces: `## Discovery Findings` section in `brief.md`. Hands off to Strategy (Task 10), which consumes the full brief so far.

- [ ] **Step 1: Verify the validator fails before the file exists**

Run: `python3 scripts/validate_brain_note.py skills/studio-orchestrator/references/discovery.md --sections "## Purpose|## Process|## Consult Studio Brain|## Output|## Before Handing Off|## Hands Off To"`
Expected: FAIL.

- [ ] **Step 2: Write the file**

```markdown
# Discovery

## Purpose

Goes beneath the business-level answers Business Consultant gathered into how the target user actually experiences the problem this project solves. Business Consultant establishes *why the business needs this*; Discovery establishes *what the user's actual journey and objections look like*, so Strategy has real material to position against instead of assumptions.

## When This Runs

Immediately after Business Consultant hands off, same conversation, same project.

## Process

Read `## Business Context` and `## Target Users` from `project-workspace/<client-slug>/brief.md` first — do not re-ask what's already answered there.

Ask one question at a time:

1. Walk me through the moment the target user realizes they need this — what triggers the search? What are they thinking/feeling right then?
2. What would make this user trust a business like this within the first few seconds of landing on the site? What would make them leave immediately?
3. What objection or hesitation usually kills the deal for this business, even for an interested prospect?
4. Is there content, proof, or information this business has that most competitors in the space don't show clearly (certifications, guarantees, process transparency, results, reviews)?
5. What tone fits how this business actually operates — is it warm and personal, precise and technical, bold and confident, something else? Ask the client to describe it in their own words, then reflect it back before moving on.

If the user doesn't know an answer with confidence, say so explicitly and record it as an open assumption rather than inventing a confident-sounding answer.

## Consult Studio Brain

Read `studio-brain/principles/` filtered to `#stage/discovery`. If a principle directly explains why one of the client's answers matters (e.g. a principle about first-impression trust signals), name it when reflecting the answer back to the user — this is part of "the studio teaches while it works."

## Output

Append to `project-workspace/<client-slug>/brief.md`:

```
## Discovery Findings
- Trigger moment / what makes the user start looking:
- First-seconds trust signal:
- First-seconds deal-breaker:
- Primary objection that kills deals:
- Underused proof/content the client already has:
- Tone, in the client's own words:
- Open assumptions (unanswered or uncertain items):
```

## Before Handing Off

Run Critical Reviewer Level 1 (`references/critical-reviewer.md`). Pay particular attention to "Am I making assumptions?" — Discovery is the mode most likely to quietly assume an answer instead of flagging it as open.

## Hands Off To

Strategy (`references/strategy.md`), which reads the full `brief.md` so far (`## Business Context`, `## Target Users`, `## Constraints`, `## Discovery Findings`) to position the project and classify its Decision Framework project type.
```

- [ ] **Step 3: Verify it passes**

Run: `python3 scripts/validate_brain_note.py skills/studio-orchestrator/references/discovery.md --sections "## Purpose|## Process|## Consult Studio Brain|## Output|## Before Handing Off|## Hands Off To"`
Expected: PASS.

- [ ] **Step 4: Commit**

```bash
git add skills/studio-orchestrator/references/discovery.md
git commit -m "Add Discovery thinking mode reference"
```

---

### Task 10: Reference file — strategy.md

**Files:**
- Create: `skills/studio-orchestrator/references/strategy.md`
- Test: `scripts/validate_brain_note.py` (from Task 1, plain-file mode)

**Interfaces:**
- Consumes: full `brief.md` so far (Tasks 8–9 output); `studio-brain/principles/` filtered by `#stage/strategy` (P-001, P-004, P-005 from Task 5); `studio-brain/decision-framework/project-types/*.md` (Task 4, all 3 profiles) for classification.
- Produces: `## Strategic Positioning`, `## Project Type Classification` sections in `brief.md`. Hands off to Creative Director (Task 14), which consumes both, and whose Decision Framework step (Task 11) consumes `## Project Type Classification` specifically.

- [ ] **Step 1: Verify the validator fails before the file exists**

Run: `python3 scripts/validate_brain_note.py skills/studio-orchestrator/references/strategy.md --sections "## Purpose|## Process|## Consult Studio Brain|## Output|## Before Handing Off|## Hands Off To"`
Expected: FAIL.

- [ ] **Step 2: Write the file**

```markdown
# Strategy

## Purpose

Bridges Discovery and Creative Director. Converts everything gathered so far into an explicit position: what this project is competing to be the best at, and — just as important — what it is deliberately choosing not to be. Also performs Decision Framework Step 1 (project type classification), which Creative Director's Level 2 review depends on later.

## When This Runs

Immediately after Discovery hands off.

## Process

Read the full `brief.md` so far.

1. **Classify the project type.** Based on `## Business Context` and `## Target Users`, pick the closest match from `studio-brain/decision-framework/project-types/` (read the available Project Type Profile notes to see the current list — it is not fixed, per architecture §7). State the classification and briefly justify it against the profile's own weighting (e.g. "Local Service, because Conversion and Trust dominate the weighting and that matches what Discovery surfaced about deal-killing objections").
2. **Draft the positioning statement.** One sentence: "For [target user], [business] is the [category] that [distinct promise], unlike [competitors/alternative], because [reason]." Present it to the user and refine based on their reaction — do not treat the first draft as final.
3. **Name what this project will deliberately NOT do or be.** Per P-005 (`studio-brain/principles/P-005-name-what-you-will-not-do.md`) — positioning is sharpened by explicit exclusion, not just inclusion. Ask the user to confirm or push back.
4. **Confirm success criteria.** Restate the primary business outcome from Business Consultant as a concrete, later-checkable statement (e.g. "a first-time visitor can find pricing and request a quote within two clicks").

## Consult Studio Brain

Read `studio-brain/principles/` filtered to `#stage/strategy`, and the full set of `studio-brain/decision-framework/project-types/*.md` notes to perform the classification in Step 1.

## Output

Append to `project-workspace/<client-slug>/brief.md`:

```
## Strategic Positioning
- Positioning statement:
- What this project will NOT do/be:
- Success criteria (concrete, checkable):

## Project Type Classification
- Project type: <name, matching a studio-brain/decision-framework/project-types/*.md file>
- Why this classification: <one or two sentences citing the profile's own weighting>
```

## Before Handing Off

Run Critical Reviewer Level 1. "Does this support the business goals?" matters most here — a positioning statement that's clever but doesn't serve the business outcome from `## Business Context` should be caught now, not after Creative Director has built concepts on top of it.

## Hands Off To

Creative Director (`references/creative-director.md`), which reads `## Strategic Positioning` and `## Project Type Classification` as the brief for ideation, and uses the named project type to pull the correct weight profile later at Level 2 review.
```

- [ ] **Step 3: Verify it passes**

Run: `python3 scripts/validate_brain_note.py skills/studio-orchestrator/references/strategy.md --sections "## Purpose|## Process|## Consult Studio Brain|## Output|## Before Handing Off|## Hands Off To"`
Expected: PASS.

- [ ] **Step 4: Commit**

```bash
git add skills/studio-orchestrator/references/strategy.md
git commit -m "Add Strategy thinking mode reference"
```

---

### Task 11: Reference file — decision-framework.md

**Files:**
- Create: `skills/studio-orchestrator/references/decision-framework.md`
- Test: `scripts/validate_brain_note.py` (from Task 1, plain-file mode)

**Interfaces:**
- Consumes: `## Project Type Classification` from `brief.md` (Task 10); `## Concept Candidates` from `concept.md` (produced by Task 14); `studio-brain/decision-framework/project-types/*.md` (Task 4); `studio-brain/decision-framework/criteria/*.md` (Task 3).
- Produces: `## Decision Framework Scoring` section in `concept.md`. Consumed by Critical Reviewer Level 2 (Task 13) and by Creative Director's final selection step (Task 14).

- [ ] **Step 1: Verify the validator fails before the file exists**

Run: `python3 scripts/validate_brain_note.py skills/studio-orchestrator/references/decision-framework.md --sections "## Purpose|## Process|## Output|## Consumes|## Produces"`
Expected: FAIL.

- [ ] **Step 2: Write the file**

```markdown
# Decision Framework

## Purpose

A reusable mechanism for making any explicit design decision comparable and transparent — concept selection, Hero A/B, video vs photo, dark vs light, and any other decision the studio names as a real choice. Not a thinking mode; invoked by Critical Reviewer Level 2 (`references/critical-reviewer.md`) for concept selection in Module 1, and later by other modes for smaller decisions in Module 3+.

## When This Runs

Invoked by Critical Reviewer Level 2, after Creative Director has narrowed the Idea Generation Engine's raw batch down to 2-3 concept candidates.

## Process

**Step 1 — confirm the project type.** Already classified during Strategy (`## Project Type Classification` in `brief.md`). Read the matching note in `studio-brain/decision-framework/project-types/`.

**Step 2 — pull the weight profile.** The Project Type Profile note's `weights` frontmatter field lists each relevant criterion and its weight (summing to 100). Only score the criteria listed in this profile — do not invent additional criteria inline, and do not score a criterion the profile omits.

**Step 3 — read the criterion definitions.** For each criterion named in the weight profile, read the matching note in `studio-brain/decision-framework/criteria/` for its exact scale and description, so scoring is consistent across concepts and across sessions.

**Step 4 — score each candidate.** For each of the 2-3 concept candidates, assign 1-5 per criterion (1 = Very Weak, 5 = Excellent) per the criterion definition's scale. Write a one-line justification per score — a bare number is not a decision, it's an assertion.

**Step 5 — compute the weighted sum.** For each candidate: `sum(score_i * weight_i) / 100` across all criteria in the profile. Present the table with raw scores, weights, and the final weighted sum per candidate.

**Step 6 — state the recommendation, not just the number.** The highest weighted sum is a strong default recommendation, not an automatic winner — if a close second scores lower but resolves a concern from Critical Reviewer's qualitative review better, say so explicitly rather than mechanically picking the top number.

## Output

Written into `project-workspace/<client-slug>/concept.md`, `## Decision Framework Scoring` section:

```
## Decision Framework Scoring

Project type: <name> (studio-brain/decision-framework/project-types/PT-<slug>.md)

| Criterion | Weight | Candidate A | Candidate B | Candidate C |
|---|---|---|---|---|
| <criterion 1> | <weight>% | <1-5> — <one-line justification> | ... | ... |
| ... | | | | |
| **Weighted Sum** | | **<value>** | **<value>** | **<value>** |

Recommendation: <candidate>, because <reasoning, not just "highest score">.
```

## Consumes

- `## Project Type Classification` from `brief.md` (written by Strategy, `references/strategy.md`)
- `## Concept Candidates` from `concept.md` (written by Creative Director's evaluative phase, `references/creative-director.md`)
- `studio-brain/decision-framework/project-types/*.md`
- `studio-brain/decision-framework/criteria/*.md`

## Produces

`## Decision Framework Scoring` in `concept.md`, consumed by Critical Reviewer Level 2 when it writes `## Critical Review Notes` and by Creative Director when it writes `## Selected Concept`.
```

- [ ] **Step 3: Verify it passes**

Run: `python3 scripts/validate_brain_note.py skills/studio-orchestrator/references/decision-framework.md --sections "## Purpose|## Process|## Output|## Consumes|## Produces"`
Expected: PASS.

- [ ] **Step 4: Commit**

```bash
git add skills/studio-orchestrator/references/decision-framework.md
git commit -m "Add Decision Framework reference"
```

---

### Task 12: Reference file — idea-generation-engine.md

**Files:**
- Create: `skills/studio-orchestrator/references/idea-generation-engine.md`
- Test: `scripts/validate_brain_note.py` (from Task 1, plain-file mode)

**Interfaces:**
- Consumes: `## Strategic Positioning`, `## Discovery Findings` from `brief.md` (Tasks 9–10); `studio-brain/inspiration/*.md` (Task 6); `studio-brain/design-dna/*.md` (empty in Module 1 — must be handled gracefully, not as an error).
- Produces: `## Concept Seeds` section in `concept.md`. Consumed by Creative Director's evaluative phase (Task 14).

- [ ] **Step 1: Verify the validator fails before the file exists**

Run: `python3 scripts/validate_brain_note.py skills/studio-orchestrator/references/idea-generation-engine.md --sections "## Purpose|## When This Runs|## What It Reads|## Process|## Output|## Hands Off To"`
Expected: FAIL.

- [ ] **Step 2: Write the file**

```markdown
# Idea Generation Engine

## Purpose

A generative engine, not a thinking mode — the structural mirror of the Decision Framework (`references/decision-framework.md`), which is evaluative. Runs at the very start of Creative Director's turn, before any evaluation happens, so the studio genuinely diverges before it converges instead of elaborating the first plausible idea.

## When This Runs

First step of Creative Director's turn, immediately after Strategy hands off — before Creative Director does anything evaluative.

## What It Reads

Light-touch only:
- `studio-brain/inspiration/` — every note (research-library entries, Brain spec §4.7)
- `studio-brain/design-dna/` — every note, if any exist (may be empty in Module 1 — the studio's taste has not been seeded yet; treat an empty folder as normal, not an error)

Deliberately does **not** read `studio-brain/principles/` or `studio-brain/decision-framework/` at this stage. Pulling in evaluative criteria this early collapses the search space before it's had a chance to open up — that's Creative Director's evaluative phase and Critical Reviewer Level 2's job, later.

## Process

Using `## Strategic Positioning` and `## Discovery Findings` from `brief.md` as the only required grounding (plus whatever creative fuel the Brain reads above provide), generate 5-8 raw concept seeds. Each seed is a metaphor, narrative angle, or unexpected point of view for the project — not a fully-formed concept, not a layout, not a color palette. A seed should be expressible in one sentence.

The batch must include a mix:
- 2-3 "safe" seeds that clearly serve the positioning with low risk
- 2-3 "stretch" seeds that reinterpret the positioning from a less obvious angle
- 1-2 deliberately provocative or "unreasonable" seeds — ideas that might get cut, but that ensure the safe idea isn't the only one on the table when Decision Framework ranks candidates later

Do not evaluate, rank, or filter the seeds while generating them. Generation and judgment are different postures — mixing them is the default failure mode this engine exists to prevent.

## Output

Written into `project-workspace/<client-slug>/concept.md`, `## Concept Seeds` section:

```
## Concept Seeds

1. <one-sentence seed> — <safe / stretch / provocative>
2. ...
(5-8 total)
```

## Hands Off To

Creative Director's evaluative phase (`references/creative-director.md`), which narrows this batch to 2-3 concept candidates before Critical Reviewer Level 2 and the Decision Framework score them.
```

- [ ] **Step 3: Verify it passes**

Run: `python3 scripts/validate_brain_note.py skills/studio-orchestrator/references/idea-generation-engine.md --sections "## Purpose|## When This Runs|## What It Reads|## Process|## Output|## Hands Off To"`
Expected: PASS.

- [ ] **Step 4: Commit**

```bash
git add skills/studio-orchestrator/references/idea-generation-engine.md
git commit -m "Add Idea Generation Engine reference"
```

---

### Task 13: Reference file — critical-reviewer.md

**Files:**
- Create: `skills/studio-orchestrator/references/critical-reviewer.md`
- Test: `scripts/validate_brain_note.py` (from Task 1, plain-file mode)

**Interfaces:**
- Consumes: whatever the current mode just produced (Level 1); `## Concept Candidates`, `## Business Context`, `## Discovery Findings`, `## Strategic Positioning`, `## Constraints` from `concept.md`/`brief.md` (Level 2); invokes `references/decision-framework.md` (Task 11) at Level 2.
- Produces: `## Critical Review Notes` in `concept.md` (Level 2 only — Level 1 is silent by design and writes nothing).

- [ ] **Step 1: Verify the validator fails before the file exists**

Run: `python3 scripts/validate_brain_note.py skills/studio-orchestrator/references/critical-reviewer.md --sections "## Purpose|## Level 1|## Level 2|## Consumes|## Produces"`
Expected: FAIL.

- [ ] **Step 2: Write the file**

```markdown
# Critical Reviewer (Quality Layer)

## Purpose

Not a thinking mode, not a subagent — a quality layer every other reference file invokes at defined points, so the studio challenges its own output before committing to it. Two levels, run at different points in the sequence.

## Level 1 — Lightweight, After Every Thinking Mode

Run silently before transitioning from any mode (Business Consultant, Discovery, Strategy, Creative Director) to the next. Do not narrate this checklist to the user unless it surfaces something that needs their input.

Ask, against what the current mode just produced:
1. Do I have enough information to move forward, or am I guessing?
2. Am I making an assumption I haven't flagged as one?
3. Is there a stronger alternative I dismissed too quickly?
4. Does this support the business goals stated in `## Business Context`?
5. Does this align with the principles consulted for this mode (`studio-brain/principles/`, filtered by this mode's `#stage` tag)? Name the principle if it changes the answer.
6. **Anti-Template check** — does this feel generic, overused, or interchangeable with a competitor's site? Does it have personality specific to this client?
7. Should I ask the client another question before continuing, rather than filling the gap myself?

If any answer surfaces a real problem (missing fact, unflagged assumption, a generic-feeling answer), stop and raise it with the user before continuing — that is the one case this checklist is allowed to interrupt the conversation. Otherwise, proceed without mentioning that the check happened.

## Level 2 — Deep, After Creative Director's Evaluative Phase, Before Handing Off

The highest-leverage checkpoint in Module 1: challenging the narrowed concept candidates from multiple angles before the studio (in later modules) invests design time turning one into something concrete.

Run against the 2-3 concept candidates in `## Concept Candidates` (`concept.md`):

1. **Business perspective** — does this concept actually move the business outcome from `## Business Context`?
2. **User perspective** — does this concept address the trigger moment, trust signals, and objections from `## Discovery Findings`?
3. **UX perspective** — does anything about this concept imply a structure that would be awkward or confusing to actually build?
4. **Branding perspective** — is this concept consistent with `## Strategic Positioning`, including what the project explicitly chose not to be?
5. **Conversion perspective** — does this concept support the success criteria from `## Strategic Positioning`?
6. **Technical feasibility** — is there anything here that's unrealistic given the constraints in `## Constraints`?
7. **Originality / Anti-Template check (deep)** — is this concept genuinely distinct from what a competitor in this space would produce, not just superficially different? Would swapping the client's name and logo onto this concept feel wrong, or would it still fit almost anyone in the category?

Then invoke the **Decision Framework** (`references/decision-framework.md`) to score the candidates against the project type's weight profile.

Write findings — qualitative, not scores — into `concept.md`:

```
## Critical Review Notes
- Business perspective:
- User perspective:
- UX perspective:
- Branding perspective:
- Conversion perspective:
- Technical feasibility:
- Originality / Anti-Template check: <explicit generic/distinct verdict, with reasoning>
```

If a candidate fails badly on originality or business fit, say so plainly, even if the Decision Framework's weighted score doesn't fully capture it — Level 2's job is to improve or replace a weak concept while it's still cheap to change, not to defer entirely to the numeric score.

## Consumes

- Whatever the current mode just produced (Level 1)
- `## Concept Candidates`, `## Business Context`, `## Discovery Findings`, `## Strategic Positioning`, `## Constraints` (Level 2)
- `studio-brain/principles/` filtered by the current mode's `#stage` tag

## Produces

- Nothing written for Level 1 (silent unless it interrupts)
- `## Critical Review Notes` in `concept.md`, plus triggers `references/decision-framework.md` which writes `## Decision Framework Scoring` (Level 2)
```

- [ ] **Step 3: Verify it passes**

Run: `python3 scripts/validate_brain_note.py skills/studio-orchestrator/references/critical-reviewer.md --sections "## Purpose|## Level 1|## Level 2|## Consumes|## Produces"`
Expected: PASS.

- [ ] **Step 4: Commit**

```bash
git add skills/studio-orchestrator/references/critical-reviewer.md
git commit -m "Add Critical Reviewer quality layer reference (L1+L2, Anti-Template)"
```

---

### Task 14: Reference file — creative-director.md

**Files:**
- Create: `skills/studio-orchestrator/references/creative-director.md`
- Test: `scripts/validate_brain_note.py` (from Task 1, plain-file mode)

**Interfaces:**
- Consumes: `## Strategic Positioning`, `## Discovery Findings`, `## Constraints`, `## Project Type Classification` from `brief.md`; `## Concept Seeds` (Task 12); `## Critical Review Notes`, `## Decision Framework Scoring` (Tasks 13, 11); `studio-brain/principles/` filtered by `#stage/creative-director` (P-006, P-007, P-008 from Task 5).
- Produces: `## Concept Candidates`, `## Selected Concept` in `concept.md` — the final Module 1 deliverable. Consumed by Task 15 (`SKILL.md`'s "Ending Module 1" step) and Task 16 (the dry run's acceptance check).

- [ ] **Step 1: Verify the validator fails before the file exists**

Run: `python3 scripts/validate_brain_note.py skills/studio-orchestrator/references/creative-director.md --sections "## Purpose|## Process|## Output|## Before Finishing|## End of Module 1|## Consumes|## Produces"`
Expected: FAIL.

- [ ] **Step 2: Write the file**

```markdown
# Creative Director

## Purpose

Owns ideation and concept selection. Internally runs two distinct postures in sequence: generation (delegated to the Idea Generation Engine) and evaluation (this mode's own judgment, then handed to Critical Reviewer Level 2 and the Decision Framework for the deeper pass). In Module 1, this mode's output is the final deliverable — Art Director, UX Architect, Visual Director, and Production Planner are Module 3 and do not run yet.

## When This Runs

Immediately after Strategy hands off.

## Process

**Step 1 — generate.** Invoke the Idea Generation Engine (`references/idea-generation-engine.md`) first, before doing any evaluation. It reads `studio-brain/inspiration/` and `studio-brain/design-dna/` and writes `## Concept Seeds` (5-8 raw seeds) into `concept.md`. Do not skip straight to evaluating the first seed that sounds good — the engine's whole purpose is to prevent that.

**Step 2 — evaluate and narrow.** Once the seed batch exists, switch posture from generation to judgment. Read `## Strategic Positioning`, `## Discovery Findings`, and `## Constraints` from `brief.md`. Narrow the 5-8 seeds to 2-3 concept candidates worth developing further — for each, expand the one-sentence seed into a short paragraph: what the concept is, why it fits the positioning, and what it would feel like to a first-time visitor. Discard seeds that don't survive this expansion (a seed that can't be expanded into something concrete usually wasn't a real concept).

**Step 3 — consult Studio Brain.** Read `studio-brain/principles/` filtered by `#stage/creative-director` (includes P-006 on high-contrast CTAs in trust-sensitive contexts, P-007 on originality relative to the actual competitive set, P-008 on concepts needing to compress to one sentence before evaluation). Use these to sanity-check the narrowed candidates before handing off — a candidate that can't be summarized in one sentence per P-008 isn't ready yet.

**Step 4 — hand off for deep review.** Do not self-score the candidates. Hand off to Critical Reviewer Level 2 (`references/critical-reviewer.md`), which runs its own multi-angle review and invokes the Decision Framework (`references/decision-framework.md`) to score the candidates.

**Step 5 — select.** After Level 2's review and the Decision Framework's scoring both exist in `concept.md`, state the selected concept and why — referencing both the qualitative review and the weighted score, per the Decision Framework's own Step 6 (a close-but-lower-scoring candidate can still win if the qualitative review found a decisive problem with the top score).

## Output

Written into `project-workspace/<client-slug>/concept.md`:

```
## Concept Candidates

### Candidate A: <name>
<short paragraph: what it is, why it fits positioning, what it feels like>

### Candidate B: <name>
...

(2-3 total)

## Selected Concept

<candidate name> — <reasoning referencing both Critical Review Notes and Decision Framework Scoring>
```

(`## Concept Seeds`, `## Decision Framework Scoring`, and `## Critical Review Notes` are written by the Idea Generation Engine, the Decision Framework, and Critical Reviewer Level 2 respectively, as described above — Creative Director's own writes are `## Concept Candidates` and `## Selected Concept`.)

## Before Finishing

Run Critical Reviewer Level 1 on the final `## Selected Concept` itself, same as every other mode — the Anti-Template check applies to the final pick, not just the candidates that lost.

## End of Module 1

Once `## Selected Concept` is written, tell the user plainly that this is where Module 1's scope ends — Art Director, UX Architect, Visual Director, and Production Planner (Module 3) are not yet built. Do not attempt to continue into visual or UX territory.

## Consumes

- `## Strategic Positioning`, `## Discovery Findings`, `## Constraints`, `## Project Type Classification` from `brief.md`
- `## Concept Seeds` (from Idea Generation Engine)
- `## Critical Review Notes`, `## Decision Framework Scoring` (from Critical Reviewer Level 2 / Decision Framework)
- `studio-brain/principles/` filtered by `#stage/creative-director`

## Produces

- `## Concept Candidates`, `## Selected Concept` in `concept.md` — the final Module 1 deliverable
```

- [ ] **Step 3: Verify it passes**

Run: `python3 scripts/validate_brain_note.py skills/studio-orchestrator/references/creative-director.md --sections "## Purpose|## Process|## Output|## Before Finishing|## End of Module 1|## Consumes|## Produces"`
Expected: PASS.

- [ ] **Step 4: Commit**

```bash
git add skills/studio-orchestrator/references/creative-director.md
git commit -m "Add Creative Director thinking mode reference (IGE + evaluation + handoff)"
```

---

### Task 15: SKILL.md — Orchestrator entry point

**Files:**
- Create: `skills/studio-orchestrator/SKILL.md`
- Test: manual grep check (Step 3) — this file's frontmatter schema (`name`/`description`) differs from Brain notes, so it isn't run through `validate_brain_note.py`

**Interfaces:**
- Consumes: all 7 reference files (Tasks 8–14); `studio-brain/manifesto.md` (Task 2).
- Produces: the loadable skill itself — `skills/studio-orchestrator/SKILL.md`, auto-discovered by Claude Code from the `skills/*/SKILL.md` convention (verified in Task 1's research; no entry needed in `plugin.json`).

- [ ] **Step 1: Write the file**

```markdown
---
name: studio-orchestrator
description: Use when starting or continuing a client design engagement. Sequences the studio through Business Consultant, Discovery, Strategy, and Creative Director thinking modes, with mandatory quality review (Critical Reviewer) and concept scoring (Decision Framework) before any UX or visual work begins. Do not use for one-off design questions unrelated to a specific client project — this skill runs a full discovery-to-concept sequence.
---

# Studio Orchestrator

## Purpose

The single entry point that runs the studio's thinking modes in one continuous, self-questioning conversation instead of disconnected subagent reports. See `docs/superpowers/specs/2026-07-09-ai-design-studio-architecture-design.md` §3 for why this is one orchestrator rather than 8 separate agents.

Module 1 scope: Business Consultant → Discovery → Strategy → Creative Director. Art Director, UX Architect, Visual Director, and Production Planner (Module 3) are not implemented yet — this skill stops after Creative Director's `## Selected Concept`.

## Session Start

1. Read `studio-brain/manifesto.md` in full — this is the studio's identity and philosophy, and must inform every mode's tone and judgment for the rest of the session.
2. Determine the client slug. If the user hasn't named one, ask for a short kebab-case identifier for this engagement (e.g. `acme-plumbing`).
3. Check whether `project-workspace/<client-slug>/brief.md` already exists.
   - **If it doesn't exist:** this is a new engagement. Create the directory and start at Business Consultant (`references/business-consultant.md`).
   - **If it exists:** this is a continuing engagement. Read `brief.md` (and `concept.md` if present) to determine which sections are already filled in, and resume at the first mode whose output section is missing. Do not re-run a mode whose section is already present unless the user explicitly asks to revisit it.

## Sequencing

Run these in strict order — the MVP does not run modes in parallel (architecture §14, Open Questions):

1. **Business Consultant** (`references/business-consultant.md`) → writes `## Business Context`, `## Target Users`, `## Constraints` to `brief.md`
2. **Discovery** (`references/discovery.md`) → writes `## Discovery Findings` to `brief.md`
3. **Strategy** (`references/strategy.md`) → writes `## Strategic Positioning`, `## Project Type Classification` to `brief.md`
4. **Creative Director** (`references/creative-director.md`) → internally runs the Idea Generation Engine, its own evaluative narrowing, Critical Reviewer Level 2, and the Decision Framework → writes `## Concept Seeds`, `## Concept Candidates`, `## Decision Framework Scoring`, `## Critical Review Notes`, `## Selected Concept` to `concept.md`

After each of modes 1-3, run Critical Reviewer Level 1 (`references/critical-reviewer.md`, Level 1 section) before advancing to the next mode — this is specified inside each mode's own reference file under "Before Handing Off"; the Orchestrator's job is just to make sure that step isn't skipped.

## Ending Module 1

Once Creative Director writes `## Selected Concept`, present it to the user along with a short summary of the Decision Framework scoring. State explicitly that the studio's next steps (Art Director's artistic direction, UX structure, visual system, production brief) are Module 3 and not yet available in this plugin version.

## Files This Skill Reads And Writes

- Reads: `studio-brain/manifesto.md`, `studio-brain/principles/*.md`, `studio-brain/inspiration/*.md`, `studio-brain/design-dna/*.md`, `studio-brain/decision-framework/**/*.md`
- Writes: `project-workspace/<client-slug>/brief.md`, `project-workspace/<client-slug>/concept.md`
- Never writes to `studio-brain/` — Module 1 is read-only against the Brain (architecture §11, §13). Writing/promotion is Module 5.
```

- [ ] **Step 2: Verify frontmatter has the required `description` field**

Run: `head -5 skills/studio-orchestrator/SKILL.md | grep -q "^description:" && echo "PASS: description present" || echo "FAIL: description missing"`
Expected: `PASS: description present`.

- [ ] **Step 3: Verify all 7 reference files it points to actually exist**

Run:
```bash
for f in business-consultant discovery strategy creative-director idea-generation-engine critical-reviewer decision-framework; do
  test -f "skills/studio-orchestrator/references/$f.md" && echo "PASS: $f.md exists" || echo "FAIL: $f.md missing"
done
```
Expected: 7 `PASS:` lines.

- [ ] **Step 4: Commit**

```bash
git add skills/studio-orchestrator/SKILL.md
git commit -m "Add Studio Orchestrator SKILL.md entry point"
```

---

### Task 16: End-to-end dry run against a sample client brief

**Files:**
- Create: `project-workspace/acme-plumbing/brief.md` (produced by invoking the skill, not authored directly)
- Create: `project-workspace/acme-plumbing/concept.md` (produced by invoking the skill, not authored directly)
- Test: manual acceptance checklist against architecture §13's Module 1 success criterion (Step 3 below)

**Interfaces:**
- Consumes: the entire plugin built in Tasks 1–15.
- Produces: the two output files, verified against the Project Workspace Contract and against architecture §13: *"can run a complete discovery + concept session on a real client brief end to end, including a divergent ideation pass and a Level 2 review that scores 2–3 concept candidates against a weighted profile."*

- [ ] **Step 1: Invoke the skill with a fixed sample brief**

In a live Claude Code session with this plugin loaded, start a new conversation and provide this client brief upfront (the Orchestrator should recognize already-answered items from Business Consultant's and Discovery's question lists and not redundantly re-ask them):

> New client: Acme Plumbing, a family-owned residential plumbing company in a mid-size US county, in business 12 years, licensed and insured. They want a new website. Their main problem: their current site looks outdated and they're not getting enough calls from it — most business still comes from referrals and a Google Business listing. They want more people to call or request a quote directly from the site. Their main competitors are two larger regional plumbing franchises with bigger ad budgets, and "just calling around" / Google Business listings as the real alternative. They tried a DIY Squarespace site two years ago that nobody could find and that didn't build any trust — it looked like a template. Budget is modest (a few thousand dollars), timeline is 6-8 weeks, no existing brand guide, they do have a logo they like. Target customer: homeowners with an urgent plumbing problem (leak, no hot water, clogged drain) who are stressed and want reassurance they're hiring someone reliable, fast. Tone: warm but competent, not corporate, not gimmicky.

Use client slug `acme-plumbing`. Let the Orchestrator run the full sequence (Business Consultant → Discovery → Strategy → Creative Director) to completion without interrupting it, answering any genuine follow-up questions it asks that weren't covered by the brief above.

- [ ] **Step 2: Confirm the two output files exist with no placeholder text**

Run:
```bash
test -f project-workspace/acme-plumbing/brief.md && echo "PASS: brief.md exists"
test -f project-workspace/acme-plumbing/concept.md && echo "PASS: concept.md exists"
grep -n "^- .*:\s*$" project-workspace/acme-plumbing/brief.md project-workspace/acme-plumbing/concept.md
```
Expected: both `PASS:` lines print. The `grep` finds any field line ending in a bare colon with nothing after it (an unfilled template field) — expected output is empty; any match is a failure to fix before proceeding.

- [ ] **Step 3: Check the acceptance checklist against architecture §13's success criterion**

Manually confirm, reading the two files:
1. `brief.md` contains all six required sections (`## Business Context`, `## Target Users`, `## Constraints`, `## Discovery Findings`, `## Strategic Positioning`, `## Project Type Classification`), each with real content specific to Acme Plumbing (not generic placeholder-sounding text).
2. `## Project Type Classification` names **Local Service** and justifies it against `PT-local-service.md`'s weighting.
3. `concept.md`'s `## Concept Seeds` contains 5-8 seeds, and includes at least one seed explicitly labeled `safe`, one `stretch`, and one `provocative` (the divergent ideation pass required by §13).
4. `## Concept Candidates` contains 2-3 candidates, each with a paragraph explaining fit to positioning.
5. `## Critical Review Notes` covers all 7 angles listed in `critical-reviewer.md` Level 2, including an explicit Anti-Template verdict naming whether the concept feels generic or distinct.
6. `## Decision Framework Scoring` uses the **Local Service** weight profile (Conversion 35%, Trust 25%, Usability 20%, Branding 10%, Memorability 5%, Originality 5%), scores 2-3 candidates 1-5 per criterion with justifications, and computes a weighted sum per candidate (spot-check the arithmetic on one row by hand).
7. `## Selected Concept` names a candidate and justifies it referencing both the Critical Review Notes and the Decision Framework score.
8. Confirm via the conversation transcript (not a file — Level 1 is silent by design) that Critical Reviewer Level 1 ran between each of the four modes, and either passed silently or surfaced a real question to the user.

If any item fails, fix the relevant reference file from Tasks 8–14 (not the output files directly — the output files are regenerated, not hand-patched) and re-run Step 1.

- [ ] **Step 4: Commit the dry-run output as a real fixture**

```bash
git add project-workspace/acme-plumbing/
git commit -m "Add Acme Plumbing dry run — validates Module 1 end-to-end"
```

---

## Self-Review

**Spec coverage.** Every architecture §13 Module 1 scope item maps to a task: Business Consultant (Task 8), Discovery (Task 9), Strategy (Task 10), Creative Director (Task 14), Critical Reviewer L1+L2 with Anti-Template (Task 13), Decision Framework (Task 11), Idea Generation Engine (Task 12), Studio Brain read access (Tasks 2–7, consumed throughout), SKILL.md orchestration (Task 15), end-to-end success criterion (Task 16). The `.claude-plugin/plugin.json` open question from architecture §14 is resolved in Task 1 against verified Claude Code plugin schema.

**Placeholder scan.** No task step says "add appropriate content," "similar to Task N," or leaves a code block incomplete — every Brain note and reference file is written in full in its task. `_templates/*.md` (Task 7) intentionally contain blank fields (`title:`, `## Statement` with no body) — that is the templates' correct, defined shape per Brain spec §4, not a plan placeholder.

**Type/interface consistency.** Section headers are used identically everywhere they cross a task boundary: `## Business Context` / `## Target Users` / `## Constraints` (Task 8) match what Task 9's "Process" step reads and what Task 16's Step 3 checks. `## Concept Seeds` (Task 12) matches what Task 14 Step 1 reads. `## Decision Framework Scoring` (Task 11) matches what Task 13 Level 2 and Task 14 Step 5 reference. Criterion and project-type IDs (`C-conversion`, `PT-local-service`, etc., Tasks 3–4) match exactly what `decision-framework.md` (Task 11) and `strategy.md` (Task 10) instruct the Orchestrator to read.

**Scope check.** Single module, single plan — no decomposition needed. Every file this plan creates lives under Module 1's explicit boundary (architecture §13); Module 3+ reference files (`art-director.md`, `ux-architect.md`, etc.) are named in architecture §10 but deliberately not created here.

## Execution Handoff

Plan complete and saved to `docs/superpowers/plans/2026-07-09-studio-orchestrator-mvp.md`. Two execution options:

1. **Subagent-Driven (recommended)** — I dispatch a fresh subagent per task, review between tasks, fast iteration
2. **Inline Execution** — Execute tasks in this session using executing-plans, batch execution with checkpoints

Which approach?
