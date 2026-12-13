---
name: ship
description: Choose the next workflow for shipping a change. Use to prepare or verify a deployment, assess release readiness, or find the relevant commit, worktree, or PR-check workflow.
---

# Ship

Route by the result James asks for. An explicit skill or provider choice takes precedence. If James asks what Ship can do, list the routes below without performing a release action.

| Request | Route |
| --- | --- |
| Prepare, assess, or verify a rollout, including a homelab deployment | Read [Deploy Checklist](deploy-checklist/SKILL.md). Use the owning repository's deployment runbook for execution. |
| Create a conventional commit | Use `$git-commit-conventionally`. |
| Set up or coordinate a worktree | Use `$git-manage-worktrees`. For shared Beads worktrees, start with `$beads-worktree-coordination`. |
| Explain a failing GitHub PR check | Use the available GitHub diagnostics tools. Use the deploy checklist only if the user is assessing a release or rollout. |

A broad “ship this” request identifies a goal. Resolve the requested action and scope from the conversation and repository before treating it as authority for a push, deployment, or external reply.
