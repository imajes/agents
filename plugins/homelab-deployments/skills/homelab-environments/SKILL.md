---
name: homelab-environments
description: "Plan or verify a foxes.mn service's 1Password Environment, consuming host, field names, generation, transition or retirement. Route mailbox and unrelated credentials elsewhere."
---

# Homelab 1Password

Use the active `imajes/docker.foxes.mn` checkout, or locate `~/Projects/homelab/docker.foxes.mn` when starting elsewhere. Confirm the owner with `git remote get-url origin` in that directory. Stop if the intended checkout or its guide is missing or ambiguous. Never run a lab recipe in an unrelated project.

Read that checkout’s `AGENTS.md`, `docs/WORKING_AGREEMENT.md` and `docs/workflows/environments.md`. Use the owning Bead and run recipes at the lab root. Substitute the requested ID and host in examples. A plan stops at read-only review. The plugin grants no host, account, publication, interruption, rollback or cleanup permissions.

Begin with `just env-plan tracearr`. Keep service-first dotted names with the consumer host and a final generation. Preserve the database major in its instance name. A legacy name cannot prove live delivery. Separate provider reads, creation, delivery and rotation. Use the 1Password Environments skill only in the authorized scope. Never disclose values. Verify one active binding and a recoverable predecessor before retirement.
