---
name: homelab-verify
description: "Verify a foxes.mn service after deployment, interrupted operation or incident. Use to compare intended and running revisions, client outcomes, recovery and rollback safety."
---

# Homelab verification

Use the active `imajes/docker.foxes.mn` checkout, or locate `~/Projects/homelab/docker.foxes.mn` when starting elsewhere. Confirm the owner with `git remote get-url origin` in that directory. Stop if the intended checkout or its guide is missing or ambiguous. Never run a lab recipe in an unrelated project.

Read the checkout’s `AGENTS.md`, `docs/WORKING_AGREEMENT.md` and `docs/workflows/verify.md`. Use the owning Bead. A planning-only request ends at read-only review. The plugin grants no permissions.

For an unchanged start or restart, verify health and one fresh client or worker result. Record the outcome and finish. For changed releases reuse the release preview. Use `just verify-plan sonarr epiphyte` with the actual target only for a standalone review. Check affected inputs, mounts, dependencies and client behavior. On failure pause dependants, check actual state and preserve writes. Use only safe recovery within the approved plan. Stop on failed recovery or an uncovered risk. Ask only about the new decision.
