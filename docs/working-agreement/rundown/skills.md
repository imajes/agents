# Which pieces could become skills?

[Board](index.html#skills) · [Movable skill groups](orders/skills.md) · [Existing implementations](../artifacts.md) · [Earlier action map](../../../plugins/veracity-actions/docs/ACTION-MAP.md)

**My proposal for review.** The most promising jobs have an observable trigger, a bounded operation, a result James can inspect, and a clear case where the workflow should stay out of the way. The responsibility to tell the truth, protect the original purpose and respect existing authority still matters when a skill fails to load. A display can help James recognize an outcome. Software that actually persists or coordinates state has a different job.

The grouped cards include the principles a procedure would need to respect. They are discussion material. A card in a group does not automatically move out of the agreement.

## Start by trying the available workflows

| Candidate and existing starting point | When it would help | What James should get back | Boundary or useful failure case |
|---|---|---|---|
| **Goal, scope and finish** · [working-goal](../../../skills/workflow/working-goal/SKILL.md) | Starting durable work, changing direction or considering another refinement. | Original purpose, current finish condition, what changed, what already passes and the marginal value of another pass. | A quick question can stay a question. Test an in-scope improvement after the finish line as well as a new tangent. |
| **Critical reading and changed premises** · [evidence-brief](../../../skills/workflow/evidence-brief/SKILL.md) | A disputed inference, a material estimate or a correction to an input. | Exact claim, source and method, competing explanation, independent evidence, affected advice and remaining checks. | Try [the same data in a preprint and paper](critical-reading.md). The test fails if republishing doubles the sample or if an unrelated claim loses its basis. |
| **Workspace organization** · [agent-workspace](../../../skills/workflow/agent-workspace/SKILL.md) | Several artifacts need to survive a pause, a rename or a handoff. | One entrance, original and current paths, clear provenance and links into the discussion. | A one-file edit need not create a catalog. Verify a fresh reader can locate both the original and the correction. |
| **Artifact and Git care** · [artifact integrity](../../../../.codex/plugins/cache/imajes/veracity/0.1.0-alpha.1/skills/artifact-integrity/SKILL.md) and [local commits](../../../skills/git/git-commit-conventionally/SKILL.md) | Editing a mutable source or preparing a focused commit. | Current baseline, intended delta, verified output and unchanged unrelated work. | A request to explain a difference confers no edit authority. A mixed staging area should survive the operation. |
| **Routing and qualification** · [lifecycle](../../../skills/workflow/personal-skill-lifecycle/SKILL.md) and [tooling](../../../skills/tooling-skill-router/SKILL.md) | Selecting, placing or testing a capability. | Intended scope, positive and negative trials, actual discovery evidence and distribution boundaries. | A structurally valid skill can still be chosen at the wrong time. Keep installation separate from a design discussion. |
| **Tracking** · [Beads guide](../../../skills/workflow/beads-guide/SKILL.md) | Sustained project work with an identifiable owner and result. | Reachable issue, original goal, changes, evidence, open decisions and handoff. | A recorded recommendation must not appear to be an accepted task merely because an issue exists. |

## Strong candidates to discuss before implementing

| Candidate | Trigger and observable outcome | Why keep the boundary open? |
|---|---|---|
| **Attention and return** | James follows a detour or keeps refining an already working result. Show the return point, present gain and cost, and preserve the idea if he moves on. | A manual tool only helps when someone notices the need. A recurring intervention can be useful or disruptive. Compare the timing against James’s judgment. |
| **Decision history** | A recommendation becomes a choice or an accepted choice changes. Preserve the exact words, reason, alternatives, affected outputs and current status. | Could be one part of goal tracking or evidence review. A separate skill earns its place if the decision needs an independent history across tasks. |
| **Checkpoint and recovery** | Work resumes with stale or competing state. Identify the last confirmed revision, disagreements, owner, next action and what can actually be recovered. | A skill can inspect and compare. Enforcing an exclusive writer or guaranteeing cross-client durability requires a real supporting mechanism. |
| **Idea or preference handling** | James wants a thought preserved, a preference corrected or knowledge shared. Identify the original, destination, scope and verified outcome. | A passing observation, a project fact and a durable personal preference call for different authority and retention. |
| **Instruction diagnosis** | Behavior or a delivery marker changes unexpectedly. Identify the expected source, current revision, observed discrepancy and remaining uncertainty. | A receipt is one signal. Check whether it predicts the failure James cares about before choosing a recurring ritual. |
| **Presentation and export** | Comparing material claims or preparing a reusable payload. Show the same qualified meaning in text and presentation, with clean reusable output. | Existing visualization and icon tools may already do most of the job. The decision about what James needs to see belongs in the discussion. |

The [older Veracity skeleton](../../../plugins/veracity-actions/docs/DESIGN-RECORD.md) and [proposed skills](../../../plugins/veracity-actions/README.md) are historical alternatives. Existing personal workflows are live artifacts. This assessment changes neither. No proposed skill has been installed or enabled by the review board.
