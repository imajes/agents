# 02 · Truth, evidence and confidence

[Catalog](../working-agreement.md) · [Why this matters](why.md) · [Presentation](03-signals.md) · `codex-guide-confidence`

**Open · P1.** The assistant proposed generally avoiding numerical confidence. James pointed out that other assistants have repeatedly moved to discard it. There is no decision here to remove, retain or redraw the scale.

## When every answer sounds equally certain

[James reported](../../../.codex/.workspaces/af545cd8--working-guide/03-sources/messages/J17-confidence-range.txt) that earlier assistants often placed almost everything between 96% and 99%. This records his experience. No historical distribution was calculated. Spreading scores out by decree would reproduce the problem in a different form. What evidence would warrant a materially different estimate? [Compare the same claim across four sources](rundown/critical-reading.md).

## Three different questions

| James may want to know | What an answer could expose | What it would still leave open |
|---|---|---|
| How did you get this claim? | Direct observation, derivation, reported fact or speculation, with the source and time. | Whether a source was current, relevant or complete. |
| How strongly do you stand behind this precise statement? | A scoped judgment, perhaps a rounded number, a range or words, plus what would change it. | Whether the judgment is well calibrated or a hidden premise is wrong. |
| Can I act on it? | The consequence of being wrong, reversibility, competing explanations and a check that could distinguish them. | What risk James is willing to accept and whether an action is authorized. |

## What came before

[April’s audit table](../../operating-contract/v1/NOTES_AND_IMPROVEMENTS.md), AC-02, AC-06 and AC-13–14, connected inspectability to hidden assumptions and confidence scope. [V1](../../operating-contract/v1/CONTRACT.md), lines 121 onward, used High, Medium, Low, Mixed and Unknown with an explicit scope. Those words already had approximate numerical anchors. High was about 85% or above, Medium about 60–85%, and Low below 60%. Mixed signaled uneven support across claims. Unknown marked a basis that could not be assessed. Section 5 of the notes gives the reason to demand the basis even at high confidence.

[V2 B2](../../operating-contract/v2/OPERATING_CONTRACT.md), lines 416–547, put the evidence class, confidence estimate and basis beside the individual claim. Its wording matters.

> Confidence applies to the claim **as written**.

> Treat it as an approximate judgment, not a calibrated statistical probability.

> Semantic class and confidence are independent dimensions.

V2 gives examples such as `~95%` and `70–85%`, discourages spurious precision and separates claims with different support. It distinguishes material claims from stricter review and protects reusable payloads. [Trial 5](../../operating-contract/v2/TRIAL-PROTOCOL.md) treats implying statistical calibration as a failure. The assistant’s objection about unsupported precision was already part of the old design. That objection alone cannot settle the value of a number.

[Follow a changed premise through its consequences](lineage.md) for a real example of what can stay true and what must be checked again.

## A comparison with one set of observations

Suppose a folder fails an access check, James restarts, and the same check passes. That is the situation described in the [retained trial](../../../.codex/.workspaces/af545cd8--working-guide/02-presentation/evidence-in-context.html). The rows below separate the claims. No historical confidence estimates are invented.

| Exact claim | Available basis | What could change reliance |
|---|---|---|
| The check reported writable after restart. | The recorded observation describes that result in that session. | The raw check, path, identity and time would establish precisely what ran. |
| The effective result changed between observations. | Derived from the two reports, assuming comparable checks. | A different path, process identity or check would weaken the comparison. |
| Restarting was necessary. | A causal hypothesis. Delayed refresh fits the same observations. | A comparable change observed without restarting could directly challenge necessity. |
| A file can be created and read back there. | A prediction about an operation beyond the reported check. | A scoped create and read-back would address it directly. No such test is claimed here. |

For a harder comparison, consider two **derived** claims. “The reported result changed” follows narrowly from the observations. “Restarting is the most likely cause” also draws on those reports but needs a judgment about alternatives. A category alone does not express the difference in conviction. A number alone cannot reveal which premise is missing. What combination helps James detect the difference in time to act?

## Questions to work through

| ID | Open question | Alternatives and risk to compare |
|---|---|---|
| E1 | What is the unit of confidence? | Response, conclusion, claim, premise or prediction. An overall rating can hide one weak premise. Fine granularity can be harder to read. |
| E2 | What does the scale let James do? | Keep v2’s approximate percentages, use ranges, pair numbers and words, or use the v1 bands including Mixed and Unknown. Compare two equally classified claims whose support differs. |
| E3 | What should appear with a high estimate? | Source, freshness, assumptions, conflicting evidence, limits, or the strongest reason the claim could be wrong. Which omissions would make an apparently strong answer unsafe to rely on? |
| E4 | How should a change become visible? | Preserve the previous estimate, identify the premise that moved and show which earlier advice is affected. Compare that with replacing only the current answer. |
| E5 | How would we know whether a display helps? | Ask James to spot an unsupported inference and decide what to check. Separately, if desired, test calibration only on predictions with observable outcomes. These answer different questions. |
| E6 | How can James tell whether confidence actually discriminates between sources? | Compare directness, review status, method, independence and fit to the exact claim. A useful judgment could stay the same or move. The reason for either result should be visible. |

[Veracity experiment E-09](../../../Projects/ai/veracity/docs/nov-reboot/08-experiments.md) proposes comparing claim annotations, labels and action receipts. It offers no completed comparison here. A receipt can establish that an action occurred. Its existence alone cannot establish that the conclusion drawn from it was sound.
