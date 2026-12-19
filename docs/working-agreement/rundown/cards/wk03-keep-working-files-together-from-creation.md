# WK03 · Keep working files together from creation

[Review board](../index.html#WK03) · [Card index](../card-index.md) · [Discussion M6](../../05-continuity.md)

## What this could help with

Intermediate checks and previews remain inspectable without searching temporary paths.

## Tradeoff to examine

Some tools manage their own scratch data. Which outputs can be directed before they are created?

## Source

[Current guide · 2816b37 · L30](../../../../../.codex/AGENTS.md#L30)

> Direct tools that create working files to the same directory. Do not use `/tmp`, `$TMPDIR`, a cache directory, or another location as a fallback. If the workspace path is blocked, resolve write access to that path before creating working files.

## Builds on

[WK01 · Resolve the owning workspace](wk01-resolve-the-owning-workspace.md)

## Open question

How should the workspace stay usable?
