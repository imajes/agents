# When a premise changes, what else changes?

[Catalog](../working-agreement.md) · [History](record.md) · [Confidence](02-confidence.md) · [Draft comparison](../../../.codex/.workspaces/af545cd8--working-guide/01-drafts/README.md) · `codex-guide-lineage`

James [described the standard](../../../.codex/.workspaces/af545cd8--working-guide/03-sources/messages/J13-changed-premises.txt) at 16:06 CST on December 13.

> I need to see how the path connects, how the chain forms. I was brought up with the strict constraint that as soon as i had changed a variable, any calculations based on it would now be tainted by it, etc.

The practical question runs in both directions. Given a result, which observations, assumptions and choices support it? Given a changed input, which conclusions, actions and deliverables now need another look? A dependent conclusion may still hold. Until the dependency is checked again, the earlier justification is insufficient.

[V2, pillar 0.1](../../operating-contract/v2/OPERATING_CONTRACT.md), puts it this way.

> Treat early uncertainty as dangerous. Conclusions inherit the weakness of their premises.

V2 B3 asks for the premise, why it matters, confidence, how to validate or revisit it and its status. Here is a worked record of what depended on what in this conversation.

## Case A · Shortening the guide

| Step | Source or result | Connection and current standing |
|---|---|---|
| A1 · Stated goal | [James wanted procedures in skills](../../../.codex/.workspaces/af545cd8--working-guide/03-sources/messages/J02-scope.txt) and every important concern brought into the agreement. | Externalizing procedures has direct support. The initial request did not set a byte budget. |
| A2 · Added premise | [The assistant restated the goal as “a shorter global guide”](../../../.codex/.workspaces/af545cd8--working-guide/03-sources/messages/A02-shorter-goal.txt). | Inferred from A1. James later displaced this criterion in A5. |
| A3 · Work record | [The original epic](../../../.codex/.workspaces/af545cd8--working-guide/04-tracker/requests/codex-guide.md) called for a compact guide. | A2 appeared as if it came from James. The [revised epic](../../../.codex/.workspaces/af545cd8--working-guide/06-log/requests/epic-revised.md) corrects the attribution and defers length. |
| A4 · Action and output | [The assistant explained its tightening pass](../../../.codex/.workspaces/af545cd8--working-guide/03-sources/messages/A14-tightening.txt). The candidate was 7,015 bytes. The applied rewrite was 6,266. | Direct evidence links A2 to an editing pass. The [diff](../../../.codex/.workspaces/af545cd8--working-guide/01-drafts/candidate-to-final.diff) shows changes in scope, examples, permission language and presentation. The count cannot tell us which wording is better. |
| A5 · Correction | [James put length later](../../../.codex/.workspaces/af545cd8--working-guide/03-sources/messages/J06-length.txt). | From this point, reducing length ceased to count as success. The earlier priority and any tradeoff that depended on it require reconsideration. |
| A6 · Consequence | [The later expansion](../../../.codex/.workspaces/af545cd8--working-guide/01-drafts/final-to-contract.diff) added detail, including recovery, claim handling and concurrent work. | A longer draft does not establish agreement on those topics. It remains a proposal. The applied rewrite was removed from the active path in `94f3bbe`. |

**What a closer check changed.** The assistant [suggested](../../../.codex/.workspaces/af545cd8--working-guide/03-sources/messages/A19-premise-example.txt) that the emphasis on length explained omissions. The comparison supports one specific example. The candidate explicitly mentioned choosing prose, a comparison or an interactive view. That sentence disappeared in the tightening pass. Neither the candidate nor the applied rewrite contained v2’s numerical confidence treatment. We cannot blame that omission on the final shortening pass. Its separate rationale is [P1](02-confidence.md).

**What survives independently.** The original request for reusable workflows, the two file hashes, and the existence of the qualification fixtures do not depend on brevity. The suitability of each workflow for the final agreement remains open. “This file exists” and “this is the right workflow” have different dependencies.

## Case B · Approval and adoption

| Starting evidence | Unsupported inference | What depended on it | Present disposition |
|---|---|---|---|
| [James was open to Veracity ideas](../../../.codex/.workspaces/af545cd8--working-guide/03-sources/messages/J04-veracity.txt). | Evidence-first packaging was the agreed order. | [A proposed pilot](../../.workspaces/af545cd8--working-guide/01-proposals/agreement-committed.md) and the way its goal was described. | [P5 remains open](07-delivery.md). The [October sequence](../../../Projects/ai/veracity/docs/nov-reboot/13-ongoing-development.md) must be considered alongside it. |
| [James authorized a separate commit followed by the rewrite](../../../.codex/.workspaces/af545cd8--working-guide/03-sources/messages/J05-handoff.txt). | The design choices in that rewrite had also been approved. | Publication, the label “Decision”, the earlier coverage table and the apparent finality of closed issues. | [James corrected this](../../../.codex/.workspaces/af545cd8--working-guide/03-sources/messages/J09-catalog.txt). The active guide was restored, publication was deferred and all six proposals were reopened for discussion. |
| [The earlier paper](../../.workspaces/af545cd8--working-guide/01-proposals/agreement-committed.md) emphasized avoiding uncalibrated numbers. | A number would have to be a measured probability to be useful. | How P1 was framed and which evidence the presentation trial displayed. | [V2 B2](../../operating-contract/v2/OPERATING_CONTRACT.md) explicitly describes subjective estimates. The need for scope and an inspectable basis survives. The display choice remains open. |

The original observations and commits remain historical facts. Evidence of a file operation cannot justify a product choice. A later correction does not erase the work already performed or imply that an unapplied draft went live.

## How to extend this record

When a premise changes, link its earlier wording, the correction and the source of each. Name the direct results that relied on it, then follow those results to any advice, work items, saved state or files that used them. For each, show **still supported**, **needs review**, **revised** or **withdrawn**, with the independent support or new check. If the connection is suspected, label it as such. Preserve the former result and explain what James might now do differently.

This example is a manual trace. The extent to which a tool should maintain it automatically, when to display it and how to handle uncertainty across several dependent claims remain open.
