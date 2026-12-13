# DL01 · Choose a personal skill destination

[Review board](../index.html#DL01) · [Card index](../card-index.md) · [Discussion D2](../../07-delivery.md)

## What this could help with

A new capability can be developed where James owns the source.

## Tradeoff to examine

Relying on a default location can change which clients discover it. Which directory will be written?

## Source

[Current guide · 2816b37 · L64](../../../../../.codex/AGENTS.md#L64)

> - When creating or updating a personal skill with `$skill-creator`, always pass an explicit output directory under `/Users/james/.agents`; never rely on the fallback to `$CODEX_HOME/skills` or `/Users/james/.codex/skills`.

## Builds on

[WK10 · Route by the requested output](wk10-route-by-the-requested-output.md)

## Open question

What belongs to a personal skill or a portable plugin?
