# Decision Framework Project Types — Index

Lightweight lookup for `decision-framework/project-types/`. Strategy Step 1 classifies every new
engagement by scanning what's available — read this index to classify, then open only the one
matching full note to cite its exact weighting and confirm the classification. The list is not
fixed (architecture §7); a new profile added later should get a row here too.

| ID | Title | Weights (highest first) | Summary | When To Use | Related |
|---|---|---|---|---|---|
| PT-local-service | Local Service | Conversion 35, Trust 25, Usability 20, Branding 10, Memorability 5, Originality 5 | Local, in-person service businesses where a stressed or urgent buyer decides fast whether to trust a specific company. | Classify here when Conversion and Trust dominate what Discovery surfaced — a direct local buyer relationship, not a self-serve evaluation journey. | P-001, P-006 |
| PT-saas | SaaS | Usability 30, Information Architecture 25, Trust 20, Conversion 15, Branding 10 | Self-serve software evaluated by a technical-enough buyer who needs to understand and navigate the product before trusting it. | Classify here when Usability and Information Architecture dominate — the buyer's core task is evaluating and understanding a product, not urgently vetting a local vendor. | — (see `inspiration/linear-app-onboarding.md` for a worked SaaS reference, even though no principle is yet linked in frontmatter) |
| PT-creative-agency | Creative Agency | Originality 30, Branding 25, Memorability 20, Usability 15, Conversion 10 | Portfolio-led agencies whose visitors are already evaluating creative capability and fit, not being introduced to the category. | Classify here when Originality and Branding dominate — the audience already wants the work, isn't being persuaded to trust the category itself. | P-007 |

**Coverage note:** 3/3 project types indexed. Weights are copied here for scanability only — the
full note's `weights:` frontmatter is the source of truth for actual scoring; if they ever
disagree, this index is stale. See `docs/PROJECT_STATUS.md` Technical Debt.
