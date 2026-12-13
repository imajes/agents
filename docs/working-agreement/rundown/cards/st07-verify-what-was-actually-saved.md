# ST07 · Verify what was actually saved

[Review board](../index.html#ST07) · [Card index](../card-index.md) · [Discussion M4](../../05-continuity.md)

## What this could help with

A read-back can distinguish attempted persistence from a retrievable result.

## Tradeoff to examine

The writer’s local read-back does not prove cross-client recovery. Which reader must succeed?

## Source

[V2 · E3 · L944–945](../../../../operating-contract/v2/OPERATING_CONTRACT.md#L944)

> A local file is not automatically preferable when the workstream must continue on another surface. Declare the adapter, location, reach, and durability explicitly. Do not claim `verified` persistence unless the state was written and then successfully re-read or otherwise confirmed.

## Builds on

[ST05 · State where a record lives](st05-state-where-a-record-lives.md) · [EV02 · Direct evidence](ev02-direct-evidence.md)

## Open question

What may an assistant claim after a save?
