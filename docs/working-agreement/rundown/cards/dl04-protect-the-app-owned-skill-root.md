# DL04 · Protect the app-owned skill root

[Review board](../index.html#DL04) · [Card index](../card-index.md) · [Discussion D2](../../07-delivery.md)

## What this could help with

A migration can preserve built-in content and existing compatibility links.

## Tradeoff to examine

Duplicating a skill can make selection ambiguous. Which caller still needs a compatibility path?

## Source

[Current guide · 2816b37 · L67](../../../../../.codex/AGENTS.md#L67)

> - Treat `/Users/james/.codex/skills` as an app-owned and legacy-compatibility root. Preserve its real `.system` subtree, do not create new personal skills there, and do not replace the root with a symlink. A per-skill compatibility symlink is allowed only when a migration explicitly requires one.

## Builds on

[DL01 · Choose a personal skill destination](dl01-choose-a-personal-skill-destination.md)

## Open question

What belongs to a personal skill or a portable plugin?
