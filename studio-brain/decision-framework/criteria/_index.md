# Decision Framework Criteria — Index

Lightweight lookup for `decision-framework/criteria/`. Decision Framework Step 3 already tells you
exactly which criteria to open (the ones named in the current project's weight profile) — this
index exists for everyone else: scanning what's available before writing a new Project Type
Profile, or understanding an existing one without opening every criterion file individually.

| ID | Title | Summary | Used By (project types, weight) | Related |
|---|---|---|---|---|
| C-conversion | Conversion Potential | How strongly this option is likely to move the user toward the primary business goal. | Local Service (35%), SaaS (15%), Creative Agency (10%) | — |
| C-trust | Trust | How strongly this option builds credibility and reduces perceived risk for a skeptical first-time visitor. | Local Service (25%), SaaS (20%) | — |
| C-usability | Usability | How easily and efficiently a user can accomplish their goal without confusion or friction. | Local Service (20%), SaaS (30%), Creative Agency (15%) | — |
| C-branding | Branding | How strongly this option reinforces a distinct, memorable identity rather than generic category convention. | Local Service (10%), SaaS (10%), Creative Agency (25%) | — |
| C-memorability | Memorability | How likely a visitor is to specifically recall this experience after leaving it. | Local Service (5%), Creative Agency (20%) | — |
| C-originality | Originality | How distinct this option is from what competitors in the client's actual category are already doing. | Local Service (5%), Creative Agency (30%) | P-007 (defines the working definition of "originality" this criterion scores against) |
| C-information-architecture | Information Architecture | How clearly this option organizes content so users can find and understand what matters to them. | SaaS (25%) | — |

**Coverage note:** 7/7 criteria indexed. "Used By" is derived from the three existing Project Type
Profiles at time of writing — if a new profile is added or an existing one reweighted, update both
this column and `decision-framework/project-types/_index.md`. If this drifts, see
`docs/PROJECT_STATUS.md` Technical Debt.
