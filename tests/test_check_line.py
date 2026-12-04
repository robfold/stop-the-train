"""Break the checker on purpose: every planted defect must produce its PROBLEM line."""
from pathlib import Path
import copy
import json
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "stop-the-train"
CHECKER = SKILL_DIR / "scripts" / "check_line.py"
LINE = json.loads((SKILL_DIR / "assets" / "line.example.json").read_text(encoding="utf-8"))
ROWS = [
    json.loads(text)
    for text in (SKILL_DIR / "assets" / "transitions.example.jsonl").read_text(encoding="utf-8").splitlines()
    if text.strip()
]


def run(line, rows=None):
    with tempfile.TemporaryDirectory() as tmp:
        line_path = Path(tmp) / "line.json"
        line_path.write_text(json.dumps(line), encoding="utf-8")
        args = [sys.executable, str(CHECKER), str(line_path)]
        if rows is not None:
            log_path = Path(tmp) / "transitions.jsonl"
            log_path.write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")
            args.append(str(log_path))
        result = subprocess.run(args, capture_output=True, text=True)
    return result.returncode, result.stdout


def gate(line, gid):
    return next(g for g in line["gates"] if g["id"] == gid)


class CardChecksTest(unittest.TestCase):
    def assertProblem(self, line, fragment, rows=None):
        code, out = run(line, rows)
        self.assertEqual(code, 1, out)
        self.assertIn(fragment, out)

    def test_example_cards_pass(self):
        code, out = run(LINE)
        self.assertEqual(code, 0, out)
        self.assertIn("G1 -> review: open", out)

    def test_gate_without_must_meet(self):
        line = copy.deepcopy(LINE)
        gate(line, "G1")["must"] = []
        self.assertProblem(line, "gate G1: no must-meet criterion")

    def test_gate_without_deliverables(self):
        line = copy.deepcopy(LINE)
        gate(line, "G1")["deliverables"] = []
        self.assertProblem(line, "gate G1: no deliverables")

    def test_doer_judges_own_stage(self):
        line = copy.deepcopy(LINE)
        gate(line, "G2")["judge"] = {"kind": "human", "who": "agent:reviewer"}
        self.assertProblem(line, "the doer does not judge")

    def test_outward_stage_needs_a_human(self):
        line = copy.deepcopy(LINE)
        g = gate(line, "G2")
        g["judge"] = {"kind": "machine", "who": "script:preview-check"}
        g["planted_defect"] = {"input": "x", "result": "hold"}
        self.assertProblem(line, "is outward, so its judge must be human")

    def test_human_gate_inside_needs_a_reason(self):
        line = copy.deepcopy(LINE)
        g = gate(line, "G1")
        g["judge"] = {"kind": "human", "who": "person:editor"}
        self.assertProblem(line, "needs a 'subjective' reason")
        g["subjective"] = "tone of the notes is a judgement call"
        code, out = run(line)
        self.assertEqual(code, 0, out)

    def test_machine_gate_never_broken(self):
        line = copy.deepcopy(LINE)
        del gate(line, "G1")["planted_defect"]
        self.assertProblem(line, "not yet seen to stop a planted defect")

    def test_planted_defect_that_passed(self):
        line = copy.deepcopy(LINE)
        gate(line, "G1")["planted_defect"]["result"] = "go"
        self.assertProblem(line, "not yet seen to stop a planted defect")

    def test_outward_stage_without_gate(self):
        line = copy.deepcopy(LINE)
        line["gates"] = [g for g in line["gates"] if g["id"] != "G2"]
        self.assertProblem(line, "stage publish: outward stage has no gate")

    def test_full_line_missing_a_gate(self):
        line = copy.deepcopy(LINE)
        line["gates"] = [g for g in line["gates"] if g["id"] != "G1"]
        self.assertProblem(line, "full line needs a gate before every stage after the first")
        line["size"] = "lite"
        code, out = run(line)
        self.assertEqual(code, 0, out)

    def test_none_line_with_outward_stage(self):
        line = copy.deepcopy(LINE)
        line["size"] = "none"
        line["gates"] = []
        self.assertProblem(line, "outward stage on a line sized 'none'")

    def test_two_gates_on_one_stage(self):
        line = copy.deepcopy(LINE)
        extra = copy.deepcopy(gate(line, "G1"))
        extra["id"] = "G1b"
        line["gates"].append(extra)
        self.assertProblem(line, "stage review already has gate G1")


