# Decisions

A gate ends in one decision, written as one row. The stage moves only through that row.

## The two questions

The judge compares the deliverables with the card and asks:

1. **Was the stage done well?** Were the deliverables produced as the card says, and can their data be trusted?
2. **Is the work still worth the next stage?** Is it still feasible, still wanted, and still worth what the next stage will spend?

A yes to the first and a no to the second is a Kill, not a Go.

## Outcomes

| Decision | Means | The row must carry | Then |
|---|---|---|---|
| **Go** | Every must-meet criterion passed | `evidence` | The next stage starts with the exact artifacts the gate checked |
| **Go with conditions** | Must-meet passed; some should-meet items are open | `evidence`, `conditions` with a `task` and a `deadline` each | The next stage starts; each condition is checked by its deadline |
| **Hold** | A temporary stop until something specific arrives | `waits_for`, `from` (who supplies it), `recheck` (when) | Nothing behind the gate moves; the gate runs again on `recheck` |
| **Kill** | The work stops | `reason` | All activity on the work stops; what it held is released |

Decide quickly and plainly. A slow decision costs the window the work was for. A noncommittal "carry on for now" is worse than either answer: the work goes on with nobody behind it.

## The transition log

One JSON object per line, appended, never edited ([transitions.example.jsonl](../assets/transitions.example.jsonl)):

```json
{"at": "2026-03-02T10:00:00Z", "gate": "G1", "card_version": 1, "decision": "hold",
 "judge": "script:check-release-notes", "evidence": ["out/g1-run1.txt"],
 "waits_for": "pull request 212 is missing", "from": "agent:writer", "recheck": "on the next draft"}
```

- The stage is never edited by hand. It is whatever the newest rows say.
- An issue tracker or a board links to the row and says what the work waits for. It does not copy the stage; two copies drift apart.
- A ticket closes on the row, not on its own status. If the row is missing, the work is not done.

[check_line.py](../scripts/check_line.py) checks the log against the cards: rows in time order, the named judge, evidence on every Go, a full Hold, a reason on every Kill, no gate passed before the one in front of it, nothing after a Kill, and a newest row on the current card version.

## Traps at the gate

- **The creeping forecast.** "Almost done" that grows more confident each report, or an estimate that keeps rising, is a signal to ask for the thing, not a reason to Go.
- **"90 percent done."** Work built layer by layer instead of piece by piece reaches 90 percent and finds 90 percent left. Ask for a piece that works end to end.
- **Sunk cost.** "We have already spent so much" is a cue to reconsider. What was spent is gone either way; only what the next stage will spend is being decided.
- **Two kinds of error.** A gate can let bad work through, or stop work that would have been fine. At an outward step the first costs most, so outward gates are the strictest.
- **The pet project.** Work that the person who started it cares about is the hardest to stop. That is why the first Go-giver does not judge continuation alone.

## Kill it and keep it dead

- Stop all activity on the work. A Kill that leaves a branch, a draft, or a scheduled job running is not a Kill.
- Give cleanup one short, bounded pass: close drafts, delete temporary branches, note what was learned. Then stop.
- Do not bring the work back under a new name. If it might be worth doing later, park it with a Hold row whose `recheck` is a real date, and review the parked list on that schedule.

## Stop the line

When any gate returns Hold or Kill, nothing behind it moves, and the failure is fixed before anything else. Do not route around a closed gate: no hand edits to the stage, no skipped gate, no second channel out. If the gate itself is wrong, change the card (a new version) and run it again.

## After the last gate

After the last outward step, write one closing note: what the line cost (time, money, attention, stops), what it changed (a number where there is one), and one change for the next line's cards. A line that is never measured keeps its first, untested gates.
