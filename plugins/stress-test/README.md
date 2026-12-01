# Stress Test — Adaptive-depth dialectic

A collaborative reasoning plugin for people who think by talking things through. It helps you develop a position, interrogate first principles and assumptions, test inferences, confront counterarguments, and finally express the resulting position. It is not a debate-winning assistant, a truth machine, a fact-checking oracle, or a replacement for relevant expertise.

**Version 0.2.0 · public development preview.** The Python register and snapshot workflow have deterministic tests. The method itself is a proposal, not a validated academic theory; plugin activation and cross-client restoration need real host testing.

## Quick start

On a compatible host, install or load the plugin from this folder. It uses the portable Agent Plugins layout: [plugin.json](plugin.json), [skills/](skills/), shared resources and scripts. For local Codex/ChatGPT marketplace registration, see [the installation and usage guide](docs/USAGE.md). No external MCP server, API key or runtime dependency beyond Python 3 is required for the local register.

Say:

> Stress test this with me: our team should stop writing weekly status reports.

The assistant opens with the method and command refresher before investigating the argument. It challenges the distinction between stakeholder access to information and meaningful communication. It maintains an inspectable working position instead of simply deciding whether to agree with you.

| Select / invoke | Job | Conversational control |
|---|---|---|
| [stress-test](skills/stress-test/SKILL.md) | Start or continue a collaborative inquiry | Stress test this with me |
| [stress-inspect](skills/stress-inspect/SKILL.md) | Read the register and history | Status; inspect A2; show objections |
| [stress-steer](skills/stress-steer/SKILL.md) | Change focus, investigate, challenge, defer | Deeper; move to inference; park A2 |
| [stress-freeze](skills/stress-freeze/SKILL.md) | Create a portable recovery snapshot and pause | Freeze this for tomorrow |
| [stress-resume](skills/stress-resume/SKILL.md) | Restore an explicitly selected snapshot | Resume this checkpoint |
| [stress-finalize](skills/stress-finalize/SKILL.md) | Deliver a faithful, bounded conclusion | Finalize as a 150-word response |
| [stress-help](skills/stress-help/SKILL.md) | Explain the approach and controls | Help |

The controls are scoped to an active Stress Test discussion; explicit skill selection works where supported. A compact status strip answers where, what, why, who, when and next. Inspecting a past layer is read-only unless you explicitly reopen it.

## Why adaptive depth?

Five concentric layers, not a mandatory sequence: foundations → assumptions → inference → argument → expression. Move the needle inward when a new objection reveals a hidden premise and outward when the substance is robust enough to synthesize. Reassess only the affected dependencies. The goal is intellectual progress per turn, not the shortest conversation or longest checklist.

- [Theory and rationale](references/theory.md)
- [Common fallacies and reasoning failures](references/fallacies.md)
- [Command reference](references/commands.md)
- [Worked dialogue and failure patterns](references/dialogue.md)
- [Navigation surface](references/navigation.md)
- [Operational guide and installation](docs/USAGE.md)
- [Architecture, state and persistence](docs/ARCHITECTURE.md)
- [Register CLI and data schema](references/register.md)

## Development

Run `python3 -m unittest discover -s tests -v` from the plugin directory. See [architecture](docs/ARCHITECTURE.md) for explicit guarantees and non-guarantees. Contributions that introduce independently reproducible examples, evaluate the methodology against ordinary dialogue, or improve recovery across hosts are especially welcome. Report problems with a synthetic reproduction rather than a private conversation or snapshot.

Public source does not grant a new license: this package follows the repository's licensing terms, if established. A license and distribution/marketplace review are distinct from the public source preview. No private sessions belong in the repository.
