# ST08 · Handle a failed save openly

[Review board](../index.html#ST08) · [Card index](../card-index.md) · [Discussion M4](../../05-continuity.md)

## What this could help with

James can retain an unsaved change and know which earlier record is still valid.

## Tradeoff to examine

Automatic retries can create duplicates. Can we identify the original attempt and latest valid revision?

## Source

[V2 · E4 · L959](../../../../operating-contract/v2/OPERATING_CONTRACT.md#L959)

> 6. mark any incomplete manual or best-effort persistence honestly

## Builds on

[ST07 · Verify what was actually saved](st07-verify-what-was-actually-saved.md)

## Open question

What may an assistant claim after a save?
