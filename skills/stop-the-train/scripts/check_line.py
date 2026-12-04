#!/usr/bin/env python3
"""Check a gated line: the gate cards in LINE.json and, if given, the
append-only decision log in TRANSITIONS.jsonl.

    python3 check_line.py LINE.json                 # cards only, before work starts
    python3 check_line.py LINE.json TRANSITIONS.jsonl
    python3 check_line.py LINE.json TRANSITIONS.jsonl --now 2026-03-02T12:00:00Z
    python3 check_line.py LINE.json TRANSITIONS.jsonl --wake STATE.json

Prints one PROBLEM line per broken rule and exits 1, or prints OK and the
state of every gate and exits 0. WARN lines (a Hold past its recheck, a gate
past its forecast, a forecast that keeps moving later) are for the patrol and
do not change the exit code. --now sets the time the warnings compare with;
it defaults to the current time.

--wake STATE.json is the patrol's cheap check, meant for a scheduler. It
compares the ledger with the snapshot it saved in STATE.json last time, saves
a new one, and prints one WAKE line per reason the owner has something to do:
a warning, a new decision, or a stage that became blocked or whose needs
changed. A creeping forecast wakes once, when it appears or grows; overdue
work wakes on every check until a new row or forecast clears it. It exits 3 when there is a reason, 0 when there is none, and 1 on a
PROBLEM. Wake the owner only on a nonzero exit. Standard library only.
"""
from datetime import datetime, timezone
import json
import sys

JUDGE_KINDS = ("fields", "machine", "human")
DECISIONS = ("go", "go-with-conditions", "hold", "kill")
PASSING = ("go", "go-with-conditions")
SIZES = ("none", "lite", "full")
STATES = ("waiting", "working", "blocked", "done")


def parse_time(value):
    try:
        when = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        return None
    return when if when.tzinfo else when.replace(tzinfo=timezone.utc)


def forecasts(gate):
    """The gate's eta list as (made, expected) times, or None when it is malformed."""
    eta = gate.get("eta")
    if eta is None:
        return []
    if not isinstance(eta, list):
        return None
    out = []
    for item in eta:
        made = parse_time((item or {}).get("at")) if isinstance(item, dict) else None
        expected = parse_time(item.get("by")) if made else None
        if not expected:
            return None
        out.append((made, expected))
    return out


def check_cards(line):
    problems = []
    size = line.get("size")
    if size not in SIZES:
        problems.append(f"line: size must be one of {', '.join(SIZES)}")
    stages = line.get("stages") or []
    if not stages:
        problems.append("line: no stages")
        return problems
    if line.get("patrol") and not line.get("owner"):
        problems.append("line: a patrol needs an 'owner' who keeps the ledger")
    above = line.get("reports_to")
    index = {}
    for n, stage in enumerate(stages):
        sid = stage.get("id")
        if not sid or sid in index:
            problems.append(f"stage {n + 1}: missing or repeated id")
            continue
        if not stage.get("doer"):
            problems.append(f"stage {sid}: no doer")
        state = stage.get("state")
        if state is not None and state not in STATES:
            problems.append(f"stage {sid}: state must be one of {', '.join(STATES)}")
        if state == "blocked" and not stage.get("needs"):
            problems.append(f"stage {sid}: blocked without 'needs'; say what is missing and who supplies it")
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
        if above and who == above and kind != "human":
            problems.append(f"{where}: judged by {who}, the leader this line reports to; it reads the line, it does not judge it")
        made = forecasts(gate)
        if made is None:
            problems.append(f"{where}: eta must be a list of forecasts, each with ISO 8601 'at' and 'by'")
        elif any(b[0] < a[0] for a, b in zip(made, made[1:])):
            problems.append(f"{where}: eta forecasts out of order; forecasts are only appended")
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


def warnings(line, latest, now):
    found = []
    for gate in line.get("gates") or []:
        gid = gate.get("id")
        row = latest.get(gid) or {}
        decision = row.get("decision")
        if decision == "hold":
            recheck = parse_time(row.get("recheck"))
            if recheck and recheck < now:
                found.append(f"gate {gid}: hold past its recheck ({row['recheck']}); run the gate again or write a new Hold")
        if decision in PASSING or decision == "kill":
            continue
        made = forecasts(gate) or []
        if made and made[-1][1] < now:
            found.append(f"gate {gid}: past its eta ({made[-1][1].isoformat()}); ask for the thing, then add a forecast")
        later = 0
        for a, b in zip(made, made[1:]):
            later = later + 1 if b[1] > a[1] else 0
        if later >= 2:
            found.append(f"gate {gid}: forecast moved later {later} times in a row; the creeping forecast")
    return found


