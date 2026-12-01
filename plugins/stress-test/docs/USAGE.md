# Installation and usage

## Installation

The plugin is in `plugins/stress-test/` in the agents repository. On a host with Agent Plugins support, select/install Stress Test from its configured local marketplace or load this folder using the host's supported plugin installation flow; see [Package your plugin](https://developers.openai.com/plugins/build/plugins) and [Build skills](https://developers.openai.com/plugins/build/skills). Its portable manifest identifies a skills-only package, automatically discovered under `skills/`. It has no MCP, hook, credential or remote service setup. The repository's marketplace entry uses the existing `./.agents/plugins/stress-test` path relative to its configured marketplace root; adjust the path for a different checkout location rather than assuming it resolves everywhere. Refresh the plugin directory if necessary. Exact client discovery, UI and installation availability vary; packaging alone does not prove installation.

Select the core skill `$stress-test` in Codex, or select Stress Test in the ChatGPT skill picker if available. Natural language in an active session is the easiest way to invoke the controls. Explicit sibling skills can be selected separately; their names are prefixed to avoid claiming generic “help” or “freeze” across unrelated conversations. The core routes commands even when the host does not re-invoke siblings automatically. Avoid installing the legacy standalone and plugin starter simultaneously in a host where duplicate names interfere with selection.

## First invocation

The first visible response should begin approximately:

> **Stress Test · Adaptive-depth dialectic** — We'll check first principles and assumptions, test inferences and competing arguments, then refine the expression. We can move between layers whenever a premise changes. I'll track important dependencies and unresolved questions, not presume agreement.
>
> **Controls:** status / inspect · deeper / up / challenge / park · freeze / resume · finalize · help.

Then reconstruct the argument, identify its highest-value uncertainty, and offer a substantive challenge before asking at most one or two relevant questions. Do not ask the user to approve the protocol. If retrieval/setup is necessary, emit the preamble as a progress message first. A skill can instruct a model to do this; it does not guarantee instantaneous host rendering.

## Example: refine a proposal

1. **Start:** “Stress test this with me: weekly status reports should be eliminated because stakeholders can see the issue tracker.”
2. **Inspect:** “Show assumptions.” The assistant distinguishes whether people can access the tracker from whether it provides the synthesis they need.
3. **Clarify:** “Stakeholders need a risk summary, but the engineers are manually copying ticket statuses.” The position changes from removing the report to eliminating duplicate manual inputs; dependent conclusions are reviewed.
4. **Steer:** “Challenge the automation assumption.” The assistant tests whether the automation retains important judgment or misses risks, then records the new issue.
5. **Freeze:** “Freeze this for tomorrow.” The assistant saves a new private snapshot with the current position and next unresolved issue and stops.
6. **Resume:** “Resume this attached snapshot.” It restores the verified file into a new working copy and continues from the next step, without guessing which session was meant.
7. **Finalize:** “Give me a concise recommendation for the product team.” It delivers a bounded recommendation, noting material residual uncertainty.

The process can enter any layer directly and revisit it at any time. “Help” shows available commands, and “Where are we?” shows current focus and what remains. In interfaces with interactive controls, these may be selectable actions in the response; no always-on standalone dashboard, hook, or persistent sidebar is installed.

## CLI and recovery

The agent normally runs these commands; a human can do so directly. From the plugin directory, with a unique private path outside the repository:

```sh
python3 scripts/register.py /private/work/session.json init --goal "Assess weekly report"
python3 scripts/register.py /private/work/session.json summary
python3 scripts/register.py /private/work/session.json freeze /private/work/checkpoint.json
python3 scripts/register.py /private/work/checkpoint.json verify-snapshot
python3 scripts/register.py /private/work/resumed.json resume /private/work/checkpoint.json
```

See [register](../references/register.md) for apply operations, dependency links and inspections. Paths are examples; use actual writable, private destinations. Preserve the checkpoint independently if it lives in a temporary workspace. The JSON snapshot is canonical; a short prose receipt is for human inspection. Resume in another client by supplying the snapshot to that client where files/tools are supported. If a tool-less host can only provide text, manually save the textual checkpoint; exact history and automated integrity verification will not be guaranteed.

## Limits

This is a collaborative method, not automatic formal verification. The register tracks the dependencies the interlocutors actually identify. Incomplete evidence, omitted premises, false sources or misclassified claims can still yield a mechanically ready state. Seek appropriate professional expertise and independent evidence for consequential questions.
