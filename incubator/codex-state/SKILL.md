---
name: codex-state
description: Back up or compare Codex Desktop global SQLite state, including persisted preferences, thread permissions, project links, prompt history and unsent drafts. Skip config.toml edits, session transcript searches and general SQLite work.
---

# Codex Desktop state

Set `skill` to this skill directory and `workspace` to the private thread workspace. Run [state.py](scripts/state.py) with Python 3.10+ and its standard SQLite module. Use the hidden `~/.codex/.codex-global-state.sqlite` for live state. Treat the old JSON and the symlink as separate compatibility paths. Keep the source, Git index and app untouched.

For a private capture, choose a fresh directory under the thread workspace and run `python3 -B "$skill/scripts/state.py" capture "$source" "$new_directory"`. The parent must exist. A successful run publishes a native `state.sqlite` and scoped `state.json`. Keep both private. Never print raw rows, prompts, titles, credentials or diffs to logs or a model. On failure preserve prior captures, treat pending files as incomplete, and investigate the storage or JSON incompatibility before continuing.

The native backup includes all committed settings at the read transaction, including WAL pages. For recovery, open a copy in a fresh isolated directory, run SQLite integrity checks and verify the intended records there. A capture cannot recover keystrokes never persisted or later edits. Get separate approval for live restoration, scheduling, Git tracking changes or publishing.

## Default review

Run `python3 -B "$skill/scripts/state.py" summary "$before" "$after"` on two SQLite files, two scoped exports, or one of each. Report the counts and warnings. An empty successful result means the projected settings match. Check the exit status before interpreting silence. Counts describe scope/key rows, with nested entry counts for changed collections. A missing history store is a change worth investigating. Retain earlier generations.

Use this local comparison independently of the legacy JSON autocommit helper. That helper rewrites inputs even on dry runs and gives a model access to raw snapshots. Never invoke it for private state review. The new helper does no staging, committing or network I/O.

## Retention

The native database is the recovery copy. The JSON groups fields by scope and key, keeps order within arrays, and contains full private prompts, draft documents, identity and project links. [policy.py](scripts/policy.py) lists credential fields replaced by SHA-256 markers. Those markers disclose equality and can be guessed for low-entropy secrets. Unknown fields and free text can also contain sensitive information. Keep JSON out of Git and automated summaries pending an explicit privacy decision.

Omit only a recognized owner-scoped `chatgpt-search-results-v2` from the text. On a changed shape or successor, retain it and warn. Inspect structure privately before extending the rule. Preserve new fields by default. A malformed row, duplicate JSON key or unexpected database schema stops publication.

## Git comparison

The `textconv` subcommand takes one SQLite path. Git appends that filename automatically. Use per-command overrides with only the target path. First verify `git -C "$HOME/.codex" check-attr diff -- .codex-global-state.sqlite` reports `sqlite3`. If another driver owns the path, adapt the override to that driver. Avoid running a raw dump. Keep Git temporary blobs under the private thread workspace.

```zsh
driver="python3 -B \"$skill/scripts/state.py\" textconv --"
TMPDIR="$workspace" git -C "$HOME/.codex" -c diff.sqlite3.cachetextconv=false -c "diff.sqlite3.textconv=$driver" diff --no-ext-diff --textconv -U0 "$before" "$after" -- .codex-global-state.sqlite
```

Omit `"$after"` for the working tree. Git can miss changes confined to WAL pages, so use direct capture for live recovery. The view uses selected labels, permission counts, limited preference values and fingerprints for private or unknown data. It changes display only. A historical Git blob can only represent pages Git stored.
