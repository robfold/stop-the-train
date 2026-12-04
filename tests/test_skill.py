from pathlib import Path
import json
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "stop-the-train"
SKILL = SKILL_DIR / "SKILL.md"
SKILL_KO = SKILL_DIR / "SKILL.ko.md"
REFS = SKILL_DIR / "references"
GATE_CARD = REFS / "gate-card.md"
GATEKEEPERS = REFS / "gatekeepers.md"
DECISIONS = REFS / "decisions.md"
SOURCES = REFS / "sources.md"
TEAM = REFS / "team.md"
TEAM_LINE = SKILL_DIR / "assets" / "team-line.example.json"
TEAM_LOG = SKILL_DIR / "assets" / "team-transitions.example.jsonl"
SOURCES_KO = REFS / "sources.ko.md"
CHECKER = SKILL_DIR / "scripts" / "check_line.py"
LINE = SKILL_DIR / "assets" / "line.example.json"
LOG = SKILL_DIR / "assets" / "transitions.example.jsonl"
OPENAI_YAML = SKILL_DIR / "agents" / "openai.yaml"
README = ROOT / "README.md"
README_KO = ROOT / "README.ko.md"
LICENSE = ROOT / "LICENSE"
PLUGIN = ROOT / ".claude-plugin" / "plugin.json"
MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"


def read(path):
    return path.read_text(encoding="utf-8")


def headings(text, level):
    return re.findall(rf"(?m)^{'#' * level} \S", text)


def section(text, title):
    match = re.search(rf"(?ms)^## {re.escape(title)}\n(.*?)(?=^## |\Z)", text)
    return match.group(1) if match else ""


