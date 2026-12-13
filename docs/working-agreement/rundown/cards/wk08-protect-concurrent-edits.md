# WK08 · Protect concurrent edits

[Review board](../index.html#WK08) · [Card index](../card-index.md) · [Discussion A4](../../06-authority.md)

## What this could help with

James’s staged work and an assistant’s pending changes can coexist safely.

## Tradeoff to examine

A path-level commit can still contain mixed authorship. What changes overlap within this file?

## Source

[V2 · F3 · L1140](../../../../operating-contract/v2/OPERATING_CONTRACT.md#L1140)

> - use whole-document rewrites only when the current document has been re-consumed and manual edits will not be clobbered

## Builds on

[WK07 · Inspect the current artifact before editing](wk07-inspect-the-current-artifact-before-editing.md) · [OP09 · Make a focused local commit](op09-make-a-focused-local-commit.md)

## Open question

What makes an action meaningfully reversible?
