---
name: homelab-catalog
description: "Identify a foxes.mn application, catalog owner, runtime placement, trial or update group. Use for service inventory and intended versus observed status."
---

# Homelab service catalog

Use the active `imajes/docker.foxes.mn` checkout, or locate `~/Projects/homelab/docker.foxes.mn` when starting elsewhere. Confirm the owner with `git remote get-url origin` in that directory. Stop if the intended checkout or its guide is missing or ambiguous. Never run a lab recipe in an unrelated project.

Read that checkout’s `AGENTS.md`, `docs/WORKING_AGREEMENT.md` and `docs/workflows/catalog.md`. Use the owning Bead and run recipes at the lab root. Substitute the requested ID and host in examples. A plan stops at read-only review. The plugin grants no host, account, publication, interruption, rollback or cleanup permissions.

Begin with `just show seerr`. Match the ID, intended lifecycle, target, Compose project, Komodo registration and last observed state. If an alias is ambiguous, resolve it before proposing an edit. Report mismatches and their evidence dates. An idle registration never establishes that a service runs.
