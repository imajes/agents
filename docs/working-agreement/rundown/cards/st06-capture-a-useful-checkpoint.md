# ST06 · Capture a useful checkpoint

[Review board](../index.html#ST06) · [Card index](../card-index.md) · [Discussion M4](../../05-continuity.md)

## What this could help with

A reader can recover direction, decisions, constraints, assumptions and the next check.

## Tradeoff to examine

Repeated snapshots can bury the latest change. Which event warrants a fresh checkpoint?

## Source

[V2 · E4 · L954–959](../../../../operating-contract/v2/OPERATING_CONTRACT.md#L954)

> 1. increment the workstream revision 2. preserve the previous persisted revision as `base_revision` 3. write through the selected adapter 4. verify the write when the environment permits 5. update the navigation table's State and Next rows 6. mark any incomplete manual or best-effort persistence honestly

## Builds on

[ST05 · State where a record lives](st05-state-where-a-record-lives.md) · [GL08 · Leave a next action](gl08-leave-a-next-action.md)

## Open question

What may an assistant claim after a save?
