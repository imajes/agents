# ST04 · Identify the current writer

[Review board](../index.html#ST04) · [Card index](../card-index.md) · [Discussion M3](../../05-continuity.md)

## What this could help with

A second conversation can tell whether it may update the shared record.

## Tradeoff to examine

A visible name alone cannot enforce ownership. How is an abandoned handoff recovered?

## Source

[V2 · E6 · L1042–1043](../../../../operating-contract/v2/OPERATING_CONTRACT.md#L1042)

> Each workstream has exactly one active writer binding. Other threads may read it, fork it, or receive an explicit handoff; they may not silently overwrite it.

## Builds on

[ST03 · Track the revision a change relied on](st03-track-the-revision-a-change-relied-on.md)

## Open question

What should happen when two versions disagree?
