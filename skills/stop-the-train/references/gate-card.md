# Gate cards

A gate card is the bar. It is written before the work it judges, by someone who is not doing that work, and it does not move once the work starts.

## Where gates stand

A line is a list of stages. Each gate stands **before** the stage it opens and checks what the stage before it delivered:

```
draft → [G1] → review → [G2] → publish (outward)
```

A gate opens the door to the next stage and commits what that stage needs: the agent's time, a person's attention, money, an outward action. Weak work stops at the gate, and what it would have used goes to better work.

## What a card holds

| Field | What to write | Not this |
|---|---|---|
| `id`, `opens` | The gate's name and the stage it opens | A gate with no stage |
| `version` | 1, then 2, 3 … each time the card changes | Editing version 1 in place after work started |
| `deliverables` | Things the judge can open: a file, a command's output, a record link, a hash | "Status update", "summary of progress" |
| `must` | Criteria that all have to pass. One miss stops the work | "Looks right", "good quality" |
| `should` | Criteria that may still be open at a Go with conditions, each then given a deadline | Anything that changes what the next stage produces |
| `judge` | `kind` (fields, machine, human) and `who` | The agent that did the stage before |
| `outward` (on the stage) | True when the stage sends, publishes, shares, grants, pays, deletes, or deploys | Leaving it out because the step "is small" |
| `subjective` | Why a human judges a gate that is not outward | A human gate everywhere "to be safe" |
| `planted_defect` | The defect fed in step 4 and what the gate returned | A gate nobody has seen stop |

[line.example.json](../assets/line.example.json) is a full card set; [check_line.py](../scripts/check_line.py) checks every field above.

## Must-meet and should-meet

A gate whose criteria are all must-meet is **rigid**: missing one threshold stops the work. A gate that lets a limited set of tasks move ahead before every criterion passes is **flexible**. Use flexible only for tasks with long lead times, and only for should-meet items that do not change what the next stage produces. Each open item gets a deadline in the decision row (see [decisions.md](decisions.md)); an item with no deadline is a must-meet item that nobody checked.

## Writing criteria a machine can check

- **Name the source.** "Every amount in the draft equals the amount in the ledger row" can be checked. "The numbers look right" cannot.
- **Compare values, not presence.** "The field exists" and "the counts match" are not passes. The check compares what is in each field with the source.
- **Fix the scope.** "Every number in the document" is a scope. "The important numbers" is a judgement call that will shrink under pressure.
- **Let the criteria change across the line.** Early gates ask whether this is the right work and whether it can be done. Later gates ask about the thing itself and what it will cost to put out.

## Versions

Cards are frozen when the stage they judge starts. If a criterion has to change, write version 2 and run the gate again on the same deliverables. The decision row records which version it judged, so a Go on version 1 does not pass a card that is now version 2. The checker reports that case as a gate to run again.

## Sizing the line

| Size | Gates | Use for |
|---|---|---|
| `none` | No gates | One reversible step, done and checked in place. A line with an outward stage cannot be `none`. |
| `lite` | A gate before each outward stage | Small, routine work the same agent has done before |
| `full` | A gate before every stage after the first | New, costly, or irreversible work, or work that crosses people |

Scale up, not down, as the work gets more novel and as it gets closer to the outward step. New kinds of work tend to win the doer's enthusiasm, and the cost of a miss is highest at the last gate.

## Card template

```json
{
  "id": "G1",
  "opens": "review",
  "version": 1,
  "judge": { "kind": "machine", "who": "script:check-release-notes" },
  "deliverables": ["notes/2.4.md"],
  "must": ["every merged pull request appears exactly once"],
  "should": ["each user-facing change has a screenshot"],
  "planted_defect": { "input": "a pull request from the last release", "result": "hold" }
}
```
