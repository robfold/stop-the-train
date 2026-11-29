# Judges

A gate is only as good as who decides it. This file settles the three kinds of judge, who may hold each one, and how to prove a gate can stop.

## Three kinds of gate

| Kind | Decides | Who can be the judge | Example |
|---|---|---|---|
| **fields** | Every required field is present and well formed | A script, or an agent that did not do the stage | The request has a recipient, an amount, and a due date |
| **machine** | The deliverable matches the source record or an official standard, value by value | A script that reads both | Every amount in the draft equals the ledger row |
| **human** | A judgement no check can make, or a step that leaves the machine | A named person, acting as themselves | The maintainer reads the preview before it is published |

Agents may pass fields and machine gates themselves. A human gate belongs right before every outward step: send, publish, share, grant, pay, delete, deploy. Elsewhere, use a human gate only where the judgement is subjective, and write the reason on the card. People who sit at every gate stop reading; put machines at the routine gates so people see only the rows that do not match.

## Who may judge

- **Not the doer.** The agent that did a stage does not decide its gate. A doer who spent the whole stage on the work is attached to it, and the bar drifts toward what was made.
- **Not only the first Go-giver.** Whoever approved the start is the person least likely to stop the work later. Continuation is judged by someone else, or by at least one more judge.
- **Not the same context.** A second agent that has read the doer's reasoning is not independent. Give the judge the card and the deliverables, not the doer's story.
- **More than one view for costly gates.** Several judges with different knowledge decide better than one person alone. For agent work, that is often a machine check plus a reviewer.

## Human gates

- **Same action, different identity.** The screen and the agent use the same "advance" action. A human gate opens only under a person's own identity. An agent's approval, or an agent relaying "they said yes", does not open it.
- **Deliverables first, decision second.** Send the card and the deliverables before you ask. The judge reads them and decides in writing. A written, unhurried review gets more of the information considered than a live meeting under time pressure.
- **One decision per question.** Ask for Go, Hold, or Kill on this gate with this evidence. "Is it okay to proceed?" is not a gate.
- **Subjective results are presented, not decided.** When the agent cannot judge the result (look and feel, tone, an acceptable trade-off), it shows the result and lets the person decide whether it moves on.

## Break each gate once

A gate that has never stopped anything is unproven. Before real work goes through:

1. Pick one planted defect per fields or machine gate: a missing field, another person's name, a number from an old version, an item from the wrong batch.
2. Run the gate on it. It must return Hold or Kill.
3. Record the defect and the result on the card (`planted_defect`).
4. If the gate let it through, the gate is dead. Fix it and plant again.

For sharing and permission gates, open the result as the receiver or signed out. An owner or admin account sees things the receiver cannot, so it passes gates the receiver would fail.
