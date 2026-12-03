# Teams

Use this when several agents share one line, or when the line lives longer than one session. The steps in [SKILL.md](../SKILL.md) still hold. This page adds who does what, where the line is written down, and what keeps it moving after a turn ends.

Agents that work in turns forget. A stage starts, the turn ends, and nothing brings the work back. Nobody notices a Hold whose recheck has passed, because nobody is looking. Team mode fixes this with two things: a **ledger** that holds the line in files, and a **patrol** that reads the ledger on a schedule.

## Size

| Shape | Run it as |
|---|---|
| One agent, one session | The steps as written. A ledger is still worth keeping if the work might outlive the session. |
| Two or more agents, or more than one session | A team: one ledger, one owner, one patrol. |
| More than nine workers under one leader | Split off a sub-team inside the same team, with its own leader, ledger, and patrol. Do not move workers to an unrelated team to get under the limit. |

## Three roles

- **Leader.** Splits the work into stages, writes the gate cards, assigns a doer to each stage, merges what the stages deliver, and owns the ledger and the patrol. The leader does not judge a gate on a stage it did itself, such as a merge.
- **Worker.** Does one stage. It receives what it needs only through the deliverables that passed the gate in front of its stage. It does not work from the leader's conversation or from another worker's notes. Anything it needs and did not receive goes into `needs`.
- **Judge.** Another agent or a person, never the doer of the stage it checks. A person judges every outward step, as themselves.

One agent may be leader on one stage and worker on another. It is never both doer and judge for the same gate.

## The ledger

The ledger is two files in the team's folder: `line.json` (the cards and each stage's status) and `transitions.jsonl` (the decisions). They are files, not a chat thread, so the next turn, the next session, and another agent all read the same thing.

- **First act of a new team.** Write the ledger before any stage is handed out.
- **A team that forms mid-work writes it on the spot.** List the stages already done with their outputs, and write cards for every stage that has not started. Do not backdate rows. The first row is today's decision on what already exists.
- **One owner.** `owner` on the line names who keeps the ledger, usually the leader. Only the owner writes and versions cards. Judges append rows. Doers update their own stage's status.

## Stage status

Each stage may carry four fields, kept current by its doer:

| Field | Holds |
|---|---|
| `outcome` | What the stage is for, written before it starts. A result, not an activity. |
| `output` | The deliverables, as paths or links, once they exist. |
| `state` | `waiting`, `working`, `blocked`, or `done`. |
| `needs` | When `blocked`: what is missing and who supplies it. |

`done` means the doer has handed over its output. The line itself moves only through a Go row in the log.

## Patrol

A scheduler (cron, a job runner, or a timed wake-up in the agent harness) wakes the ledger owner at a fixed interval, for example every 30 or 60 minutes while the line is moving. `patrol` on the line records the interval. On each wake the owner:

1. Runs [check_line.py](../scripts/check_line.py) on the ledger. PROBLEM lines are fixed first.
2. Clears every `hold past its recheck` warning: it runs the gate again, or appends a new Hold that names a new wait and a new recheck.
3. Clears every `past its eta` warning: it asks the doer for the thing itself, not a status, and appends a new forecast. A forecast that keeps moving later is the creeping forecast in [decisions.md](decisions.md).
4. Sends one line up: the line, the next gate, what is left before it, and its forecast.

Then the turn ends. The patrol reads, nudges, and reports. It does not do stages or judge gates.

## Forecasts

A gate may carry `eta`: a list of forecasts, each `{"at": when it was made, "by": when the gate is expected to be decided}`. Like the log, the list is only appended to. The checker warns when the newest `by` has passed and the gate is still open, and when the forecast has moved later twice in a row. When a gate passes, the checker prints the first forecast, the last forecast, and when the decision actually came. The closing note ([decisions.md](decisions.md), "After the last gate") compares forecast and actual for every gate.

## Teams of teams

A leader above a team reads the team's ledger. It does not write the team's cards or judge its gates. `reports_to` on the team's line names it, and the checker flags any gate that names it as an agent judge. A person who judges an outward step does so as themselves, wherever they sit.

The leader above compares each one-line report with the ledger. When its own line has to wait for a sub-team, it puts a Hold on its own gate that names the sub-team's line as the wait.

## Example

[team-line.example.json](../assets/team-line.example.json) and [team-transitions.example.jsonl](../assets/team-transitions.example.jsonl) are a five-stage team line with an owner, a patrol, forecasts, and stage status.
