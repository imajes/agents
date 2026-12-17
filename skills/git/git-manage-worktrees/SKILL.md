---
name: git-manage-worktrees
description: Standardize Git worktree operations for parallel coding tasks. Use when
  creating, managing, or cleaning up worktrees, especially in multi-agent workflows.
  Prefer the runtime’s managed worktree path or a repo-local `.worktrees/`. Ensure the latter is listed
  in repository `.gitignore` when that directory exists, and run all Git commands
  as `git -C REPO_PATH ...`.
---

# Git Worktree Guardrails

## Overview
Use this skill to run parallel work safely with Git worktrees while keeping traceability and avoiding sandbox/path issues.

## Beads Coordination Boundary
If `bd where` resolves or the task mentions Beads, issue claims, dependencies, Dolt sync, agent handoffs, or merge slots, also load `$beads-worktree-coordination`. This skill owns physical Git worktree mechanics; the Beads skill owns durable task state, path ownership, writer concurrency, synchronization, handoff, and integration serialization.

## Required Rules
1. Use a task branch. Respect the runtime’s managed worktree location. Otherwise use `<repo>/.worktrees/`. The examples below use the repository-local layout.
2. Do not create worktrees in `/tmp` or `/private/tmp`.
3. Use `git -C <repo>` command style for all Git operations.
4. When `<repo>/.worktrees/` exists, ensure `.gitignore` contains `.worktrees/`.
5. Keep one work effort per worktree branch.

## Quick Start
```zsh
# 1) Ensure local worktree root
mkdir -p <repo>/.worktrees

# 2) Ensure ignore rule exists once the folder exists
if [ -d <repo>/.worktrees ] && ! rg -n '^\\.worktrees/$' <repo>/.gitignore >/dev/null; then
  printf '\n.worktrees/\n' >> <repo>/.gitignore
fi

# 3) Create worktree from base branch
git -C <repo> worktree add -b <branch-name> <repo>/.worktrees/<worktree-name> <base-branch>

# 4) List active worktrees
git -C <repo> worktree list
```

## Workflow
1. Determine repo root and base branch (`main` unless specified).
2. Use the managed location if specified. Otherwise create `<repo>/.worktrees/`.
3. For repo-local worktrees only, add `.worktrees/` to `.gitignore` if missing.
4. Create one branch and one worktree per independent effort.
5. Execute edits/tests inside each worktree path.
6. Follow the merge decision in `~/.codex/AGENTS.md` before integration.
7. Keep worktrees until cleanup is explicitly approved.

## Naming Conventions
- Branch: `<topic>-<scope>` (short and explicit).
- Worktree folder: same as branch or task id.
- Example:
  - Branch: `fix-nav-a11y`
  - Worktree: `<repo>/.worktrees/fix-nav-a11y`

## Approved cleanup
```zsh
# Remove a finished worktree
git -C <repo> worktree remove <repo>/.worktrees/<worktree-name>

# Prune stale metadata only if that step was included
git -C <repo> worktree prune
```

## Guardrails
- Verify integration and check for local files before cleanup. Follow the **Git and decisions** section of `~/.codex/AGENTS.md` for explicit destructive approval before removal or pruning.
- Do not run destructive Git commands by default.
- If branch/worktree creation fails, diagnose ref/path conflicts before retrying.
- If `.gitignore` is missing, create it before appending `.worktrees/`.
