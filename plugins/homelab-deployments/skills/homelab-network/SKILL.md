---
name: homelab-network
description: "Review Docker networks, subnets, access paths, discovery and client ports for foxes.mn. Use before changing connectivity or removing a host binding."
---

# Homelab networking

Use the active `imajes/docker.foxes.mn` checkout, or locate `~/Projects/homelab/docker.foxes.mn` when starting elsewhere. Confirm the owner with `git remote get-url origin` in that directory. Stop if the intended checkout or its guide is missing or ambiguous. Never run a lab recipe in an unrelated project.

Read that checkout’s `AGENTS.md`, `docs/WORKING_AGREEMENT.md` and `docs/workflows/network.md`. Use the owning Bead and run recipes at the lab root. Substitute the requested ID and host in examples. A plan stops at read-only review. The plugin grants no host, account, publication, interruption, rollback or cleanup permissions.

Begin with `just network-plan plex`. Trace each client, proxy, backend and dependency, including direct protocols, VLANs and host-specific devices. Require a working client path before dropping any port. Account for other users of shared networks. Keep reassignment and firewall changes separate from source review.
