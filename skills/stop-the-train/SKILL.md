---
name: stop-the-train
description: Put a gate before each stage of multi-step agent work, write every gate's deliverables, criteria, and judge before the work starts, and let each gate return Go, Hold, or Kill. Use when agent work runs through several stages before something leaves the machine (send, publish, share, grant, pay, delete, deploy), when one agent both does and approves its own work, when several agents share one line and keep losing it between turns, when "done" or "90 percent" keeps passing reviews, or when the user says "stage-gate", "phase gate", "add gates", "go/kill", or "approval gates". Korean triggers "스테이지게이트", "단계 관문", "팀 대장", "관문 넣어", "게이트 칸반", "중간 검수 넣어", "고 킬 판정". For a single test or push, verify its result directly. For a handoff between teams, name the sender and recipient.
---

# Stop the Train

Put a gate before every stage of agent work. Write what passes each gate before the work starts, have someone other than the doer judge it, and let the gate say Hold or Kill as readily as Go.

Agent work without gates fails in three ways:

- **Review points are stations, not stops.** The agent slows down at a check, reports progress, and rolls on. No check was ever able to say stop.
- **The bar is written after the work.** The agent decides what counts as passing once it sees what it made, so the result always clears the bar.
- **Status passes for evidence.** "Done", "90 percent", "looks good", and a tool's success line go through the gate in place of the thing itself.

## Steps

### 1. Size the line

List the stages from the request to the last outward step: send, publish, share, grant, pay, delete, or deploy. One reversible step needs no gates; do it and check it. Use the **lite** line, one gate before each outward step, for small routine work. Use the **full** line, a gate before every stage after the first, for new, costly, or irreversible work. When two or more agents share the line, or it outlives one session, run it as a team: read [team.md](references/team.md) for the roles, the ledger, and the patrol. Past nine workers under one leader, split off a sub-team. Gate: a written stage list with its size, or a recorded reason this work needs no gates; for a team, the ledger exists before the first stage is handed out.

### 2. Write the gate cards first

Read [gate-card.md](references/gate-card.md). Each gate stands before the stage it opens and checks what the stage before delivered. Before that earlier stage starts, write the card: deliverables, **must-meet** criteria, **should-meet** criteria, the judge, and whether the stage it opens is outward. Prefer criteria a machine can check against a source record. A change to a card after its stage starts makes a new version, and the gate runs again. Gate: every card names deliverables, at least one must-meet criterion, and a judge.

### 3. Choose the judges

Read [gatekeepers.md](references/gatekeepers.md). Give each gate one of three judges: **fields** (required fields present), **machine** (a check against the source record or an official standard), or **human**. Agents may pass fields and machine gates themselves. Put a human gate right before every outward step, and elsewhere only where the judgement is subjective; write down why. The agent that did a stage never judges its gate. Gate: every gate has a judge kind and a named judge who is not the doer of the work it checks.

### 4. Break each gate once

Before real work goes through, feed every fields and machine gate one planted defect, such as a missing field or another person's name. It must return Hold or Kill; a gate that lets it through is dead and gets fixed first. Check sharing and permission gates as the receiver, not as an admin. Gate: every gate that is not human has been seen to stop a planted defect.

### 5. Run the stage and deliver things

Do the stage. End it by handing over the deliverables on the card: files, command output, record links, hashes. A status sentence is not a deliverable. The next stage receives the exact artifact the gate checked; anything rebuilt goes through the gate again. Gate: each deliverable on the card exists as a thing the judge can open.

### 6. Decide at the gate

Read [decisions.md](references/decisions.md). The judge compares the deliverables with the card and asks two questions: was the stage done well, with data that can be trusted, and is the work still worth the next stage? Append one row to the transition log: **Go**, **Go with conditions** (open should-meet items, each with a deadline), **Hold** (what it waits for, who supplies it, when it is checked again), or **Kill** (why). The stage moves only through this row. Run [check_line.py](scripts/check_line.py) on the cards and the log. Gate: the checker passes, and the newest row for this gate carries the current card version.

### 7. Stop the line, close, and measure

When a gate returns Hold or Kill, nothing behind it moves. After a Kill, stop all activity on the work and release what it held. After the last outward step, record what the line cost and what it changed, and carry one change into the next line's cards. Report each gate's decision to the user with its evidence. Gate: no work stands past a gate without a Go row, and the closing note names cost, effect, and the next change.

## Rules that hold at every size

- **A gate that can only say Go is a station.** Hold and Kill are real outcomes, and step 4 proves the gate can return them.
- **The bar comes before the work.** Criteria written after the stage are not criteria.
- **The doer does not judge.** The agent that did a stage does not decide its gate, and whoever gave the first Go does not decide continuation alone.
- **Things, not status.** "Done", "90 percent", a forecast that keeps rising, and a tool's success line are not deliverables.
- **Promote what passed.** The next stage gets the exact artifact the gate checked.
- **Hold names its wait.** A Hold with no named wait is a Kill nobody wrote down.
- **Never route around a closed gate.** Do not edit the stage by hand, skip a gate, or move the work out by a second channel. Ask the judge.
- **People decide outward steps, as themselves.** Every outward step waits for a human Go given under that person's own identity. An agent's approval or a relayed "they said yes" is not one.
- **Sunk cost is not a reason.** "We have already spent so much" is a cue to reconsider, not to continue.
- **Gates add checks, not authority.** A Go never permits a send, publish, or deploy that the active permission rules do not allow.

## Sources

[sources.md](references/sources.md) says where each rule came from.
