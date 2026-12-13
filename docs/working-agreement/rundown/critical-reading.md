# Would the evidence change the answer?

[Board](index.html#EV25) · [Confidence discussion](../02-confidence.md) · [Six source questions](orders/story.md#reading-a-source-critically)

James [described the failure](../../../../.codex/.workspaces/af545cd8--working-guide/03-sources/messages/J17-confidence-range.txt) that motivates this example.

> confidence for everything was often between 96%-99%. that's just not useful.

**A fictional exercise for discussion.** Suppose someone says, “Restarting the editor is the only way to apply a permission change.” The following sources, observations and sample counts are invented for the exercise. The earlier [folder-access example](../02-confidence.md) supplied the idea. No claims about actual software or studies follow from it.

| Given this new material | A claim it supports | What would still be a leap |
|---|---|---|
| A Reddit user says their check failed, they restarted, and it passed. | The author reported that sequence. The report may be valuable for identifying the symptom. | Necessity, the cause of the change or how often this happens. The same time elapsed while restarting. |
| A preprint describes 20 fresh test runs on one editor build. The 10 restarted runs passed. The 10 equally delayed controls failed. | Under the stated conditions, the two groups differed. The comparison bears directly on the delay explanation. | A universal rule. We still need to examine assignment, isolation, build, timing, the measurement and the underlying data. |
| A reviewed article reports the same 20 runs, corrects a label and explains how controls were assigned. | The clarified method can change how we judge the comparison. The correction matters if it changes the group labels. | Counting forty observations would double the sample on paper. The same evidence has a new review history. Check whether the conclusion changed. |
| A classroom lesson says that a fair test changes one variable at a time. | A useful reason to hold delay, build and other conditions constant when testing the restart. | The lesson supplies no observations of this editor. It cannot establish that a restart is necessary. |

## Change one input

Now suppose a verified log shows that one control succeeded without restarting. The universal claim fails for these conditions if the log and group assignment are sound. The observed comparison changes from 10 of 10 versus 0 of 10 to 10 of 10 versus 1 of 10. A difference between the groups still exists. The underlying data, both written accounts, the confidence attached to the generalization and any advice that says “must restart” need review. The fact that the Reddit author reported a sequence is unaffected.

## What would you tell someone?

| Evidence available | What happened | Does a restart help? | Is it necessary? |
|---|---|---|---|
| As first reported | 10 of 10 restarted runs passed. No control passed. | Restarting is a promising workaround on this build. Check that the groups were comparable before attributing the difference to the restart. | Unproved. Ten failures leave open the possibility of a success without restarting. |
| After checking the control log | 10 of 10 restarted runs passed. One of 10 controls passed. | A large difference remains in this sample. It is still worth testing the workaround. | Contradicted for these conditions. Withdraw “must restart” and correct advice derived from it. |

The 10% control success rate in this small corrected sample is an observation. It cannot tell us how confident to be that restarting helps a different user. One sound counterexample settles the necessity claim even while the size of the benefit remains uncertain.

## What a useful confidence judgment would reveal

1. State the precise claim. Confidence that a report exists and confidence in its causal conclusion answer different questions.
2. Show the strongest applicable observation and the weakest premise. Check directness, method, review history, independent support and fit to this situation.
3. Explain what moved after the correction and what remained independently supported. A change in the inputs does not require a proportional change in a score.
4. If comparing numerical treatments, give the same case to each treatment. Look for a difference James can use when deciding whether to verify, proceed or withhold judgment. A forced spread and a cluster of near-certain scores can both obscure weak evidence.

A first trial can test **discrimination**. Give the reviewer the source, the exact claim and the proposed next action. Can they tell which additional check matters, and does their advice change for the right reason when the log is corrected? **Calibration** asks a different question. Across a set of predictions recorded in advance at roughly 80%, do roughly four in five eventually prove correct? This single fictional case cannot answer it.

The point of the exercise is to let James inspect the judgment. The choice of scale, display, cutoffs and skill boundary remains open.