def eta_note(gate, row):
    made = forecasts(gate) or []
    decided = parse_time(row.get("at")) if row else None
    if not made or not decided or row.get("decision") not in PASSING:
        return ""
    late = (decided - made[-1][1]).total_seconds() / 3600
    return (f", eta first {made[0][1].isoformat()} last {made[-1][1].isoformat()}"
            f" ({len(made)} forecast{'s' if len(made) > 1 else ''}), decided {decided.isoformat()} ({late:+.1f} h)")


def snapshot(line, rows):
    gates = {}
    for row in rows:
        gid = str(row.get("gate"))
        count, _ = gates.get(gid, (0, None))
        gates[gid] = (count + 1, row.get("decision"))
    blocked = {
        str(s.get("id")): s.get("needs")
        for s in line.get("stages") or []
        if s.get("state") == "blocked"
    }
    return {"gates": {g: list(v) for g, v in gates.items()}, "blocked": blocked}


def wake_reasons(before, after, notes):
    # Overdue work (a hold past its recheck, a gate past its eta) wakes the owner on
    # every check until a new row or forecast clears it. A creeping forecast is a
    # standing pattern, so it wakes only when it first appears or grows.
    earlier = set((before or {}).get("warnings") or [])
    reasons = [n for n in notes if "creeping forecast" not in n or n not in earlier]
    if before is None:
        return reasons + ["first patrol: no earlier snapshot"]
    seen = before.get("gates") or {}
    for gid, (count, decision) in sorted(after["gates"].items()):
        if (seen.get(gid) or [0])[0] < count:
            reasons.append(f"gate {gid}: new decision ({decision})")
    was = before.get("blocked") or {}
    for sid, needs in sorted(after["blocked"].items()):
        if sid not in was:
            reasons.append(f"stage {sid}: blocked; needs {needs}")
        elif was[sid] != needs:
            reasons.append(f"stage {sid}: needs changed to {needs}")
    return reasons


def patrol(state_path, line, rows, notes):
    try:
        with open(state_path, encoding="utf-8") as handle:
            before = json.load(handle)
    except FileNotFoundError:
        before = None
    after = snapshot(line, rows)
    after["warnings"] = notes
    reasons = wake_reasons(before, after, notes)
    with open(state_path, "w", encoding="utf-8") as handle:
        json.dump(after, handle, sort_keys=True)
    for reason in reasons:
        print(f"WAKE: {reason}")
    return 3 if reasons else 0


def main(argv):
    args = list(argv[1:])
    now = datetime.now(timezone.utc)
    state_path = None
    if "--wake" in args:
        at = args.index("--wake")
        state_path = args[at + 1] if at + 1 < len(args) else None
        del args[at:at + 2]
        if not state_path:
            print("--wake needs a state file path")
            return 2
    if "--now" in args:
        at = args.index("--now")
        now = parse_time(args[at + 1]) if at + 1 < len(args) else None
        del args[at:at + 2]
        if now is None:
            print("--now needs an ISO 8601 time")
            return 2
    if len(args) not in (1, 2):
        print(__doc__.strip())
        return 2
    with open(args[0], encoding="utf-8") as handle:
        line = json.load(handle)
    rows = []
    if len(args) == 2:
        with open(args[1], encoding="utf-8") as handle:
            rows = [json.loads(text) for text in handle if text.strip()]
    problems = check_cards(line)
    latest = {}
    if rows:
        log_problems, latest = check_log(line, rows)
        problems += log_problems
    notes = warnings(line, latest, now)
    if problems:
        for problem in problems:
            print(f"PROBLEM: {problem}")
        for note in notes:
            print(f"WARN: {note}")
        return 1
    if state_path:
        return patrol(state_path, line, rows, notes)
    print(f"OK: {len(line.get('gates') or [])} gates, {len(rows)} decisions")
    for gate in line.get("gates") or []:
        row = latest.get(gate["id"])
        state = row["decision"] if row else "open"
        print(f"  {gate['id']} -> {gate['opens']}: {state} (card v{gate['version']}, judge {gate['judge']['who']}"
              f"{eta_note(gate, row)})")
    for note in notes:
        print(f"WARN: {note}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
