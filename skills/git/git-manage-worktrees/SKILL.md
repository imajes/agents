---
name: git-manage-worktrees
description: Create, inspect or retire linked Git worktrees in James’s repositories. Use for physical worktree operations, including concurrent branches, repository-local paths and safe cleanup.
---

# Manage Git worktrees

Use [`$git-conventions`](../git-conventions/SKILL.md) for branch selection, publication and integration. Use [`$beads-worktree-coordination`](../../workflow/beads-worktree-coordination/SKILL.md) for shared ownership and overlapping work.

## Create

1. Check the intended repository, base and existing worktrees. Preserve pending work. If the branch already has a worktree, identify its owner before proceeding.
2. Create worktrees under `<repo>/.worktrees/`. Ensure `.worktrees/` is covered by the repository’s `.gitignore` before populating it. Do not change a global app preference or create a second working copy to compensate for a path mismatch.
3. Use one named branch per independent effort. Match the worktree folder to the task. Record its exact path, branch and base in the Bead.

From the verified repository root, with `task` set to the task slug and `base` to the intended start point, run the following commands.

```zsh
git worktree list
git worktree add -b "codex/$task" ".worktrees/$task" "$base"
git -C ".worktrees/$task" status --short --branch
```

Confirm the new root and branch before editing, particularly for a submodule with a shared `core.worktree` setting. If Git reports the wrong root, verify the linked Git directory and explicitly target the intended worktree for the operation. Do not change shared Git configuration to repair one task.

## Retire

- Check integration, unique history, stashes, ignored files and untracked work. Identify what still needs to be retained.
- Present the exact targets and possible loss. Wait for explicit approval of the listed cleanup steps.
- Remove only the approved clean working tree with `git worktree remove ".worktrees/$task"`. Branch deletion and pruning stale metadata are separate actions. Verify the result with `git worktree list`.
