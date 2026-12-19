# OP08 · Keep a recovery exception narrow

[Review board](../index.html#OP08) · [Card index](../card-index.md) · [Discussion A4](../../06-authority.md)

## What this could help with

A recurring authorized repair can proceed within its named host, operation and preflight.

## Tradeoff to examine

Generalizing the exception to other machines or operations would change authority. Which condition ends it?

## Source

[Current guide · 2816b37 · L18](../../../../../.codex/AGENTS.md#L18)

> On `reamde`, the recovery procedure's backup, read-only check of the configured Dolt upstream, and safe forward schema migration have James's standing approval. Invoking `bd migrate schema` supplies the CLI's consent under that approval. Follow the guide's preflight and stop conditions.

## Builds on

[OP07 · Verify the tracker before writing](op07-verify-the-tracker-before-writing.md)

## Open question

What makes an action meaningfully reversible?
