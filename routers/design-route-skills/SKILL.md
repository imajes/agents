---
name: design-route-skills
description: Choose a skill for an ambiguous UX, visual design, or design implementation request. Route by the artifact the user wants to inspect, change, compare, or produce.
---

# Design skill router

Start with the requested output and its source material. Honor an explicitly chosen workflow. Otherwise select one available primary skill from the table and follow its instructions, including its provider prerequisites. Use a second skill when the user wants a separate output or the first requires it.

| What the user wants | Primary route |
| --- | --- |
| Findings on an existing product screen, interaction, or multi-step flow | `product-design:audit` for an evidence-based UX critique. For a requested change to layout, typography, responsiveness, or interaction states in an existing frontend, use `impeccable:impeccable`. |
| Several visual directions to compare before selecting one | `product-design:ideate`. When the user explicitly invokes Product Design with an open-ended brief, use `product-design:index`. |
| Code matching a chosen reference | Use `product-design:image-to-code` for an image or screenshot, `product-design:url-to-code` for a live page the user wants reproduced, or `figma:figma-design-to-code` for a Figma design. For a Figma node targeting SwiftUI, also follow `figma:figma-swiftui`. An exported PNG with no accessible node follows the screenshot route. |
| Make or edit a design in Figma | `figma:figma-generate-design` for design work on the canvas. Use `figma:figma-use` before an operation that calls `use_figma`, and follow the specific Figma workflow for its artifact. |
| A visual asset | `icon-chooser` to select and export an existing library icon. Use `svg-3d-design:svg-3d-design` for an original SVG or 3D asset, or `imagegen` for a requested raster image or edit. For a campaign or a coordinated set of creative assets, use `creative-production:produce`. |
| A print-ready kit of cards, labels, or cut sheets | `design-print-kits` for page layout, stock, and cut geometry. A printer connection or transport defect belongs in the engineering workflow. |

When “design” refers to product scope or success criteria, go directly to the relevant product skill, such as `pm-execution:create-prd` for a requirements document. A request to fix backend code or edit ordinary prose can proceed directly. If a proposed provider is unavailable, use another available route only if it can deliver the requested artifact faithfully. Explain any missing access that prevents work on the user's original file.
