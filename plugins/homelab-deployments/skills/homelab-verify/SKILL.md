---
name: homelab-verify
description: "Verify a foxes.mn service after deployment, interrupted operation or incident. Use to compare intended and running revisions, client outcomes, recovery and rollback safety."
---

# Homelab verification

Use the active `imajes/docker.foxes.mn` checkout, or locate `~/Projects/homelab/docker.foxes.mn` when starting elsewhere. Confirm the owner with `git remote get-url origin` in that directory. Stop if the intended checkout or its guide is missing or ambiguous. Never run a lab recipe in an unrelated project.

Read that checkout’s `AGENTS.md`, `docs/WORKING_AGREEMENT.md` and `docs/workflows/verify.md`. Use the owning Bead and run recipes at the lab root. Substitute the requested ID and host in examples. A plan stops at read-only review. The plugin grants no host, account, publication, interruption, rollback or cleanup permissions.

Begin with `just verify-plan plex seveneves`. Check actual state before retrying. Compare identity, image, revision, log routing, storage, peers and dependencies with the last evidence. Require a fresh Gatus result and an application or client outcome. Preserve new writes. A disruptive retry or rollback needs its own approval. Record partial failure and the next safe action immediately.
