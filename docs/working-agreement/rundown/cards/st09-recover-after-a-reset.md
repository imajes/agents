# ST09 · Recover after a reset

[Review board](../index.html#ST09) · [Card index](../card-index.md) · [Discussion M5](../../05-continuity.md)

## What this could help with

The assistant can use surviving records before asking James to reconstruct the objective.

## Tradeoff to examine

A stale checkpoint can appear authoritative. What newer instruction or artifact must be considered?

## Source

[V2 · E5 · L1025](../../../../operating-contract/v2/OPERATING_CONTRACT.md#L1025)

> 5. load the matching durable adapter record and validate Workstream ID, writer binding, revision, `base_revision`, and source location

## Builds on

[ST06 · Capture a useful checkpoint](st06-capture-a-useful-checkpoint.md) · [ST03 · Track the revision a change relied on](st03-track-the-revision-a-change-relied-on.md)

## Open question

How does James recover context without reconstructing it himself?
