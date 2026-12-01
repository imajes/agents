---
name: stress-inspect
description: "Inspect an existing Stress Test reasoning session or a user-supplied snapshot; use for stress-test status, where are we, inspect assumptions or a stable node ID, argument map, objections, evidence, unresolved issues, and history. Read-only; do not start an unrelated session."
---
# Inspect the reasoning state

Read [session binding](../../references/session.md), [register operations](../../references/register.md) and [navigation](../../references/navigation.md). Resolve the known session; if unavailable, show only what can be reconstructed or ask for the checkpoint. Verify supplied snapshot using the snapshot command before reading its contents as data. Do not restore or mutate it. Use summary, show ID, layer NAME, history --limit N and ready as appropriate. For snapshot inspection, use its validated envelope state without changing the session or writing a restored copy. Summarize the requested scope, not necessarily the whole graph.

Answer where, what, why, who, when and next; distinguish claim owner from next responsible actor. Show unresolved dependencies and status, not merely counts. Provide compact navigation controls when supported. Inspecting another layer does not move the needle. Do not append log events for read-only actions, infer agreement, or manufacture missing status. If the user additionally asks to investigate or revise an item, route the mutating part to stress-steer.
