# WK16 · Keep shell examples reproducible

[Review board](../index.html#WK16) · [Card index](../card-index.md) · [Discussion D2](../../07-delivery.md)

## What this could help with

Shell-specific syntax and command conventions can make a copied example work as intended.

## Tradeoff to examine

A host-specific convention can be wrong for another environment. What shell will actually interpret it?

## Source

[Assistant draft · unadopted · L119](../../../../../.codex/.workspaces/af545cd8--working-guide/01-drafts/AGENTS.contract.md#L119)

> - **Shell.** Use zsh and label shell examples `zsh`. Aim for 120 columns. Discover files and directories with `fd`. Use `find` only when `fd` is unavailable or lacks the operation. Search contents with `rg`. Put `-v` before every macOS `security` subcommand.

## Builds on

No prerequisite identified.

## Open question

What belongs to a personal skill or a portable plugin?
