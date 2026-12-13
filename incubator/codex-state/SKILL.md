---
name: codex-state
description: Back up or compare Codex Desktop global SQLite state, including persisted preferences, project links, prompt history and unsent drafts. Skip config.toml edits, session transcript searches and general SQLite work.
---

# Codex Desktop state

Run [state.py](scripts/state.py) with Python 3.10+ and its standard SQLite module. Use the hidden `~/.codex/.codex-global-state.sqlite` for live state. Treat the old JSON and the symlink as separate compatibility paths. Keep the source, Git index and app untouched.

For a private capture, choose a fresh directory under the thread workspace and run `python3 -B "$skill/scripts/state.py" capture "$source" "$new_directory"`. The parent must exist. A successful run publishes a native `state.sqlite` and scoped `state.json`. Keep both private. Never print raw rows, prompts, titles, credentials or diffs to logs or a model. On failure preserve prior captures, treat pending files as incomplete, and investigate the storage or JSON incompatibility before continuing.

The native backup includes all committed settings at the read transaction, including WAL pages. For recovery, open a copy in a fresh isolated directory, run SQLite integrity checks and verify the intended records there. A capture cannot recover keystrokes never persisted or later edits. Get separate approval for live restoration, scheduling, Git tracking changes or publishing.

## Retention

The native database is the recovery copy. The JSON groups fields by scope and key, keeps order within arrays, and contains full private prompts, draft documents, identity and project links. [policy.py](scripts/policy.py) lists credential fields replaced by SHA-256 markers. Those markers disclose equality and can be guessed for low-entropy secrets. Unknown fields and free text can also contain sensitive information. Keep JSON out of Git and automated summaries pending an explicit privacy decision.

Omit only a recognized owner-scoped `chatgpt-search-results-v2` from the text. On a changed shape or successor, retain it and warn. Inspect structure privately before extending the rule. Preserve new fields by default. A malformed row, duplicate JSON key or unexpected database schema stops publication.
