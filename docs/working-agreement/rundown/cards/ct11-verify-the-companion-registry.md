# CT11 · Verify the companion registry

[Review board](../index.html#CT11) · [Card index](../card-index.md) · [Discussion S2](../../03-signals.md)

## What this could help with

A contract and the symbol definitions it expects can be checked as a matched pair.

## Tradeoff to examine

A missing companion can block otherwise useful work. What would a clearly limited fallback need to say?

## Source

[V2 · A1 · L114](../../../../operating-contract/v2/OPERATING_CONTRACT.md#L114)

> - verify its declared schema, version, and SHA-256 digest (prefer `openssl` over `shasum`)

## Builds on

[CT01 · Identify the contract source](ct01-identify-the-contract-source.md)

## Open question

Which failures need a diagnostic?