class StopTheTrainSkillTest(unittest.TestCase):
    def test_frontmatter_is_discoverable(self):
        """Given the skill metadata, when Claude reads the description, then it can distinguish stage gates from single checks and team handoffs."""
        text = read(SKILL)
        front = re.match(r"^---\n(.*?)\n---", text, re.S)
        self.assertIsNotNone(front)
        self.assertRegex(front.group(1), r"(?m)^name: stop-the-train$")
        self.assertRegex(front.group(1), r"(?m)^description: \S.+Use when .+")
        for phrase in ("Korean triggers", "스테이지게이트", "verify its result directly", "name the sender and recipient"):
            self.assertIn(phrase, front.group(1))
        self.assertNotIn("TODO", text)
        try:
            import yaml
        except ImportError:
            return
        data = yaml.safe_load(front.group(1))
        self.assertEqual(data["name"], "stop-the-train")

    def test_shape_matches_the_house_style(self):
        text = read(SKILL)
        self.assertIn("Agent work without gates fails in three ways:", text)
        self.assertEqual(
            re.findall(r"(?m)^## .+$", text),
            ["## Steps", "## Rules that hold at every size", "## Sources"],
        )
        steps = re.findall(r"(?m)^### (\d)\. ", text)
        self.assertEqual(steps, [str(n) for n in range(1, 8)])
        self.assertEqual(text.count("Gate:"), 7)

    def test_steps_carry_the_gate_mechanics(self):
        text = read(SKILL)
        for phrase in (
            "**lite**",
            "**full**",
            "**must-meet**",
            "**should-meet**",
            "makes a new version, and the gate runs again",
            "**fields**",
            "**machine**",
            "**human**",
            "right before every outward step",
            "never judges its gate",
            "one planted defect",
            "as the receiver, not as an admin",
            "A status sentence is not a deliverable.",
            "the exact artifact the gate checked",
            "**Go with conditions**",
            "what it waits for, who supplies it, when it is checked again",
            "The stage moves only through this row.",
            "check_line.py",
            "what the line cost and what it changed",
            "[team.md](references/team.md)",
            "Past nine workers under one leader, split off a sub-team.",
            "the ledger exists before the first stage is handed out",
        ):
            self.assertIn(phrase, text)

    def test_rules_cover_the_false_passes(self):
        rules = section(read(SKILL), "Rules that hold at every size")
        for phrase in (
            "**A gate that can only say Go is a station.**",
            "**The bar comes before the work.**",
            "**The doer does not judge.**",
            "**Things, not status.**",
            "**Promote what passed.**",
            "**Hold names its wait.**",
            "**Never route around a closed gate.**",
            "**People decide outward steps, as themselves.**",
            "**Sunk cost is not a reason.**",
            "**Gates add checks, not authority.**",
            "active permission rules",
        ):
            self.assertIn(phrase, rules)

    def test_references_hold_the_depth(self):
        expectations = {
            GATE_CARD: (
                "**rigid**",
                "**flexible**",
                "Name the source.",
                "Compare values, not presence.",
                "write version 2 and run the gate again",
                "| `none` |",
                "| `lite` |",
                "| `full` |",
            ),
            GATEKEEPERS: (
                "## Three kinds of gate",
                "Not the doer.",
                "Not only the first Go-giver.",
                "Not the same context.",
                "Same action, different identity.",
                "Deliverables first, decision second.",
                "## Break each gate once",
                "the gate is dead",
                "as the receiver or signed out",
            ),
            TEAM: (
                "## Size",
                "More than nine workers under one leader",
                "## Three roles",
                "only through the deliverables that passed the gate in front of its stage",
                "never both doer and judge for the same gate",
                "## The ledger",
                "**First act of a new team.**",
                "**A team that forms mid-work writes it on the spot.**",
                "Do not backdate rows.",
                "## Stage status",
                "`outcome`", "`output`", "`state`", "`needs`",
                "## Patrol",
                "a cheap check first and a wake second",
                "--wake patrol-state.json",
                "Wake the ledger owner only on a nonzero exit",
                "is a fallback for a harness that cannot run a script. It is not the default",
                "hold past its recheck",
                "past its eta",
                "Sends one line up",
                "It does not do stages or judge gates.",
                "## Forecasts",
                "moved later twice in a row",
                "## Teams of teams",
                "It does not write the team's cards or judge its gates.",
            ),
            DECISIONS: (
                "## The two questions",
                "A yes to the first and a no to the second is a Kill, not a Go.",
                "| **Hold** |",
                "never edited",
                "It does not copy the stage",
                "The creeping forecast.",
                "\"90 percent done.\"",
                "Sunk cost.",
                "Two kinds of error.",
                "## Kill it and keep it dead",
                "## Stop the line",
                "## After the last gate",
            ),
        }
        for path, phrases in expectations.items():
            text = read(path)
            for phrase in phrases:
                self.assertIn(phrase, text, f"{path.name}: {phrase}")

    def test_relative_links_resolve(self):
        files = [SKILL, SKILL_KO, *sorted(REFS.glob("*.md")), README, README_KO]
        for path in files:
            for target in re.findall(r"\]\(([^)\s]+)\)", read(path)):
                if target.startswith(("http://", "https://", "#")):
                    continue
                target = target.split("#", 1)[0]
                self.assertTrue((path.parent / target).exists(), f"{path.name}: {target}")

    def test_korean_skill_mirrors_the_english(self):
        english, korean = read(SKILL), read(SKILL_KO)
        self.assertFalse(korean.startswith("---"))
        self.assertTrue(korean.startswith("# Stop the Train (한국어)\n"))
        self.assertIn("에이전트가 읽는 정본은 [SKILL.md](SKILL.md)다.", korean)
        for level in (2, 3):
            self.assertEqual(len(headings(english, level)), len(headings(korean, level)), level)
        self.assertEqual(english.count("Gate:"), korean.count("관문:"))
        self.assertEqual(
            section(english, "Rules that hold at every size").count("\n- **"),
            section(korean, "어떤 크기에서도 지키는 규칙").count("\n- **"),
        )

    def test_korean_sources_mirror_the_english(self):
        english, korean = read(SOURCES), read(SOURCES_KO)
        for level in (2, 3):
            self.assertEqual(len(headings(english, level)), len(headings(korean, level)), level)
        self.assertEqual(english.count("\n| "), korean.count("\n| "))

    def test_sources_name_the_reading(self):
        text = read(SOURCES)
        practice = section(text, "Practice")
        self.assertIn("| Rule | What happened |", practice)
        self.assertIn("| Rule | Reason |", practice)
        reading = section(text, "Reading")
        self.assertIn("the authors do not make that claim", reading)
        for phrase in (
            "Jeffrey B. Schmidt",
            "Gate Decisions",
            "Robert G. Cooper",
            "PDMA Handbook",
            "Jez Humble and David Farley",
            "Continuous Delivery",
            "Johanna Rothman",
            "Manage Your Project Portfolio",
            "registered trademark",
        ):
            self.assertIn(phrase, reading)

    def test_examples_pass_the_checker(self):
        import subprocess
        import sys

        result = subprocess.run(
            [sys.executable, str(CHECKER), str(LINE), str(LOG)],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("OK: 2 gates, 3 decisions", result.stdout)

    def test_team_example_passes_the_checker(self):
        import subprocess
        import sys

        result = subprocess.run(
            [sys.executable, str(CHECKER), str(TEAM_LINE), str(TEAM_LOG), "--now", "2026-03-03T16:00:00Z"],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("OK: 4 gates, 4 decisions", result.stdout)

    def test_ui_metadata_invokes_the_skill(self):
        text = read(OPENAI_YAML)
        self.assertIn('display_name: "Stop the Train"', text)
        self.assertIn("$stop-the-train", text)

    def test_skill_stays_small(self):
        words = re.findall(r"\S+", read(SKILL))
        self.assertLessEqual(len(words), 1160)


class PublicSurfaceTest(unittest.TestCase):
    def test_public_files_exist(self):
        for path in (README, README_KO, LICENSE, PLUGIN, MARKETPLACE, SKILL_KO, SOURCES_KO, CHECKER, TEAM, TEAM_LINE, TEAM_LOG):
            self.assertTrue(path.is_file(), path)

    def test_readmes_share_the_promise_and_install_paths(self):
        english, korean = read(README), read(README_KO)
        self.assertIn("Put a gate before every stage of agent work", english)
        self.assertIn("에이전트 일의 단계마다 앞에 관문을 둡니다", korean)
        self.assertIn("## Teams", english)
        self.assertIn("## 팀 모드", korean)
        for text in (english, korean):
            for phrase in (
                "/plugin marketplace add robfold/stop-the-train",
                "/plugin install stop-the-train@stop-the-train",
                "npx skills add robfold/stop-the-train",
                "skills/stop-the-train",
                "$stop-the-train",
                "SKILL.ko.md",
                "check_line.py",
                "Jeffrey B. Schmidt",
                "Robert G. Cooper",
                "Continuous Delivery",
                "Johanna Rothman",
                "Stage-Gate®",
                "references/team.md",
                "team-line.example.json",
                "--now",
            ):
                self.assertIn(phrase, text)

    def test_plugin_manifests_name_this_repo(self):
        plugin = json.loads(read(PLUGIN))
        self.assertEqual(plugin["name"], "stop-the-train")
        self.assertEqual(plugin["version"], "0.2.1")
        self.assertEqual(plugin["license"], "MIT")
        self.assertEqual(plugin["repository"], "https://github.com/robfold/stop-the-train")
        market = json.loads(read(MARKETPLACE))
        self.assertEqual(market["name"], "stop-the-train")
        self.assertEqual(market["plugins"][0]["name"], "stop-the-train")
        self.assertEqual(market["plugins"][0]["source"], "./")

    def test_license_is_mit(self):
        text = read(LICENSE)
        self.assertIn("MIT License", text)
        self.assertIn("Copyright (c) 2026 Rob", text)

    def test_public_files_do_not_leak_private_lanes(self):
        private = ("Medi" + "builder", "Capi" + "tome", "Ob" + "liv", "Bea" + "monic", "Paper" + "clip")
        forbidden = re.compile(
            "/" + r"Users/|[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.(com|co\.kr|kr|net)|" + "|".join(private),
            re.IGNORECASE,
        )
        for path in ROOT.rglob("*"):
            if not path.is_file() or ".git" in path.parts or path.suffix == ".pyc":
                continue
            text = path.read_text(encoding="utf-8")
            self.assertIsNone(forbidden.search(text), path)


if __name__ == "__main__":
    unittest.main()
