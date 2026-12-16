---
name: homelab-release
description: "Prepare or operate a reviewed foxes.mn Komodo Stack, update group, publish request, restart or service handoff. Use for a shutdown brief and sync review. Never infer permission to act from discovery."
---

# Homelab Komodo release

Use the active `imajes/docker.foxes.mn` checkout, or locate `~/Projects/homelab/docker.foxes.mn` when starting elsewhere. Confirm the owner with `git remote get-url origin` in that directory. Stop if the intended checkout or its guide is missing or ambiguous. Never run a lab recipe in an unrelated project.

Read that checkout’s `AGENTS.md`, `docs/WORKING_AGREEMENT.md` and `docs/workflows/release.md`. Use the owning Bead and run recipes at the lab root. Substitute the requested ID and host in examples. A plan stops at read-only review. The plugin grants no host, account, publication, interruption, rollback or cleanup permissions.

Begin with `just release-plan plex seveneves`. Identify the exact action and target. Before publication verify the SHA, remote, destination, watched diff, image, prior inputs and fallback. Keep polling on and automatic deployments off. Stop at any hold, failed acquisition, missing backup, unrelated sync or expired approval. Send the one-page brief and wait for James before disruption. Use Komodo and verify every affected member.