class LogChecksTest(unittest.TestCase):
    def assertProblem(self, rows, fragment, line=None):
        code, out = run(line or LINE, rows)
        self.assertEqual(code, 1, out)
        self.assertIn(fragment, out)

    def test_example_log_passes(self):
        code, out = run(LINE, ROWS)
        self.assertEqual(code, 0, out)
        self.assertIn("G2 -> publish: go-with-conditions", out)

    def test_hold_without_its_wait(self):
        rows = copy.deepcopy(ROWS)
        del rows[0]["recheck"]
        self.assertProblem(rows, "hold without 'recheck'")

    def test_go_without_evidence(self):
        rows = copy.deepcopy(ROWS)
        rows[1]["evidence"] = []
        self.assertProblem(rows, "go without evidence")

    def test_conditions_without_deadline(self):
        rows = copy.deepcopy(ROWS)
        del rows[2]["conditions"][0]["deadline"]
        self.assertProblem(rows, "each with a task and a deadline")

    def test_kill_without_reason(self):
        rows = copy.deepcopy(ROWS[:1])
        rows[0].update({"decision": "kill"})
        self.assertProblem(rows, "kill without a reason")

    def test_nothing_moves_after_kill(self):
        rows = copy.deepcopy(ROWS)
        rows[1] = {**rows[1], "decision": "kill", "reason": "the release was withdrawn"}
        self.assertProblem(rows, "nothing moves after a Kill")

    def test_gate_cannot_be_skipped(self):
        rows = copy.deepcopy(ROWS)
        rows[1]["decision"] = "hold"
        rows[1].update({"waits_for": "x", "from": "y", "recheck": "z"})
        self.assertProblem(rows, "G2 passed before G1 passed; gates cannot be skipped")

    def test_wrong_judge(self):
        rows = copy.deepcopy(ROWS)
        rows[2]["judge"] = "agent:writer"
        self.assertProblem(rows, "decided by 'agent:writer', but the card names 'person:maintainer'")

    def test_log_is_append_only(self):
        rows = copy.deepcopy(ROWS)
        rows[1]["at"] = "2026-03-01T09:00:00Z"
        self.assertProblem(rows, "the log is append-only")

    def test_changed_card_must_run_again(self):
        line = copy.deepcopy(LINE)
        gate(line, "G2")["version"] = 2
        self.assertProblem(ROWS, "card is now v2, last decided on v1; run the gate again", line=line)

    def test_unknown_decision(self):
        rows = copy.deepcopy(ROWS)
        rows[1]["decision"] = "approved"
        self.assertProblem(rows, "decision must be one of")


TEAM_LINE = json.loads((SKILL_DIR / "assets" / "team-line.example.json").read_text(encoding="utf-8"))
TEAM_ROWS = [
    json.loads(text)
    for text in (SKILL_DIR / "assets" / "team-transitions.example.jsonl").read_text(encoding="utf-8").splitlines()
    if text.strip()
]


def run_at(line, rows, now):
    with tempfile.TemporaryDirectory() as tmp:
        line_path = Path(tmp) / "line.json"
        line_path.write_text(json.dumps(line), encoding="utf-8")
        log_path = Path(tmp) / "transitions.jsonl"
        log_path.write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")
        result = subprocess.run(
            [sys.executable, str(CHECKER), str(line_path), str(log_path), "--now", now],
            capture_output=True, text=True,
        )
    return result.returncode, result.stdout


def stage(line, sid):
    return next(s for s in line["stages"] if s["id"] == sid)


class TeamChecksTest(unittest.TestCase):
    """Team mode: the ledger's status fields, forecasts, the patrol's warnings, and the leader above."""

    def assertProblem(self, line, fragment, rows=None):
        code, out = run_at(line, TEAM_ROWS if rows is None else rows, "2026-03-03T16:00:00Z")
        self.assertEqual(code, 1, out)
        self.assertIn(fragment, out)

    def test_example_team_line_passes(self):
        code, out = run_at(TEAM_LINE, TEAM_ROWS, "2026-03-03T16:00:00Z")
        self.assertEqual(code, 0, out)
        self.assertIn("OK: 4 gates, 4 decisions", out)
        self.assertIn("G4 -> publish: open", out)
        self.assertIn("eta first 2026-03-02T13:00:00+00:00 last 2026-03-02T15:00:00+00:00 (2 forecasts)", out)

    def test_unknown_stage_state(self):
        line = copy.deepcopy(TEAM_LINE)
        stage(line, "merge")["state"] = "almost done"
        self.assertProblem(line, "stage merge: state must be one of")

    def test_blocked_without_needs(self):
        line = copy.deepcopy(TEAM_LINE)
        del stage(line, "merge")["needs"]
        self.assertProblem(line, "stage merge: blocked without 'needs'")

    def test_patrol_without_owner(self):
        line = copy.deepcopy(TEAM_LINE)
        del line["owner"]
        self.assertProblem(line, "a patrol needs an 'owner'")

    def test_leader_above_does_not_judge(self):
        line = copy.deepcopy(TEAM_LINE)
        gate(line, "G2")["judge"]["who"] = "agent:program-lead"
        rows = copy.deepcopy(TEAM_ROWS)
        for row in rows:
            if row["gate"] == "G2":
                row["judge"] = "agent:program-lead"
        self.assertProblem(line, "the leader this line reports to; it reads the line, it does not judge it", rows)

    def test_malformed_eta(self):
        line = copy.deepcopy(TEAM_LINE)
        gate(line, "G4")["eta"] = "tomorrow"
        self.assertProblem(line, "gate G4: eta must be a list of forecasts")

    def test_eta_out_of_order(self):
        line = copy.deepcopy(TEAM_LINE)
        gate(line, "G4")["eta"].reverse()
        self.assertProblem(line, "gate G4: eta forecasts out of order")

    def test_creeping_forecast_warns(self):
        code, out = run_at(TEAM_LINE, TEAM_ROWS, "2026-03-03T16:00:00Z")
        self.assertEqual(code, 0, out)
        self.assertIn("WARN: gate G4: forecast moved later 2 times in a row; the creeping forecast", out)

    def test_past_eta_warns(self):
        code, out = run_at(TEAM_LINE, TEAM_ROWS, "2026-03-05T09:00:00Z")
        self.assertEqual(code, 0, out)
        self.assertIn("WARN: gate G4: past its eta", out)

    def test_hold_past_recheck_warns(self):
        rows = TEAM_ROWS[:2]
        code, out = run_at(TEAM_LINE, rows, "2026-03-02T15:30:00Z")
        self.assertEqual(code, 0, out)
        self.assertIn("WARN: gate G2: hold past its recheck (2026-03-02T15:00:00Z)", out)

    def test_hold_before_recheck_is_quiet(self):
        rows = TEAM_ROWS[:2]
        code, out = run_at(TEAM_LINE, rows, "2026-03-02T14:00:00Z")
        self.assertEqual(code, 0, out)
        self.assertNotIn("hold past its recheck", out)

    def test_now_needs_a_time(self):
        code, out = run_at(TEAM_LINE, TEAM_ROWS, "soon")
        self.assertEqual(code, 2, out)
        self.assertIn("--now needs an ISO 8601 time", out)



