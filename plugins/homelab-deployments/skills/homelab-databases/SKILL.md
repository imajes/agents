---
name: homelab-databases
description: "Plan a database, client grant, backup, restore or engine handoff for the foxes.mn homelab. Use for shared database placement and dedicated-engine exceptions."
---

# Homelab databases

Use the active `imajes/docker.foxes.mn` checkout, or locate `~/Projects/homelab/docker.foxes.mn` when starting elsewhere. Confirm the owner with `git remote get-url origin` in that directory. Stop if the intended checkout or its guide is missing or ambiguous. Never run a lab recipe in an unrelated project.

Read that checkout’s `AGENTS.md`, `docs/WORKING_AGREEMENT.md` and `docs/workflows/databases.md`. Use the owning Bead and run recipes at the lab root. Substitute the requested ID and host in examples. A plan stops at read-only review. The plugin grants no host, account, publication, interruption, rollback or cleanup permissions.

Begin with `just db-plan tracearr`. Prefer an existing shared engine on the approved host. Check version and extension compatibility, access, client grants, backup scope and tested restore before changing ownership. Isolate administrative inputs and keep data under the owner. A Compose change does not authorize a data migration or client outage.
