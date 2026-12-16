---
name: homelab-start
description: "Start or resume a foxes.mn homelab deployment, onboard a new project, or work out the order of operations across multiple services. Route a single known operation directly to its homelab specialist. Excludes local Mac apps and unrelated Docker projects."
---

# Homelab deployments

## Start in the right checkout

Use the active `imajes/docker.foxes.mn` checkout if it is the intended workspace. When starting in an application repository, keep application code there and look for the lab at `~/Projects/homelab/docker.foxes.mn`. In the candidate directory, verify `git remote get-url origin`, `AGENTS.md`, `justfile` and `deployment/catalog`. If the owner or working copy is ambiguous, resolve it before running recipes. Local Mac apps use Burrow and their own development workflow.

Read the lab’s `AGENTS.md`, `docs/WORKING_AGREEMENT.md` and current Bead. Run `bd where` and `bd prime` in the lab. Require the `docker_foxes_mn` tracker and claim edits. Read only relevant decisions and specialist guides.

## Choose the shortest path

- **Existing container.** Go straight to [homelab-release](../homelab-release/SKILL.md) for a start or restart. Skip onboarding.
- **New project.** Use [homelab-catalog](../homelab-catalog/SKILL.md) for ownership and placement, then [homelab-compose](../homelab-compose/SKILL.md) for the idle leaf. Bring in [homelab-environments](../homelab-environments/SKILL.md), [homelab-databases](../homelab-databases/SKILL.md), [homelab-network](../homelab-network/SKILL.md), [homelab-dns](../homelab-dns/SKILL.md) and [homelab-gatus](../homelab-gatus/SKILL.md) only where relevant. Follow “Add an application” in `docs/OPERATIONS.md`. Validate each changed revision once.
- **Release.** Use [homelab-release](../homelab-release/SKILL.md) and [homelab-verify](../homelab-verify/SKILL.md). A planning-only request ends at review. Ask James once for the execution plan, including any exact publication, elevated actions, interruptions and recovery. After approval execute covered steps, checking each result. Ask only about changes outside scope.
- **Retirement.** Use [homelab-archive](../homelab-archive/SKILL.md) or [homelab-worktrees](../homelab-worktrees/SKILL.md). Neither grants deletion or history-rewrite permission.
