---
name: homelab-compose
description: "Scaffold or review a foxes.mn Compose application, include, overlay or host profile. Use for the lab manifest and health probe. Excludes ordinary application builds and desktop previews."
---

# Homelab Compose

Use the active `imajes/docker.foxes.mn` checkout, or locate `~/Projects/homelab/docker.foxes.mn` when starting elsewhere. Confirm the owner with `git remote get-url origin` in that directory. Stop if the intended checkout or its guide is missing or ambiguous. Never run a lab recipe in an unrelated project.

Read that checkout’s `AGENTS.md`, `docs/WORKING_AGREEMENT.md` and `docs/workflows/compose.md`. Use the owning Bead and run recipes at the lab root. Substitute the requested ID and host in examples. A plan stops at read-only review. The plugin grants no host, account, publication, interruption, rollback or cleanup permissions.

Begin with `just new media/requests/example`. The scaffold is a preview. For a new placement start idle with empty update sets. Keep the lab manifest here and application builds at their source. Plan explicit names, image policy, group labels, private fields, storage, health, logging and routes. Compare every effective host and profile, including image-declared volumes. Leave unapproved services idle.
