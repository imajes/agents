# CT08 · Recover after an integrity lapse

[Review board](../index.html#CT08) · [Card index](../card-index.md) · [Discussion S2](../../03-signals.md)

## What this could help with

A missing source or contradictory instruction can be surfaced before more work rests on it.

## Tradeoff to examine

A reflexive reload can overwrite a newer instruction. How should the conflicting versions be reconciled?

## Source

[V2 · A4 · L397–398](../../../../operating-contract/v2/OPERATING_CONTRACT.md#L397)

> 2. Re-fetch the canonical contract when contract integrity may also have degraded. 3. Execute E5 state recovery before asking James to reconstruct Objective or Focus.

## Builds on

[CT02 · Check source freshness and completeness](ct02-check-source-freshness-and-completeness.md) · [CT04 · Use a recurring instruction marker](ct04-use-a-recurring-instruction-marker.md)

## Open question

Which failures need a diagnostic?
