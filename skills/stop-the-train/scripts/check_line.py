#!/usr/bin/env python3
"""Check a gated line: the gate cards in LINE.json and, if given, the
append-only decision log in TRANSITIONS.jsonl.

    python3 check_line.py LINE.json                 # cards only, before work starts
    python3 check_line.py LINE.json TRANSITIONS.jsonl

Prints one PROBLEM line per broken rule and exits 1, or prints OK and the
state of every gate and exits 0. Standard library only.
"""
from datetime import datetime
import json
import sys

JUDGE_KINDS = ("fields", "machine", "human")
DECISIONS = ("go", "go-with-conditions", "hold", "kill")
PASSING = ("go", "go-with-conditions")
SIZES = ("none", "lite", "full")


def parse_time(value):
    try:
        return datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        return None


def check_cards(line):
    problems = []
    size = line.get("size")
    if size not in SIZES:
        problems.append(f"line: size must be one of {', '.join(SIZES)}")
    stages = line.get("stages") or []
    if not stages:
        problems.append("line: no stages")
        return problems
    index = {}
    for n, stage in enumerate(stages):
        sid = stage.get("id")
        if not sid or sid in index:
            problems.append(f"stage {n + 1}: missing or repeated id")
            continue
        if not stage.get("doer"):
            problems.append(f"stage {sid}: no doer")
        index[sid] = n

    gates = line.get("gates") or []
    opened = {}
    for gate in gates:
        gid = gate.get("id") or "?"
        where = f"gate {gid}"
        target = gate.get("opens")
        if target not in index:
            problems.append(f"{where}: opens unknown stage {target!r}")
            continue
        if target in opened:
            problems.append(f"{where}: stage {target} already has gate {opened[target]}")
        opened[target] = gid
        if not isinstance(gate.get("version"), int) or gate["version"] < 1:
            problems.append(f"{where}: version must be a whole number from 1")
        if not gate.get("deliverables"):
            problems.append(f"{where}: no deliverables")
        if not gate.get("must"):
            problems.append(f"{where}: no must-meet criterion")
        judge = gate.get("judge") or {}
        kind, who = judge.get("kind"), judge.get("who")
        if kind not in JUDGE_KINDS:
            problems.append(f"{where}: judge kind must be one of {', '.join(JUDGE_KINDS)}")
        if not who:
            problems.append(f"{where}: judge has no name")
        position = index[target]
        if position > 0 and who and who == stages[position - 1].get("doer"):
            problems.append(
                f"{where}: judge {who} also did stage {stages[position - 1]['id']}; the doer does not judge"
            )
        outward = bool(stages[position].get("outward"))
        if outward and kind != "human":
            problems.append(f"{where}: stage {target} is outward, so its judge must be human")
        if kind == "human" and not outward and not gate.get("subjective"):
            problems.append(f"{where}: human judge on a gate that is not outward needs a 'subjective' reason")
        if kind in ("fields", "machine"):
            planted = gate.get("planted_defect") or {}
            if not planted.get("input") or planted.get("result") not in ("hold", "kill"):
                problems.append(f"{where}: not yet seen to stop a planted defect (step 4)")

    for n, stage in enumerate(stages):
        sid = stage.get("id")
        if stage.get("outward") and sid not in opened:
            if size == "none":
                problems.append(f"stage {sid}: outward stage on a line sized 'none'")
            else:
                problems.append(f"stage {sid}: outward stage has no gate")
        if size == "full" and n > 0 and sid not in opened:
            problems.append(f"stage {sid}: full line needs a gate before every stage after the first")
    return problems


def check_log(line, rows):
    problems = []
    gates = {g.get("id"): g for g in line.get("gates") or []}
    order = [s.get("id") for s in line.get("stages") or []]
    gate_order = sorted(
        (g for g in gates.values() if g.get("opens") in order),
        key=lambda g: order.index(g["opens"]),
    )
    latest = {}
    last_time = None
    killed_at = None
    for n, row in enumerate(rows, start=1):
        where = f"log row {n}"
        if killed_at:
            problems.append(f"{where}: the line was killed at {killed_at}; nothing moves after a Kill")
            continue
        gid = row.get("gate")
        gate = gates.get(gid)
        if not gate:
            problems.append(f"{where}: unknown gate {gid!r}")
            continue
        when = parse_time(row.get("at"))
        if when is None:
            problems.append(f"{where}: 'at' is not an ISO 8601 time")
        elif last_time and when < last_time:
            problems.append(f"{where}: earlier than the row before; the log is append-only")
        else:
            last_time = when
        decision = row.get("decision")
        if decision not in DECISIONS:
            problems.append(f"{where}: decision must be one of {', '.join(DECISIONS)}")
            continue
        version = row.get("card_version")
        if not isinstance(version, int) or version > gate.get("version", 0):
            problems.append(f"{where}: card_version {version!r} does not exist for {gid}")
        named = (gate.get("judge") or {}).get("who")
        if row.get("judge") != named:
            problems.append(f"{where}: decided by {row.get('judge')!r}, but the card names {named!r}")
        if decision in PASSING and not row.get("evidence"):
            problems.append(f"{where}: {decision} without evidence")
        if decision == "go-with-conditions":
            conditions = row.get("conditions") or []
            if not conditions or not all(c.get("task") and c.get("deadline") for c in conditions):
                problems.append(f"{where}: go-with-conditions needs conditions, each with a task and a deadline")
        if decision == "hold":
            for key in ("waits_for", "from", "recheck"):
                if not row.get(key):
                    problems.append(f"{where}: hold without '{key}'; a Hold names its wait")
        if decision == "kill" and not row.get("reason"):
            problems.append(f"{where}: kill without a reason")
        if decision in PASSING:
            for earlier in gate_order:
                if earlier is gate:
                    break
                if latest.get(earlier["id"], {}).get("decision") not in PASSING:
                    problems.append(f"{where}: {gid} passed before {earlier['id']} passed; gates cannot be skipped")
        latest[gid] = row
        if decision == "kill":
            killed_at = gid
    for gid, row in latest.items():
        if row.get("card_version") != gates[gid].get("version"):
            problems.append(
                f"gate {gid}: card is now v{gates[gid].get('version')}, last decided on v{row.get('card_version')}; run the gate again"
            )
    return problems, latest


def main(argv):
    if len(argv) not in (2, 3):
        print(__doc__.strip())
        return 2
    with open(argv[1], encoding="utf-8") as handle:
        line = json.load(handle)
    rows = []
    if len(argv) == 3:
        with open(argv[2], encoding="utf-8") as handle:
            rows = [json.loads(text) for text in handle if text.strip()]
    problems = check_cards(line)
    latest = {}
    if rows:
        log_problems, latest = check_log(line, rows)
        problems += log_problems
    if problems:
        for problem in problems:
            print(f"PROBLEM: {problem}")
        return 1
    print(f"OK: {len(line.get('gates') or [])} gates, {len(rows)} decisions")
    for gate in line.get("gates") or []:
        row = latest.get(gate["id"])
        state = row["decision"] if row else "open"
        print(f"  {gate['id']} -> {gate['opens']}: {state} (card v{gate['version']}, judge {gate['judge']['who']})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
