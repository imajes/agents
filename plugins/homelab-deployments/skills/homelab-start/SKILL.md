---
name: homelab-start
description: "Start or resume a foxes.mn homelab deployment, onboard a new project, or work out the order of operations across multiple services. Route a single known operation directly to its homelab specialist. Excludes local Mac apps and unrelated Docker projects."
---

# Homelab deployments

## Start in the right checkout

Use the active `imajes/docker.foxes.mn` checkout if it is the intended workspace. When starting in an application repository, keep application code there and look for the lab at `~/Projects/homelab/docker.foxes.mn`. In the candidate directory, verify `git remote get-url origin`, `AGENTS.md`, `justfile` and `deployment/catalog`. If the owner or working copy is ambiguous, resolve it before running recipes. Local Mac apps use Burrow and their own development workflow.

Read the lab’s `AGENTS.md`, `docs/WORKING_AGREEMENT.md`, `docs/REMAINING.md` and current decision entries in `docs/PENDING_DECISIONS.md`. Run `bd where` and `bd prime` there. Require the `docker_foxes_mn` tracker. Find the existing work and its latest evidence. Claim it before editing. Keep separate trackers and changes in their owning repositories.

## Pick the next operation

Identify whether James wants an answer, a plan, source preparation or a live action. For a narrow task read only its applicable specialist and guide. For a new service follow the sequence below. The same steps are available in the lab’s `docs/OPERATIONS.md` under “Add an application” and “Repository skills”.

1. **Resolve ownership.** Use [homelab-catalog](../homelab-catalog/SKILL.md). Run `just inventory` and inspect the selected record if one exists. Resolve the application ID, scope, group, host, audience, data and independent project. An unknown deployment target stays unassigned.
2. **Prepare the source.** Use [homelab-compose](../homelab-compose/SKILL.md) for the single leaf, catalog and recovery notes. Start a trial idle, outside update groups. Use [homelab-environments](../homelab-environments/SKILL.md) for field ownership and [homelab-databases](../homelab-databases/SKILL.md) for state, grants and tested recovery where applicable. Keep external configuration in Git and persistent app state under its own server directory.
3. **Account for every client path.** Use [homelab-network](../homelab-network/SKILL.md), [homelab-dns](../homelab-dns/SKILL.md) and [homelab-gatus](../homelab-gatus/SKILL.md). Cover DNS, Caddy, health, start-page links and group alignment. Document any genuine exceptions without exposing a private backend.
4. **Test the proposed release.** For authorized local edits run `just generate` and review its diff. Run `just check-stack` with the service ID, then `just check`, `just test` and `just readiness` with the service ID. Distinguish verified source, observed live behavior and missing evidence. For planning only, leave files and providers untouched.
5. **Respect the decision boundary.** Use [homelab-release](../homelab-release/SKILL.md) for publication, sync and targeted Komodo operations. Verify the exact source revision, remote and destination before seeking push approval. Never pull or edit a deployed checkout to release an app. Send James the one-page brief with state, persistence, impact, proposed steps, checks and rollback before each interruption. Wait for explicit authorization. A prior window, readiness pass or a prepared Stack cannot authorize a deployment.
6. **Verify from the client.** Use [homelab-verify](../homelab-verify/SKILL.md). Confirm actual health and a fresh user or worker outcome. Record what changed, what failed, recovery and the next decision in the service brief, status sheet and Bead. Keep incomplete work visible. Stop on drift, unrelated changes, missing authority or an unsafe return.

For retirement use [homelab-archive](../homelab-archive/SKILL.md). For linked checkout disposition use [homelab-worktrees](../homelab-worktrees/SKILL.md). Neither operation grants deletion or history-rewrite permission. Give James the shortest supported answer first and link the evidence.