class WakeTest(unittest.TestCase):
    """The patrol's cheap check: wake the owner only when there is something to do."""

    NOW = "2026-03-03T16:00:00Z"

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.state = Path(self.tmp.name) / "state.json"

    def tearDown(self):
        self.tmp.cleanup()

    def wake(self, line, rows, now=NOW):
        folder = Path(self.tmp.name)
        (folder / "line.json").write_text(json.dumps(line), encoding="utf-8")
        (folder / "log.jsonl").write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")
        result = subprocess.run(
            [sys.executable, str(CHECKER), str(folder / "line.json"), str(folder / "log.jsonl"),
             "--now", now, "--wake", str(self.state)],
            capture_output=True, text=True,
        )
        return result.returncode, result.stdout

    def test_first_check_wakes_and_saves_a_snapshot(self):
        code, out = self.wake(TEAM_LINE, TEAM_ROWS)
        self.assertEqual(code, 3, out)
        self.assertIn("WAKE: first patrol", out)
        self.assertTrue(self.state.exists())

    def test_nothing_changed_stays_quiet(self):
        self.wake(TEAM_LINE, TEAM_ROWS)
        code, out = self.wake(TEAM_LINE, TEAM_ROWS)
        self.assertEqual((code, out), (0, ""))

    def test_new_decision_wakes(self):
        self.wake(TEAM_LINE, TEAM_ROWS[:3])
        code, out = self.wake(TEAM_LINE, TEAM_ROWS)
        self.assertEqual(code, 3, out)
        self.assertIn("WAKE: gate G3: new decision (go-with-conditions)", out)

    def test_new_block_and_changed_needs_wake(self):
        line = copy.deepcopy(TEAM_LINE)
        stage(line, "publish").update(state="working")
        self.wake(line, TEAM_ROWS)
        stage(line, "publish").update(state="blocked", needs="the editor's sign-off date")
        code, out = self.wake(line, TEAM_ROWS)
        self.assertEqual(code, 3, out)
        self.assertIn("WAKE: stage publish: blocked", out)
        stage(line, "publish")["needs"] = "a second reviewer"
        code, out = self.wake(line, TEAM_ROWS)
        self.assertIn("WAKE: stage publish: needs changed", out)

    def test_creeping_forecast_wakes_once(self):
        code, out = self.wake(TEAM_LINE, TEAM_ROWS)
        self.assertIn("creeping forecast", out)
        code, out = self.wake(TEAM_LINE, TEAM_ROWS)
        self.assertNotIn("creeping forecast", out)

    def test_overdue_work_wakes_every_check(self):
        self.wake(TEAM_LINE, TEAM_ROWS, "2026-03-05T09:00:00Z")
        code, out = self.wake(TEAM_LINE, TEAM_ROWS, "2026-03-05T09:00:00Z")
        self.assertEqual(code, 3, out)
        self.assertIn("WAKE: gate G4: past its eta", out)
        code, out = self.wake(TEAM_LINE, TEAM_ROWS[:2], "2026-03-02T15:30:00Z")
        self.assertIn("hold past its recheck", out)

    def test_broken_ledger_is_a_problem_not_quiet(self):
        line = copy.deepcopy(TEAM_LINE)
        stage(line, "merge").pop("needs")
        code, out = self.wake(line, TEAM_ROWS)
        self.assertEqual(code, 1, out)
        self.assertIn("PROBLEM:", out)

    def test_wake_needs_a_state_path(self):
        result = subprocess.run(
            [sys.executable, str(CHECKER), str(SKILL_DIR / "assets" / "team-line.example.json"), "--wake"],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("--wake needs a state file path", result.stdout)


if __name__ == "__main__":
    unittest.main()
