# OP12 · Check ancestry before merging

[Review board](../index.html#OP12) · [Card index](../card-index.md) · [Discussion A4](../../06-authority.md)

## What this could help with

The result can incorporate the current target and expose integration issues first.

## Tradeoff to examine

A stale target makes the check misleading. Which exact source and target were compared?

## Source

[Current guide · 2816b37 · L22](../../../../../.codex/AGENTS.md#L22)

> Before merging a branch, verify that the source branch includes the current tip of the target branch. If the source branch does not include that tip, rebase it onto the target tip before merging.

## Builds on

[OP11 · Distinguish rebase from discarding history](op11-distinguish-rebase-from-discarding-history.md)

## Open question

What makes an action meaningfully reversible?
