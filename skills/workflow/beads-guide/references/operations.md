# CLI recipes and metadata

## Open a named issue

In the owning workspace, obtain the prefix from `bd where --json`. Confirm the project and path with the epic even when the working directory is uncommitted. Prefer a repo-relative project path, or a stable absolute project directory when the tracker serves other trees. Look up old and new references across closed records as well. The example uses database prefix `b`, project `print`, epic `print-fit`, issue `print-fit-lid` and separate metadata JSON files prepared with the fields below.

```zsh
export BEADS_ACTOR=Codex
bd create 'Fit the Cell Deck enclosure' --type epic --id b-print-fit \
  --body-file epic.md --metadata @epic.json
bd create 'Give the lid clearance on both rails' --type bug --id b-print-fit-lid \
  --deps parent-child:b-print-fit --body-file issue.md --metadata @issue.json
bd show print-fit-lid --json
bd children b-print-fit --json
bd update b-print-fit-lid --claim
```

On bd 1.3.4, `--id` accepts mnemonic suffixes and `bd show` resolves the suffix in the active tracker. `--id` and `--parent` are mutually exclusive on create. Use the explicit dependency above and verify the stored ID, metadata and `parent` by reading back the record. A named child task uses the same recipe with `--type task` and the issue as parent. For a partial failure inspect the existing ID and edges before retrying. Repair missing parentage with `bd update CHILD --parent PARENT`. A `discovered-from` or blocking dependency can coexist with the owning edge.

Use the full ID with the owning path when referring across databases. Preserve legacy IDs and external references. Add `ref` metadata to legacy issues and use `bd list --all --limit 0 --metadata-field ref=print-fit-lid --json` for lookup. Metadata alone does not create a native ID alias.

## Store provenance in the record

| Key | Value |
| --- | --- |
| `project`, `project_path` | Stable project key and its location inside or alongside the shared checkout |
| `epic`, `ref` | Owning epic mnemonic and this record’s human reference |
| `thread_uri`, `thread_title` | Originating Codex chat URI (`codex://threads/<id>`) and actual title |
| `model`, `reasoning_effort` | Effective model and effort for the turn that opened the record |
| `client`, `client_version`, `app_server_version` | Client identity, actual client release/build, and version of the serving app-server binary |
| `current_thread_uri`, `current_thread_title` | Latest working chat when the work moves |

Read the active thread ID from the runtime, its title from the app, and model/effort from the effective turn. The current rollout’s session header and turn context can corroborate those fields. For Desktop, use the running app bundle’s release/build and the serving runtime’s version. Distinguish an unrelated CLI on PATH. If a value is unavailable, record JSON null and explain the gap in one bullet. For non-Codex work identify its actual client and link the relevant Codex chat when one exists.

Set `--metadata @file.json` on create. Prefer `bd update ID --set-metadata key=value` for small updates so existing keys survive. When a new chat resumes work, retain the origin fields, set the current thread keys, and append a dated handoff with the new runtime details. Maintain `status`, `assignee`, and parent in their native fields.

## Keep an intelligible lifecycle

Use a short record like this, with actual facts in place of the example.

```text
## Genesis
- The first print caught on the left rail. The photo and measurement are in the project’s fit log.

## Steps to Reproduce
- Slide the first lid onto the left rail until it catches.

## Acceptance Criteria
- Both rails should slide freely on the existing tray.

## Tasks
- [ ] Measure the narrowest rail clearance.
- [ ] Print the revised lid and check it on the same tray.
```

Use the native lint headings for the issue type. Epics use `## Success Criteria`. Features and tasks use `## Acceptance Criteria`. Bugs also include `## Steps to Reproduce`. Run `bd lint ID` before handoff.

Add a comment from a UTF-8 file with `bd comments add ID --file worklog.md`. Use dated bullet groups for findings, decision and evidence. Record failed attempts that affect the next decision. Close completed child tasks, record verification and remaining references, then use `bd close ID --reason '…'`. For project status, filter with `bd list --all --limit 0 --metadata-field project=print --json` and inspect status and assignee. `bd children EPIC --json` shows immediate owned issues. Include blocked and deferred work when answering what remains.

## Verify audit and recovery

```zsh
bd config get audit.enabled
bd config set audit.enabled true
bd audit record --kind tool_call --tool-name verify-rail-fit --issue-id b-print-fit-lid --exit-code 0
bd history b-print-fit-lid --events
```

The database stores issue history. The JSONL sidecar records explicit interactions. Check that each recorded entry appears in the owning tracker’s sidecar with its issue and actor. Capture decisions, commands by purpose and outcomes. Keep credentials and raw private transcripts out of records.

From the Git checkout owning the resolved sidecar, inspect the pending lines, existing index and applicable Git hooks. For a new log check `git check-ignore -v -- .beads/interactions.jsonl` and fix the owning ignore rule where needed. Use the scoped checkpoint below, including when unrelated files are staged. Checkpoint the rest of the task in appropriate local commits. Verify the checkpoint hook respects the selected paths. Recheck the log if another writer appended concurrently.

```zsh
git add -- .beads/interactions.jsonl
git commit --only -m 'chore(beads): checkpoint interaction audit' -- .beads/interactions.jsonl
git ls-files --error-unmatch -- .beads/interactions.jsonl
git status --short -- .beads/interactions.jsonl
```

A missing workspace, lock failure, schema disagreement, unreadable store or broken redirect stops project work. Inspect `bd where --json`, the nearest marker, the actual Git root/worktree and effective CLI. Inspect local diagnostics appropriate to the installed backend. Repair within authority, then repeat the original failing operation. Protect existing data before a migration. Reinitialization, skipping schema checks, or adopting a different database can lose identity or history. If repair requires a new permission, report the exact failure, owner and requested operation.
