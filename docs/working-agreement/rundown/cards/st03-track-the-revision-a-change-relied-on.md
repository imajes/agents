# ST03 · Track the revision a change relied on

[Review board](../index.html#ST03) · [Card index](../card-index.md) · [Discussion M3](../../05-continuity.md)

## What this could help with

A later writer can detect that the saved starting point has moved.

## Tradeoff to examine

A revision in prose does not prevent a stale write. What should happen when the base differs?

## Source

[V2 · E2 · L924–925](../../../../operating-contract/v2/OPERATING_CONTRACT.md#L924)

> Increment `revision` whenever Objective, Focus, Definition of Done, next action, control state, a decision, a constraint, a load-bearing assumption, a tangent, or lifecycle status materially changes. `base_revision` records the persisted revision from which the update was made.

## Builds on

[ST01 · Give each workstream its own identity](st01-give-each-workstream-its-own-identity.md)

## Open question

What should happen when two versions disagree?
