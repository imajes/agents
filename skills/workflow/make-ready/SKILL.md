---
name: make-ready
description: Use when James asks to “make ready” a project folder or set it up for Git and Beads, including a subproject in a clearing-house, an existing repository, or a new independent root. For ordinary issue work or questions about readiness, use the global beads-guide.
---

# Make ready

Use the personal [Beads guide](../beads-guide/SKILL.md) for the tracking contract. Work from the exact folder James named. Resolve both the Git and Beads owners before making changes. An uncommitted subproject can have its own project key and epic inside its parent’s tracker.

1. Inspect `AGENTS.md`, local Git status, configured remotes and relevant hooks. Run the installed helper with the target folder. The default mode previews the setup. It requires Python 3, Git and bd. Use the installed runtime and actual agent identity.
2. For an existing shared tracker, reuse it. When a collector is inside an unrelated ancestor Git checkout, use `--new-root` only for an intentionally independent Git project. For a shared project without a tracker, initialize at its chosen owning root. Repair an invalid existing marker, schema or redirect before continuing.
3. Run the helper with `--apply` for the requested setup. On a fresh tracker bd 1.3.4 makes its own local Git setup commit. Include that local commit in the setup record. The helper excludes generated agent boilerplate and repo-local lifecycle/Git hook installation. If an origin exists, identify it and obtain James’s permission for the remote-history check before passing `--allow-remote-check`. If existing remote Beads history is reported, recover/adopt it under its own authorization. Keep local changes from unrelated work out of setup commits.
4. If the helper reports legacy instructions, inspect them and replace only verified boilerplate with the pointer below. Preserve project boundaries, operational requirements and approval rules. Leave an inherited pointer alone. Check existing Codex hook registrations against the global-hook migration plan before removing any.
5. Create or reuse the owning project epic. Record this setup as an issue under it when setup is the work, or log it on the issue that required setup. Apply the guide’s metadata and lifecycle fields. Record additional tool or decision events when they add information to the issue history. A repeat on an already prepared folder verifies the existing setup. Keep a single setup record for the same work.
6. Verify `bd where --json`, a real issue query, the epic/issue parent link, compact instructions and Git status. The helper enables interaction capture on new trackers, preserves existing settings and checks that Git ignores the runtime gate lock. After the final Beads write, commit the setup changes and any existing interaction log in their owning checkouts. Verify the log is tracked and clean. Report the owning repo and database, project reference, generated files and local setup commits. Follow the Beads guide for exact approval before a push or history rewrite.

```zsh
export BEADS_ACTOR=Codex
python3 ~/.agents/skills/workflow/make-ready/scripts/prepare.py /absolute/project
python3 ~/.agents/skills/workflow/make-ready/scripts/prepare.py /absolute/project --apply
```

The generated repository instruction is one line.

> Use Beads for all project work. Follow the user-wide beads-guide skill at `~/.agents/skills/workflow/beads-guide/SKILL.md`.
