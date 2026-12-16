---
name: homelab-archive
description: "Evaluate retirement, reactivation, references and recovery for a foxes.mn application or legacy deployment script. Excludes personal files, worktree removal and account deletion."
---

# Homelab archive

Use the active `imajes/docker.foxes.mn` checkout, or locate `~/Projects/homelab/docker.foxes.mn` when starting elsewhere. Confirm the owner with `git remote get-url origin` in that directory. Stop if the intended checkout or its guide is missing or ambiguous. Never run a lab recipe in an unrelated project.

Read that checkout’s `AGENTS.md`, `docs/WORKING_AGREEMENT.md` and `docs/workflows/archive.md`. Use the owning Bead and run recipes at the lab root. Substitute the requested ID and host in examples. A plan stops at read-only review. The plugin grants no host, account, publication, interruption, rollback or cleanup permissions.

Begin with `just archive-plan homer`. Check all references, owners, mounts, backup jobs, private inputs and trial or seasonal intent. Retain reversible provenance in Git and identify independent recovery dependencies. Queue possible removals separately. An archive decision grants no deletion, revocation, prune or service-stop authority.
