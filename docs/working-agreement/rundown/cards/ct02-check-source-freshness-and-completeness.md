# CT02 · Check source freshness and completeness

[Review board](../index.html#CT02) · [Card index](../card-index.md) · [Discussion S2](../../03-signals.md)

## What this could help with

An old or partial copy can be caught before it governs work.

## Tradeoff to examine

An unconditional remote read introduces access and privacy costs. When is a local revision sufficient?

## Source

[V2 · A1 · L106–108](../../../../operating-contract/v2/OPERATING_CONTRACT.md#L106)

> 6. Verify the contract header and read the complete document top to bottom before claiming that the contract is active. 7. Treat the freshly fetched and completely read document as authoritative. Do not use cached copies, saved-memory summaries, prior assistant recollections, or a pasted derivative as a silent substitute.

## Builds on

[CT01 · Identify the contract source](ct01-identify-the-contract-source.md)

## Open question

Which failures need a diagnostic?
