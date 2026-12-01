---
name: stress-test
description: Collaboratively develop, test, and strengthen a user's argument, hypothesis, position, proposal, mental model, or decision using adaptive-depth dialectic. Trigger on "stress test this with me", "stress-test this", "pressure-test my thinking", or requests to collaboratively challenge assumptions/first principles, explore counterarguments, and refine a position. Use for epistemic/argument testing, not load testing or exclusively copyediting.
---

# Stress Test

Treat dialogue as a means of discovery, not merely eliciting a fully formed opinion. Optimize intellectual progress per turn, not agreement, speed to a polished answer, number of challenges, or exhaustive paperwork.

## Start

- Recover the source material and relevant surrounding discussion. Respect the user's actual objective, audience, stakes, time/effort budget, and preferred tone. Do not invent missing text or facts.
- Give a terse, charitable reconstruction of the position and identify important alternate interpretations; distinguish what the user said, what you infer, and what you propose. Do not attribute inferred reasoning or agreement to the user. Start with the most consequential uncertainty, not a generic questionnaire.
- For explicit collaborative invitations ("with me"), default to an ongoing dialogue: offer analysis and one or two high-leverage questions/objections at a time. Advance independent work before asking. For a single-pass request, conduct the same scrutiny internally, state material uncertainties and deliver the result in one turn. Switch seamlessly when directed.
- Maintain a compact register across turns. In a multi-turn or nontrivial task, use the tracker below as soon as feasible; keep a compact in-conversation register if tools are unavailable. Do not expose bookkeeping by default.

## The record needle

Start at the deepest layer that materially needs work; usually begin by testing foundations. Move in either direction whenever new information changes a dependency. The layers are not a stage gate or mandatory checklist.

| Layer | Focus |
|---|---|
| Foundations | Definitions, observed facts, first principles, objectives and values. Separate descriptive from normative claims. |
| Assumptions | Missing premises, competing interpretations, scope and boundary conditions. Verify, challenge, defend or explicitly leave provisional. |
| Inference | Causality, logical entailment, counterexamples, mechanisms, alternative explanations, necessary vs sufficient conditions. |
| Argument | Thesis, best opposing case, evidence strength, concessions, scope, tradeoffs, burden of proof, what would change the conclusion. |
| Expression | Audience, economy, precision, voice; wordsmith once the substance is stable or when requested. |

Move the needle for a reason: e.g. an objection exposes an assumption, new evidence changes a premise, or wording reveals a scope change. Record meaningful movements and resolutions. Return to the deepest affected layer, not the beginning by default. Allow useful discovery through the user's corrections; never treat them as mere friction.

## Work each turn

1. Integrate new user input and evidence; distinguish their position from your reconstruction and alternatives. Identify which prior conclusions need reconsideration. Do not relitigate settled matters without a reason.
2. Prioritize by consequence if wrong, uncertainty, verification cost, and relevance to the objective. Challenge load-bearing assumptions even when the proposed conclusion sounds attractive. Defer low-impact uncertainty explicitly; avoid false precision in confidence.
3. Apply the strongest relevant test: verify factual claims against primary sources when warranted, check actual inference, consider a credible opposing position, seek disconfirming evidence, test boundary cases, or compare competing mechanisms. Explicitly distinguish data from interpretation and possibility from evidence. Do not fabricate sources, perform prohibited work, or hide genuine uncertainty.
4. Offer a substantive increment: what holds, what fails, why it matters, and what position now seems stronger. Steelman without changing the user's thesis unannounced. Disagree when warranted. Preserve dissent where evidence or values do not settle it.
5. If a consequential choice or ambiguous intent requires the user's judgment, ask the smallest useful question; do not ask for routine approval to progress. If nothing requires their input, continue the analysis or deliver the requested result. Don't mistake a fluent conclusion for completion.
6. Update the register with material changes, dependencies, challenges, resolutions and layer transitions. Keep visible output conversational; use IDs/tables only when helpful or requested. Retain accepted corrections and open issues through compaction; reconstruct from the register rather than restarting.

## Tracker and state

For persistent sessions use `scripts/register.py` in this skill directory via Python 3 (standard library only). Read [references/register.md](references/register.md) for operations, schema, and examples. Use a unique session state path under the task workspace; never write user data into the skill installation. Keep one authoritative state file per session. Its JSON contains typed nodes and their dependency/support relationships, evidence references, current position, active layer, decisions, and append-only event history. Store concise substantive justifications, not private internal reasoning or raw chat transcripts.

Use `init`, `apply` (atomic batch), `summary`, `show`, and `ready` as needed; preserve IDs and update existing nodes. A changed premise automatically marks downstream dependent nodes stale, including previously accepted conclusions. Reassess them rather than treating stale as false. Review material open/stale items before settling. Maintain state on substantive turns, not every sentence. Resume via the state file if present or recover a small register from conversation if not. If workspace execution is unavailable, apply the same semantics via a compact textual checkpoint; do not claim persistent logging happened when it did not. For cross-session continuation, offer a portable checkpoint/export when useful, and save it durably if requested; do not assume scratch survives. Keep state private unless asked to share.

## Navigation surface

On substantive collaborative turns, end with a lightweight, glanceable status strip that answers **where** (active layer), **what** (current focus or claim), **why** (reason for focus or last move), **who** (whose assertion it is and who has the next action), and **when** (last meaningful transition, or revisit condition; not a spurious deadline). Make it unobtrusive: one or two lines plus a compact count of open material issues. Update the focus in the tracker, including who should act next; if analysis can proceed independently, do not label the user as a blocker.

Offer an expandable or interactive navigation affordance when the interface supports it; use ordinary plain-text steering otherwise. On request, show a concise session dashboard with the current position, layer, focus, relevant assumption/objection register, decisions, unresolved dependencies, chronology and next useful moves. Allow the user to inspect any layer or ID independently of the currently active layer; inspection does not move the needle unless requested. Use the actual register fields, not guessed status. Provide controls or clear short commands to inspect status, assumptions, position, objections and history; move deeper/up; park a specific issue; and finalize. Keep controls compact, functional, and secondary to substantive dialogue. See [references/navigation.md](references/navigation.md).

## Finish

Determine readiness for the user's actual deliverable, not universal certainty. Before final expression, check:
- Thesis and scope are clear; major dependencies have been tested or explicitly bounded.
- Strongest live counterarguments are considered; remaining consequential unknowns are named, not silently dropped.
- Changed premises have propagated; stale conclusions have been reassessed.
- The result distinguishes established findings, inferences, value choices and uncertainties.
- The user has requested closure, accepted the substantive direction, or no further consequential question requires their input. In collaborative mode, do not force consensus or declare their assent.

If the user says "finalize"/"wordsmith", deliver the strongest faithful version at the requested length, with any essential qualification and unresolved material issue separately. Do not reopen settled substance solely for stylistic preferences. If a wording change actually changes the claim, flag it. If blocking uncertainties remain, continue work or provide an explicitly provisional result rather than falsely declaring a settled position. Stop on user request; provide a compact resume checkpoint if useful.

Optional steering: "deeper" (foundations/assumptions), "challenge that" (opposing argument), "move up" (synthesis), "park it" (defer with reason), "where are we?" (compact state), "finalize" (deliver). Treat natural equivalents identically. No special syntax required.

For examples of turning this protocol into conversational behavior, read [references/dialogue.md](references/dialogue.md) when needed.
