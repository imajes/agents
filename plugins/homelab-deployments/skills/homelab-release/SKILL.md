---
name: homelab-release
description: "Start or restart a named foxes.mn container in Komodo, or prepare and execute an approved lab release, sync or handoff. Excludes local Mac containers."
---

# Homelab Komodo release

Use the active `imajes/docker.foxes.mn` checkout, or locate `~/Projects/homelab/docker.foxes.mn` when starting elsewhere. Confirm the owner with `git remote get-url origin` in that directory. Stop if the intended checkout or its guide is missing or ambiguous. Never run a lab recipe in an unrelated project.

Read the checkout’s `AGENTS.md`, `docs/WORKING_AGREEMENT.md` and `docs/workflows/release.md`. Use the owning Bead. A planning-only request ends at read-only review. The plugin grants no permissions.

**Existing container.** On a direct start request check the target, stopped state, holds and startup effects. Leave a running container alone. For an unchanged safe start use Komodo Start and verify health plus one fresh result. For a restart include the interruption in the plan. Skip release recipes, pulls and backup copies for ordinary starts and restarts.

**New or changed release.** Run `just release-plan sonarr epiphyte` once with the actual ID and host. Reuse its verification and rollback sections. Ask James once for the execution plan. Bundle each exact push, privileged operation, affected service, impact, check and any conditional recovery. Execute covered steps without repeated prompts. Verify the published pin, scoped sync and each result. Stop on a hold, unrelated diff, failed prerequisite or changed risk. Ask only for uncovered scope.
