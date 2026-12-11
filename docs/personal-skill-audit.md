# Personal skill audit and routing proposal

December 11, 2026 · Beads `agents-misc-skill-audit`

Give the collection six entrypoints. Use `$design` to choose a visual workflow, `$plan` to clarify and track work, `$build` to change or assess code, `$ship` to manage Git and PRs, `$operate` to work with local apps and diagnostics, and `$produce` to make documents and media. Each entrypoint owns a small routing table and links to the specialist skills beneath it. People can still call a specialist directly.

## Keep and retire

I inventoried 55 `SKILL.md` paths under `~/.agents/skills`, following directory symlinks. That includes eight curated upstream product links and one hidden, repo-local Beads skill inside the linked `debug-last-turn` checkout. I used the installed files, the configured disable rules, the current session's available skills and tools, and a separate catalog probe. The dispositions reflect distinct capability, provider overlap, and compatibility with James's workflow. They are independent of usage frequency, which this audit did not measure.

- **Retire first.** `sora-generate-video` has a retired backend. `figma-implement-design`, `figma-inspect-design`, and `github-address-comments` are disabled and have current routes. The active Documents skill already covers the local DOCX workflow. [OpenAI API deprecations](https://developers.openai.com/api/docs/deprecations#past-deprecations)
- **Fold into another workflow.** Keep CI triage, structural and literal rewrite recipes, repository inventories, shell composition rules, and approved external Playwright mechanics as references or helpers. The invocable units should match what James asks the agent to accomplish.
- **Preserve shortcuts and consolidate installs on their own merits.** Keep `grill-me` as an explicit shortcut to `grilling`. Both Impeccable installs are active and overlap, with some local-only guidance to account for. Juice has one active standalone skill and a byte-identical copy in a plugin source folder.
- **Move out of global discovery pending qualification.** `cra` currently steers ordinary signed-in browser work to Cra. `hatch-pet` is disabled and still has Codex-specific local packaging value. `linear-manage-tickets` assumes a connector that this session does not offer. `valkey-manage-ephemeral-state` demonstrates a lock that can survive indefinitely if the writer exits between acquisition and expiry.
- **Keep the local advantages.** Examples include Font Awesome Pro Plus selection, print imposition and cut guides, the workbench camera, Codex turn diagnostics, ownership mapping, Rex commands tied to the installed CLI, and the Beads policy that applies to James's projects.

In the inventory below, **Keep** means retain a skill entrypoint, with repairs where identified. **Fold** means absorb its worthwhile behavior into a named route or reference and withdraw the old entrypoint. **Retire** means stop exposing it and retain its history. **Incubate** means retain source outside the active tree until it qualifies for a specific role. **Repo only** means leave the entry with its owning project.

## Proposed homes

| Entrypoint | Owns | Nested routes when needed |
| --- | --- | --- |
| `design/SKILL.md` | Assess or change an interface, explore directions, implement a visual reference, choose an icon, lay out a physical kit | `frontend/` if that lane needs a separate decision table |
| `plan/SKILL.md` | Frame a problem, prioritize, facilitate a decision, write requirements, set up or track a project | `product/<provider>/` for selected upstream product skills, `tracking/` for Beads |
| `build/SKILL.md` | Rewrite code and configuration, review, measure performance, author shell, assess software security | `rewrite/SKILL.md`, `shell/`, `security/` |
| `ship/SKILL.md` | Set up and coordinate a worktree, commit, triage PR feedback or CI | `worktrees/`, `references/github-ci.md` |
| `operate/SKILL.md` | Use the browser, terminal, native desktop, Codex diagnostics or notifications | `browser/` for IAB guidance and approved external-browser exceptions |
| `produce/SKILL.md` | Edit document files, narrate or transcribe audio, capture from the workbench camera | `documents/`, `audio/`, `capture/` |

Each home below is relative to `~/.agents/skills/` unless it starts with `incubator/`, which is relative to `~/.agents/`. A destination ending in a bare skill slug denotes that directory's `SKILL.md`. Grouping directories can stay simple until they have a routing choice worth exposing. Cross-domain links point to one canonical owner.

## Full inventory

| Current entry | Disposition and destination | Reason or prerequisite |
| --- | --- | --- |
| `browser/playwright-automate-browser` | **Fold** → `operate/browser/SKILL.md` and `operate/browser/references/external-playwright.md` | IAB is the routine browser route. Keep useful session and snapshot recipes for explicitly approved external Playwright. Retain the wrapper only if that exception workflow still uses it. |
| `browser/playwright-manage-window-bounds` | **Fold** → `operate/browser/references/external-window-bounds.md` | Physical headed Chrome resizing is a distinct exception. Preserve its baseline, verify, and restore sequence for approved sessions. |
| `browser/screenshot-capture-desktop` | **Keep** → `operate/screenshot-capture-desktop` | Native screen, window, and region capture still matter. Use IAB for browser capture and fix temporary-file defaults and permission guidance before moving. |
| `code/ast-grep-refactor` | **Keep** → `build/rewrite/ast-grep-refactor` | Installed tool and workflow for AST matching, scoped rewrites, and post-edit verification. |
| `code/comby-structural-rewrite` | **Fold** → `build/rewrite/references/structural-fallback.md` | Useful when a parser cannot express the rewrite. `comby` was absent from the audit shell's PATH, so use only in a workspace with a working runtime. |
| `code/difftastic-review` | **Keep** → `build/difftastic-review` | Useful for semantic review when a textual diff obscures changes. Scope stays review and verification. |
| `code/hyperfine-benchmark` | **Keep** → `build/hyperfine-benchmark` | The before/after sampling and comparable workloads give performance claims a reproducible basis. |
| `code/markdown-modernize` | **Keep** → `produce/documents/markdown-modernize` | Focused format cleanup with meaning and examples preserved. |
| `code/scc-codebase-survey` | **Fold** → `build/references/repository-survey.md` | Keep the installed `scc` tool and survey recipe for cases where size and language mix affect scope. Remove the broad startup trigger. |
| `code/sd-find-replace` | **Fold** → `build/rewrite/references/literal-replacement.md` | The literal-match and review recipe is useful within rewrite routing. `sd` is a tool choice inside that workflow. |
| `code/yq-yaml-edit` | **Keep** → `build/rewrite/yq-yaml-edit` | Structured YAML work benefits from exact paths, preserved shapes, and checking the resulting file. |
| `codex/debug-last-turn` | **Keep** → `operate/debug-last-turn` | Relink the whole skill directory toward its owning repository. Its Codex diagnostics are distinct from generic log inspection. |
| `codex/debug-last-turn/.agents/skills/beads` | **Repo only** → the `debug-last-turn` checkout's `.agents/skills/beads` | Hidden descendant inside the directory symlink. The global catalog probe did not expose it. |
| `codex/hatch-pet` | **Incubate** → `incubator/hatch-pet` | Already disabled. Work Pets covers ChatGPT Work v2 creation and QA. Preserve the local Codex packaging, scripts, and tests while verifying whether a Codex-only route still needs them. Audit its legacy `~/.codex/skills/hatch-pet` link during migration. |
| `cra` | **Incubate** → `incubator/cra` or let Cra own its generated integration | Its broad trigger conflicts with the IAB rule and the generated file can be rewritten by the app. Any personal wrapper should require James's explicit authorization before communicating with Cra. |
| `design/design-print-kits` | **Keep** → `design/design-print-kits` | Physical typography, safe margins, imposition, stock, and cut geometry justify a dedicated route. |
| `design/figma-implement-design` | **Retire** → route through `figma:figma-design-to-code` | Disabled local workflow. The provider has a maintained design-context prerequisite and a SwiftUI route. |
| `design/figma-inspect-design` | **Retire** → route through `figma:figma-use` and the relevant artifact skill | Disabled local setup and inspection guide. Current Figma skills own tool prerequisites and artifact-specific behavior. |
| `design/icon-chooser` | **Keep** → `design/icon-chooser` | Choose a meaningful icon from Font Awesome Pro Plus. Supply the SVG or PNG when the user needs the asset. |
| `documents/docx-process-documents` | **Retire** → route through `documents:documents` | The active provider already has local creation, editing, rendering, tracked changes, and visual QA. The older guide's `/tmp` examples also conflict with workspace rules. |
| `git/git-commit-conventionally` | **Keep** → `ship/git-commit-conventionally` | Preserves James's commit format and explicit boundaries around push and history rewrite. |
| `git/git-manage-worktrees` | **Keep** → `ship/worktrees/git-manage-worktrees` | Distinct branch, worktree, and desktop attachment mechanics. Verify its paths and rules against the current desktop contract. |
| `git/github-address-comments` | **Retire** → GitHub connector via `ship` | Already disabled. The connector exposes PR review comments. Preserve a short fetch → scoped edits → verify route, with explicit authority for any external reply. |
| `git/github-fix-ci` | **Fold** → `ship/SKILL.md` → `ship/references/github-ci.md` | Already disabled. Route “why did this PR fail CI?” to PR check and job-log triage. Use the GitHub connector first. Preserve the `gh` failure-extraction helper if it still adds coverage. |
| `impeccable` | **Fold overlapping work** → `impeccable:impeccable` via `$design` | The active standalone `skills/impeccable/SKILL.md` declares 4.13.2. The active curated plugin declares 4.13.8. They cover the same main frontend workflows, but the standalone guide also exposes `foundations`. Preserve access to that capability until its role is settled and check that the provider supports the frontend commands James uses before retiring the standalone entry. |
| `juice` | **Keep** → `design/juice` | `skills/juice/SKILL.md` is the active standalone entrypoint. `plugins/juice/skills/juice/SKILL.md` is a byte-identical packaging copy. The personal marketplace and Codex plugin config do not register that package. The configured `juice` MCP server supplies the standalone skill's tools. If the package is later enabled as the owner, migrate to its entrypoint at that point. |
| `media/see-whats-nearby` | **Keep** → `produce/capture/see-whats-nearby` | Distinct workbench camera integration. Keep the project-owned source link and fix its hard-coded old skill path and temporary directory convention before moving. |
| `media/sora-generate-video` | **Retire** | The Videos API and Sora 2 models shut down September 24, 2026. A video-understanding or editing skill serves a different request. |
| `media/speech-generate-audio` | **Keep** → `produce/audio/speech-generate-audio` | Useful narration and batch TTS workflow. Check current models and route output to the authorized task workspace. |
| `media/transcribe-audio` | **Keep** → `produce/audio/transcribe-audio` | Distinct saved-transcript, timestamps, and diarization workflow. Update hard-coded paths and output conventions. |
| `notifications/pushover-notify` | **Keep** → `operate/pushover-notify` | Real out-of-band transport still used by role guidance. Use the canonical skill-relative helper, then evaluate whether the legacy link is required. |
| `product/deanpeters/problem-framing-canvas` | **Keep** → `plan/product/deanpeters/problem-framing-canvas` | Guided problem exploration when actors, context, and causes are still unclear. |
| `product/deanpeters/problem-statement` | **Keep** → `plan/product/deanpeters/problem-statement` | Goes from available evidence to a concise statement. |
| `product/deanpeters/workshop-facilitation` | **Keep** → `plan/product/deanpeters/workshop-facilitation` | Group workshop pacing and facilitation are distinct from owner interviews. |
| `product/mattpocock/grill-me` | **Keep as a shortcut** → `plan/product/mattpocock/grill-me` | Its seven lines forward to `grilling`. An explicit alias gives James a useful command with one shared interview workflow. Test the existing handoff in Codex. If needed, use a tiny Codex-facing wrapper that reads the canonical `grilling` skill and preserves explicit-only invocation. |
| `product/mattpocock/grilling` | **Keep** → `plan/product/mattpocock/grilling` | A decision-tree interview when James asks to stress-test his thinking. Use the provider's scope and delegation only when available and authorized. |
| `product/phuryn/create-prd` | **Keep** → `plan/product/phuryn/create-prd` | Delivers a distinct requirements artifact with scope and release criteria. |
| `product/phuryn/prioritization-frameworks` | **Keep** → `plan/product/phuryn/prioritization-frameworks` | Useful for comparing candidate investments and choosing a decision model. |
| `product/phuryn/prioritize-assumptions` | **Keep** → `plan/product/phuryn/prioritize-assumptions` | Orders uncertainties by impact and risk and proposes experiments. |
| `rex` | **Keep** → `operate/rex` after confirming launcher behavior | The generated stub gets the guide directly from the installed CLI. The Rex app contains a CLI binary, although `rex` did not resolve on PATH in the audit shell. Confirm whether setup can target a nested path before moving the stub. |
| `security/security-map-ownership` | **Keep** → `build/security/security-map-ownership` | Scripts produce an ownership graph, bus factor, and sensitive-code coverage from Git history. |
| `security/security-model-threats` | **Keep** → `build/security/security-model-threats` | Repository-grounded trust boundaries and threat modeling are separate from implementation review. |
| `security/security-review-best-practices` | **Keep** → `build/security/security-review-best-practices` | Focused defensive review with language/framework references. Keep its explicit trigger and verify current guidance when applying it. |
| `shell/rm-guard-deletions` | **Keep** → `build/shell/rm-guard-deletions` | Distinct destructive-operation review. Align its approval wording with James's current policy. |
| `shell/shell-guard-commands` | **Fold** → `build/shell/references/command-composition.md` | Preserve failure visibility, quoting, and reviewable command composition. The shell route can load it when it materially affects execution. |
| `shell/shellcheck-lint-commands` | **Keep** → `build/shell/shellcheck-lint-commands` | Script-level linting and finding triage serve a distinct deliverable from composing a command safely. |
| `shell/valkey-manage-ephemeral-state` | **Incubate** → `incubator/valkey-manage-ephemeral-state` | Requalify for a concrete shared-state need, with one atomic acquire-and-expire operation, owner-aware release, and separate rules for retained project files. Test expiry without a live shared service first. |
| `shell/watchexec-rerun-on-changes` | **Keep** → `build/watchexec-rerun-on-changes` | Useful for repeated local edit/test loops with filters and debouncing. Long-running job monitoring remains an operating workflow. |
| `tooling-skill-router` | **Fold** → `build/SKILL.md` and `build/references/routing.md` | Preserve the substance of `$tooling-route-skills`. Send worktrees and commits to `ship`. Use `fd` for path discovery and `rg` for content. |
| `workflow/beads-guide` | **Keep** → `plan/tracking/beads-guide` after path migration | Mandatory personal policy with active readers and hooks. Keep the existing path callable until AGENTS pointers, hook registration, and setup-generated pointers work with the new home. |
| `workflow/beads-worktree-coordination` | **Keep** → `ship/worktrees/beads-worktree-coordination` | Concurrent writers, Beads claims and merge handoffs have their own invariants. Pair with the Git mechanics for the actual setup. |
| `workflow/design-route-skills` | **Fold** → `design/SKILL.md` | The current router's artifact-based selection becomes the domain entrypoint. Migrate the link to `routers/design-route-skills` and its callers together. |
| `workflow/linear-manage-tickets` | **Incubate** → `incubator/linear-manage-tickets` or an owning repo when a connected workflow needs it | This session offered a Linear install recommendation and no Linear connector tools. The local flow still assumes MCP installation, login, a legacy feature toggle, and restart. Qualify using the real connection. |
| `workflow/make-ready` | **Keep** → `plan/tracking/make-ready` | Explicit setup is separate from using a tracker. Move with the Beads guide and preserve its generated pointer and helper. |
| `workflow/product-route-skills` | **Fold** → `plan/SKILL.md` | The current product decision table becomes the planning entrypoint. Migrate the link to `routers/product-route-skills` and its callers together. |

## Where CI and rewrite guidance goes

| Request | Which skill handles it | What moves into that workflow |
| --- | --- | --- |
| “Find out why CI failed on this PR” | `$ship` → `ship/references/github-ci.md` | `github-fix-ci`'s PR check → failing job → relevant log → diagnosis sequence. If a fix is requested, stay in the same task and use `$build` for the code change and tests as needed. |
| “Convert this code pattern across the project” | `$build` → `build/rewrite/SKILL.md` → `build/rewrite/references/structural-fallback.md` when the AST route is unsuitable | Comby's pattern matching, match-only preview, and small-batch rewrite recipe. The rewrite router checks whether Comby is installed. AST-aware edits use `ast-grep-refactor` where supported. |
| “Replace this exact string everywhere it appears in these files” | `$build` → `build/rewrite/SKILL.md` → `build/rewrite/references/literal-replacement.md` | `sd`'s literal replacement procedure. Preview matching text and files, apply the replacement to the selected scope, and review the diff. An explicit request to use `sd` still chooses `sd`. |

## How the router works

Each primary `SKILL.md` has a narrowly scoped description, a few routes by requested deliverable, and a short optional catalog in `references/`. Its local skills ship their own instructions, dependencies, and assets. External capabilities appear as provider-qualified pointers in the catalog, with the applicable prerequisite and an honest fallback. This gives `$design` a view of the whole design library while letting Figma, Product Design, and other providers maintain their own instructions.

1. **Named specialist.** If the user names a skill or provider, start there. A direct `$icon-chooser` request bypasses the router.
2. **Named domain.** `$design` plus a task picks one primary workflow. `$design` plus “what can you do?” lists currently available capabilities by outcome. Listing a capability requires no provider action or asset generation.
3. **Implicit routing.** Use the parent when the outcome has plausible competing routes. A clearly matched specialist can be selected directly. Put the user's deliverable ahead of the tool they happen to mention.
4. **Availability.** Resolve a local child through its linked file and current catalog status. Resolve a provider by its exact name in the current session, then check necessary tools and access. Report a missing dependency if nothing available can accomplish the same deliverable.
5. **Composition.** Load another workflow for a real prerequisite or a second requested deliverable. A chosen Figma reference can need Figma context and SwiftUI guidance. A request to decide which onboarding problem to solve belongs with `$plan`, even if it contains the word “design.”

Start with both parent and specialist discovery enabled. A small table and short descriptions are sufficient for the pilot. If specialists later crowd the implicit catalog, test making a selected skill explicit-only through supported invocation policy while keeping its direct mention working. Nesting alone neither hides entries nor creates a namespace. [OpenAI skill discovery and invocation](https://learn.chatgpt.com/docs/build-skills)

### Proposed `design/SKILL.md`

~~~markdown
---
name: design
description: Route visual design work by the requested deliverable. Use to find design skills or choose among UX critique, frontend refinement, visual directions, design-to-code, icon selection, and print layout.
---

# Design

Start with the artifact and the change James wants. Follow a named skill or
provider directly. On a discovery request, list the applicable options from
[the design catalog](references/workflows.md) and identify what is available.
For a task, choose the first fitting route and load the selected workflow.

| Request | Route |
| --- | --- |
| Audit an existing journey or interaction | `product-design:audit` |
| Refine a frontend already in code | `impeccable:impeccable` |
| Explore visual directions before choosing one | `product-design:ideate`. Use Juice for a requested finished visual direction or when the active Juice workflow applies. |
| Edit a Figma design or implement a Figma node | Choose the specific Figma skill from the catalog and follow its prerequisites. |
| Implement from a selected screenshot or eligible live reference | `product-design:image-to-code` or `product-design:url-to-code`, according to the source. |
| Choose an icon for a button, screen, or document | [icon-chooser](icon-chooser/SKILL.md) |
| Lay out a physical kit of cards, checklists, or cut sheets | [design-print-kits](design-print-kits/SKILL.md) |
| Make an original raster, vector, or 3D design asset | Use the matching asset route in the catalog. |

Decisions about audience, scope, or success belong with [plan](../plan/SKILL.md).
Use [produce](../produce/SKILL.md) for document and media production.
When a named route is unavailable, explain what is missing and use an
available route if it can meet the same outcome.
~~~

The design catalog can add routes for native Figma creation, SwiftUI, original SVG/3D, raster image generation, and campaign production. Keep aliases and provider names in that catalog instead of copying provider skill folders into the personal tree. A real plugin can package the workflows later if they need marketplace distribution or shared connectors.

## Discovery test and migration order

The Desktop-bundled Codex app-server `0.177.1` returned 54 personal entries from the 55 files. Five were disabled when I applied the installed config's skill rules in an isolated runtime. That catalog still includes `grill-me`, which the supplied session's implicit skill list omits. Catalog registration and model-visible selection are separate checks.

The same app-server listed a synthetic parent, a child directly under it, and a child one grouping folder deeper. Disabling the parent by path left the children enabled. Two directory links to the same canonical skill yielded one catalog entry. A symlink to `SKILL.md` itself and hidden descendants were absent. A `SKILL.md` under a visible `references/` directory appeared as a separate skill, so ordinary references should use other filenames. Directory nesting alone left the fixture names unqualified. Upstream names such as `pm-execution:create-prd` already have provider namespaces.

This was a listing probe against the bundled binary, with a disposable repo scope and the actual installed user tree. It establishes file discovery and path rules. Interactive selection of the proposed router, explicit mentions in Desktop, and end-to-end use of provider routes remain pilot checks.

1. **Pilot Design in `incubator`.** Compare the current router with the proposed one on “what design workflows are available?”, “audit onboarding”, “improve the typography on this screen”, “implement this Figma node in SwiftUI”, “make a print-ready card kit”, and “choose a metric for onboarding”. Also test `$icon-chooser` directly, a backend-only request, and an unavailable Figma provider. Check which instructions load, which work is performed, and whether browsing uses IAB.
2. **Promote one domain and verify it in a fresh Desktop session.** Check parent plus children, direct mentions, a discovery-only request, and selected workflows with their actual tools. Updates must account for existing router names and links in README and AGENTS. Favor a short compatibility window for callers that still use the old names or paths. [OpenAI's skill evaluation examples](https://developers.openai.com/blog/eval-skills)
3. **Move provider links and disable rules deliberately.** Product tooling in `scripts/product_skills.py`, `scripts/doctor.py` and `tests/test_product_skills.py` assumes `skills/product/<provider>/<skill>`. Update it with the `plan` move and verify each upstream target and namespace against the pinned submodules. Check the five absolute `[[skills.config]]` rules and the `hatch-pet` and `pushover-notify` compatibility links before changing their targets. Canonical-path deduplication and path-based enablement are both relevant.
4. **Move Beads after the route works.** Inventory personal and repository AGENTS pointers, `make-ready`'s generated pointer, the global hook declaration and target, and any automation or scripts that refer to the skill by path. Verify tracker discovery, startup context, and helper execution from another project before retiring the original link. Keep one canonical implementation while callers migrate.

The audit and probe are complete. The live skill tree still uses the current layout.
