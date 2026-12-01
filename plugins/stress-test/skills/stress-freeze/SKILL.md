---
name: stress-freeze
description: "Freeze an active Stress Test discussion for later pickup: preserve the current position, assumptions, evidence, dependency graph, focus, open questions, next action, and history in a verified portable snapshot. Pause substantive debate. Use for explicit freeze/checkpoint requests in this workflow."
---
# Freeze

Immediately acknowledge that the discussion is being paused. Read [session binding](../../references/session.md) and [register operations](../../references/register.md). Identify the active state; capture current context, constraints, sources, pending decisions and a concrete next step. Integrate pending material *already discussed* only; do not advance the debate or mark anything resolved.

Run the shared script `../../scripts/register.py SESSION freeze UNIQUE_SNAPSHOT.json` and verify using `SNAPSHOT.json verify-snapshot`. Snapshots must use a fresh destination and preserve the full state and history; never overwrite. Review the verified summary. Save the snapshot to the user's private durable destination where available and authorized, or provide the actual downloadable file and disclose limited persistence. Do not publish private session state to a repository, transmit to others, or claim that a local scratch file is durable. If storage fails, retain the local snapshot and report the blocker; if execution is unavailable, provide a self-contained textual checkpoint with goal, context, typed register/links, current position, focus, open issues, decisions, transitions and next action, and say manual saving is required.

Return a concise receipt:
- snapshot identity, actual location/link, verification result and persistence reach
- where we stopped, position, material unresolved items and next action / actor
- “Resume this snapshot” instruction.

Then pause. The live source state is not overwritten by freeze; its pause is a conversation-level contract. No autonomous continuation, and never treat a checksum as evidence of factual truth.
