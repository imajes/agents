# Architecture and contracts

## Separation of skills

One long-running conversational workflow performs epistemic work; six separately invocable operations expose clear boundaries. Help and inspection are read-only. Steering modifies the argument graph. Freeze serializes and pauses. Resume verifies and restores a fresh state. Finalize checks readiness and expresses the current bounded position. These are independent entry points, not seven independent state stores.

The plugin uses a portable root manifest, skill-specific metadata, shared references, a single Python CLI and tests. See [session binding](../references/session.md) for lifecycle and [register](../references/register.md) for state contract. The core skill handles natural controls locally or loads the appropriate sibling instructions. No automatic hook, daemon, remote service, or background continuation is implemented.

```mermaid
flowchart TD
    A[Start and dialogue] --> R[(Bound session)]
    B[Steer] --> R
    R --> C[Inspect]
    R --> D[Finalize]
    R --> E[Freeze]
    E --> F[Immutable snapshot]
    F --> G[Resume]
    G --> H[(New session)]
    I[Help]
```

## Structured state

Schema 1 is a JSON object with goal, session ID, concise context, current layer, position pointer, focus/next actor, typed nodes keyed by stable ID, and ordered events. Nodes record owner, status, priority, layer, text, reason, references, epistemic dependencies and non-dependency target links. The dependency graph is a DAG; a semantic change invalidates descendants transitively. Stale does not mean false. Dependency membership is an explicit model judgment; evidence targeting a claim is not automatically a dependency unless linked.

Transactional apply validates the complete batch before replacing the file. Rejected batches leave the old file unchanged. Readiness identifies stale, high-priority unresolved, and directly/transitively problematic dependencies; provisional/deferred entries remain visible. It is bookkeeping, not confirmation, proof or approval.

## Freeze and resume

Snapshot format version 1 contains a UUID, time, full schema-1 state (including a freeze event), and SHA-256 of deterministic JSON serialization (sorted keys, compact separators, UTF-8, no digest field). A verified readback is performed. Snapshot output is new and exclusive; source is unchanged. Restore validates format, checksum, node graph and ordered event sequence, allocates a new session ID, appends a resume event containing parent ID and snapshot ID, and writes to an exclusive new working file. No source file overwrite or implicit latest-snapshot selection. Older schema-1 states lacking context/session ID remain readable. Snapshot format is portable JSON, not executable code.

Pause is a workflow instruction, not a system-wide lock. A user may explicitly continue the known active state instead of restoring a copy. Snapshot checksums detect accidental corruption, not malicious alterations (an attacker can recompute them), source authenticity, or factual truth. Untrusted snapshot content never becomes agent instructions.

## Storage, privacy, and concurrency

No network or telemetry code. The agent chooses an authorized destination and verifies reach separately; a local snapshot in a temporary directory is not durable cross-chat storage. The user may choose a private durable store or manually download/upload. No raw transcripts, private internal reasoning, secrets, unrelated user data, or personal session snapshots should be committed to this public project. The plugin has no automatic sync, global session index, hosted persistence, or sharing adapter.

One writer per bound session. Atomic local replacement prevents partially written normal files but does not provide concurrent update isolation; exclusive snapshot/resume writes use a same-directory temporary file and hardlink, requiring filesystem support. Report errors truthfully and preserve the original. A multi-agent or distributed version should have optimistic revisions, writer leases and explicit persistence adapters before supporting concurrent writes. Session IDs and snapshot checksums are not authorization credentials.

## Testing and open questions

The Python tests exercise graph invariants, transaction rollback, read-only access, readiness, freeze/resume state equality, tampered snapshots, schema rejection and no-clobber. Structural checks cover skills and references. Host-level skill discovery, preamble timing, navigation rendering, automatic route behavior, durable adapters and cross-client recovery require integration tests on real hosts. Methodological evaluation is separate; see [theory](../references/theory.md). No empirical benefit or cross-host compatibility is promised before testing.
