# OP02 · Privilege escalation

[Review board](../index.html#OP02) · [Card index](../card-index.md) · [Discussion A4](../../06-authority.md)

## What this could help with

James can recognize the exact operation that would run with greater access.

## Tradeoff to examine

A general approval can outlive the reason for it. Can an ordinary local operation answer the same question?

## Source

[Assistant draft · unadopted · L78](../../../../../.codex/.workspaces/af545cd8--working-guide/01-drafts/AGENTS.contract.md#L78)

> - Ask before every `sudo` or privilege escalation, including read-only and noninteractive invocations. Ask before remote commands and host or network probes unless a specific standing authorization covers them.

## Builds on

[OP01 · Separate technical access from consent](op01-separate-technical-access-from-consent.md)

## Open question

What makes an action meaningfully reversible?
