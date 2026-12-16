---
name: homelab-worktrees
description: "Inventory, reconcile or retire Docker lab Git worktrees and preserve unpublished changes. Use for docker.foxes.mn checkout cleanup. Excludes ordinary feature branches in unrelated projects."
---

# Homelab worktrees

Use the active `imajes/docker.foxes.mn` checkout, or locate `~/Projects/homelab/docker.foxes.mn` when starting elsewhere. Confirm the owner with `git remote get-url origin` in that directory. Stop if the intended checkout or its guide is missing or ambiguous. Never run a lab recipe in an unrelated project.

Read that checkout’s `AGENTS.md`, `docs/WORKING_AGREEMENT.md` and `docs/workflows/worktrees.md`. Use the owning Bead and run recipes at the lab root. Substitute the requested ID and host in examples. A plan stops at read-only review. The plugin grants no host, account, publication, interruption, rollback or cleanup permissions.

Begin with `just worktrees`. Match every checkout to its repository, branch, Bead and active owner. Check ancestry, patch equivalence, untracked and ignored work, nested repositories, stashes, locks and shared trackers. Establish independent recovery and exact approval before removing a checkout. Never infer authority to delete branches or rewrite history.
