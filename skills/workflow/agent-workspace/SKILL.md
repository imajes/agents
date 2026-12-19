---
name: agent-workspace
description: Resolve or create James’s per-thread directory for scratch files, evidence, previews and handoffs. Use when a task needs working files or a prior run must be recovered. Skip source-only edits and tasks with no working files.
---

# Retained working files

Pick the owner by the deliverable. Use an absolute project or worktree root for project work. For several owners, run the helper separately for each. Use projectless mode only when no project owns the work. A missing permission does not change ownership.

The bundled Python 3.10+ helper prints the path without creating it. Use the current thread ID from the runtime, or pass a verified UUID with `--thread`. Use a short, stable, non-sensitive name. Append `--create` to initialize a directory once the owner is known.

```zsh
skill_dir="$HOME/.agents/skills/workflow/agent-workspace"
python3 "$skill_dir/scripts/workspace.py" --root "$project_root" --name "Invoice import" --create
python3 "$skill_dir/scripts/workspace.py" --projectless --name "Reading list" --create
```

- Projects use `<root>/.workspaces/<last-eight-hex>--<slug>/`. Projectless work uses `~/Projects/halfway-house/Codex/<full-thread-id>--<slug>/`. The first name sticks across title changes. Omit the name to look up a previous run.
- A private marker binds a new directory to its full ID. If an older directory lacks one, verify its owner against a recorded path or session before adopting it with `--create --adopt`. For duplicate matches, links or collisions, inspect ownership and stop before mixing runs. The helper never deletes or moves files.
- Keep previews, logs, test data and staging files there from creation. Point controllable output directories there. Preserve evidence without collecting credentials or whole transcripts. Link useful artifacts from the owning issue. Deliver source and final files in their intended destinations.
- Confirm exclusion in Git using `git -C "$project_root" check-ignore -v -- .workspaces/example/checkpoint`. Check for tracked working files separately. Keep scratch paths out of staging even if ignores are missing. Fix access at the intended path. Never switch to a temporary directory or a cache. Retain contents until James requests removal.
