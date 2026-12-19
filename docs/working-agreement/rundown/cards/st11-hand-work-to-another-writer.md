# ST11 · Hand work to another writer

[Review board](../index.html#ST11) · [Card index](../card-index.md) · [Discussion M3](../../05-continuity.md)

## What this could help with

A clear handoff can show what transferred and what still awaits acknowledgment.

## Tradeoff to examine

Sending a checkpoint does not establish receipt. How would the next writer demonstrate a successful pickup?

## Source

[V2 · E6 · L1062–1063](../../../../operating-contract/v2/OPERATING_CONTRACT.md#L1062)

> `RESUME WORKSTREAM <id>` must load the latest state, verify revision and writer status, and explicitly acquire or transfer writer ownership before mutation. `HANDOFF` pauses the old writer binding before another binding becomes authoritative.

## Builds on

[ST04 · Identify the current writer](st04-identify-the-current-writer.md) · [ST06 · Capture a useful checkpoint](st06-capture-a-useful-checkpoint.md)

## Open question

What should happen when two versions disagree?
