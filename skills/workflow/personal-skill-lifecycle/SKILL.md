---
name: personal-skill-lifecycle
description: Place, qualify, promote or migrate James’s personal Codex skills. Use alongside skill-creator for a personal skill. Skip ordinary skill use, repository-only workflows and provider-managed plugin installations.
---

# Personal skill lifecycle

## Locate the owner

Inspect the installed catalog, existing names, repository instructions and source of truth before writing. Extend an existing workflow if it already owns the decision. Use a skill when the same procedure will help in more than one context. Keep a project-only skill in that repository’s `.agents/skills/`. Edit a managed plugin at its source after establishing scope, never in its cache.

For personal authoring, use `skill-creator` with an explicit output path under `~/.agents`. Initialize a new candidate with its bundled `scripts/init_skill.py NAME --path "$HOME/.agents/incubator"`. Keep new and unqualified candidates in the incubator. For an existing qualified skill preserve its location, invocation policy, metadata and unrelated files. Requalify significant changes before replacing the working version.

## Make the decision auditable

Keep a brief record on the owning issue. Per candidate, capture origin and license where relevant, owner, runtime and data dependencies, activation boundary, tests and release path. Verify the following against the real environment.

1. **Structure.** Run `skill-creator`’s `scripts/quick_validate.py` on the directory. Check names, paths, metadata, references, permissions and any editable source behind a symlink.
2. **Scope.** Give the description and a realistic positive request to a fresh reader where available. Confirm the useful action and its stopping point. Try a nearby request where it should stay out of the way. Check for collisions with installed skills. A forced invocation tests behavior, not automatic selection.
3. **Behavior.** Run the meaningful example and one adverse case with retained fixtures. Compare observable outcomes with the request. Exercise any scripts, safe defaults and failure paths. Avoid live side effects when a fixture can test the same decision.
4. **Provenance.** Establish who maintains the source, whether dependencies are available, and whether any bundled data or assets can be distributed to this destination. Leave unresolved candidates in the incubator with the exact gap.

## Promote deliberately

Choose the appropriate category under `~/.agents/skills/`. Check the destination for an existing directory or a dangling link. Move the qualified candidate once, or link to its maintained source if that source has an independent home. Keep one discoverable copy. Revalidate from the installation path and check actual discovery when a fresh catalog is available. Distinguish filesystem readiness from observed client activation.

Preserve `~/.codex/skills` and its real `.system` subtree. Never make the root a symlink or create new personal skills there. Use an individual compatibility link only for an explicit migration that needs one. If promotion fails, preserve both the candidate and existing work, report the failing check, and correct the installation without discarding history.
