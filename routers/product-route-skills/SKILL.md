---
name: product-route-skills
description: Choose a skill when a product discovery, prioritization, measurement, or requirements request could fit several workflows. Use the decision the user needs to make to select the next skill.
---

# Product skill router

Identify the decision or deliverable the user needs next. If they named a skill or explicitly requested @Plan for a working brief, use that workflow when available. Otherwise choose one primary route, check that the current session offers it, and follow its instructions. Add another only for a distinct requested outcome.

| What the user needs | Primary route |
| --- | --- |
| Work out who has a problem, when it happens, or which assumptions shape the framing | `product-manager-skills:problem-framing-canvas`. If the evidence is already in hand and the deliverable is a concise statement, use `product-manager-skills:problem-statement`. |
| Be challenged on a proposed plan or design decision | `mattpocock-skills:grilling`. When asked to facilitate a group decision, start with `product-manager-skills:workshop-facilitation`, even if the group is choosing features. Bring in a prioritization framework when the group reaches that choice. |
| Decide which uncertainty to test first | `pm-product-discovery:prioritize-assumptions`. For choosing among candidate features or investments, use `pm-execution:prioritization-frameworks`. |
| Define how to measure a product outcome | `data-analytics:design-kpis`. If the user already has results and wants to use them to make a decision, use `data-analytics:product-business-analysis`. |
| Turn a product decision into requirements with scope and release criteria | `pm-execution:create-prd`. Use known evidence and mark unresolved decisions in the brief. |

Three specialist workflows depend on what is enabled in the session. For a conversation with a customer about past behavior, prefer `interview-script` when offered. For a journey split into releases, prefer `user-story-mapping`. For designing a trial around a specific product risk, prefer `derisk-measurement-advisor`. If the specialist is unavailable, carry out the requested interview prep, map, or trial design directly. A request for a customer interview calls for questions the customer can answer from experience. Grilling the product owner serves a different purpose.

For “design onboarding,” route by the open question. Deciding whose problem onboarding solves belongs here. Critiquing an existing signup flow belongs with `product-design:audit`. An implementation task with agreed requirements can proceed in its engineering workflow. Ask a focused question only when the requested outcome is genuinely unclear.
