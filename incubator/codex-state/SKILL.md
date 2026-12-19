---
name: codex-state
description: Back up, verify or compare Codex Desktop SQLite settings, runtime thread state and the Desktop service catalog. Cover preferences, permissions, project links, prompt history and unsent drafts. Skip config.toml edits, session transcript searches and general SQLite work.
---

# Codex Desktop state

Set `skill` to this skill directory and `workspace` to the private thread workspace. Run [state.py](scripts/state.py) with Python 3.10+ and its standard SQLite module. Use the hidden `~/.codex/.codex-global-state.sqlite` for live state. Treat the old JSON and the symlink as separate compatibility paths. Keep the source, Git index and app untouched.

For a private capture, choose a fresh directory under the thread workspace and run `python3 -B "$skill/scripts/state.py" capture "$source" "$new_directory"`. The parent must exist. A successful run publishes a native `state.sqlite`, its `state.sqlite.schema.sql` and scoped `state.json`. Keep the directory private. Never print raw rows, prompts, titles, credentials or diffs to logs or a model. On failure preserve prior captures, treat pending files as incomplete, and investigate the storage or JSON incompatibility before continuing.

The native backup includes all committed settings at the read transaction, including WAL pages. For recovery, open a copy in a fresh isolated directory, run SQLite integrity checks and verify the intended records there. A capture cannot recover keystrokes never persisted or later edits. Get separate approval for live restoration, scheduling, Git tracking changes or publishing.

## Complete private generations

For an atomic snapshot use `python3 -B "$skill/scripts/state.py" bundle "$HOME/.codex" "$workspace"`. Use a private existing parent outside the operational home and excluded from Git. The command returns a unique directory name after a single rename publishes all verified backups, their schema sidecars, scoped Desktop JSON and a checksum manifest. Preserve previous generations. Skip hidden `.pending-*` directories even if they contain a manifest. No automatic retention or pruning is configured.

This installation uses `.codex-global-state.sqlite`, `db/state_5.sqlite` and `db/codex.db`. Desktop may recreate `sqlite/codex.db`. If both service files exist separately, capture both, report the split and use the manifest’s source mapping to distinguish `service.sqlite` from `service_sqlite.sqlite`. With only the original location present, `service.sqlite` still captures it. Version 1 generations always used the original location. Compare by source path and preserve both catalogs until reconciled. Check the configured SQLite home and current version before reusing this inventory on another installation. Leave the old root-level copies, merge trees, archives and additional runtime stores alone. The read transactions start in sequence before copying. The manifest records the UTC window for each read. Cross-database changes can fall between those windows.

Run `python3 -B "$skill/scripts/state.py" verify "$generation"` before using a generation. Keep the directory name and files intact. A successful check is silent. Checksums detect damage but anyone who can rewrite the manifest can replace them. Restore from a separate copy. Use `python3 -B "$skill/scripts/state.py" compare "$older" "$newer"` to verify both, summarize settings, flag schema changes and count changed runtime and service tables. These counts include edits with unchanged row totals. Treat the manifest and all native files as private.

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

## Operational schema history

The `~/.codex` checkout maintains the twelve explicit stores in `bin/codex_schemas.py`. Keep its standalone `bin/schema_sql.py` aligned with this skill’s [schema generator](scripts/schema_sql.py). The pre-commit hook reads staged bytes for tracked databases and current committed SQLite views for ignored stores. It adds only schema declarations and version pragmas. A second check rejects stale schemas even with `--no-verify`. If a partial commit encounters drift, review staging and use a regular commit for the schema update. Never broaden an existing partial commit without reviewing the index.

From `~/.codex`, use `/opt/homebrew/bin/python3 -B bin/codex_schemas.py check` to verify the index or `live` to compare it with the running stores. The latter also runs after `bin/codex-gui` requests a launch. A direct app launch skips that check and a migration may finish later. The local hooks apply to Git commits made with the configured hooks enabled. Keep backup directories, row exports and any proposed Git snapshot receipt outside this schema-only workflow until James reviews the tracking policy.
