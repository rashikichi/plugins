import contextlib
import copy
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "plugins/software-architect/skills/software-architect/scripts"))
import check_decision  # noqa: E402


def scores(table, kind="command"):
    ev = {"command": {"kind": "command", "run": "x", "output": "y"}}.get(kind, {"kind": kind, "note": "n"})
    return [{"option": o, "driver": d, "perspective": p, "score": s, "evidence": dict(ev)}
            for (o, d), s in table.items() for p in ("change", "operations")]


BASE = {
    "question": "How do we send webhooks?",
    "method": "workflow",
    "constraints": [{"id": "one-vm"}],
    "drivers": [
        {"id": "durable", "rank": 1, "scenario": "provider down", "measure": "all sent within 2 hours"},
        {"id": "simple", "rank": 2, "scenario": "new developer", "measure": "1 process to run"},
    ],
    "options": [
        {"id": "inline", "name": "Inline", "statusQuo": True},
        {"id": "outbox", "name": "Outbox"},
        {"id": "kafka", "name": "Kafka", "violates": ["one-vm"]},
    ],
    "scores": scores({("inline", "durable"): 1, ("inline", "simple"): 5, ("outbox", "durable"): 5, ("outbox", "simple"): 4}),
    "choice": "outbox",
    "checks": [{"driver": "durable", "run": "true"}, {"driver": "simple", "metric": "processes <= 2"}],
    "reopenWhen": ["a 3rd consumer appears"],
}


class CheckDecision(unittest.TestCase):
    def run_record(self, change=lambda r: None, *flags):
        rec = copy.deepcopy(BASE)
        change(rec)
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "app.py").write_text("def send():\n    post(url)\n")
            path = Path(d) / "decision.json"
            path.write_text(json.dumps(rec))
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = check_decision.main([str(path), "--root", d, *flags])
        return code, out.getvalue()

    def test_sound_decision_passes_and_names_what_it_gives_up(self):
        code, out = self.run_record()
        self.assertEqual(code, 0, out)
        self.assertIn("Gives up: simple. Better there: Inline.", out)
        self.assertIn("Eliminated: Kafka violates one-vm.", out)

    def test_report_does_not_depend_on_score_order(self):
        self.assertEqual(self.run_record(), self.run_record(lambda r: r["scores"].reverse()))

    def test_blocking_problems_fail(self):
        cases = {
            "violates a constraint": lambda r: r.update(choice="kafka"),
            "does not have the highest total": lambda r: r.update(choice="inline"),
            "No option is marked statusQuo": lambda r: r["options"][0].pop("statusQuo"),
            "durable has no number": lambda r: r["drivers"][0].update(measure="fast"),
            "simple has no check": lambda r: r["checks"].pop(),
            "No reopenWhen condition": lambda r: r.update(reopenWhen=["when it hurts"]),
            "fewer than two perspectives": lambda r: r["scores"].pop(),
            "Fewer than two options": lambda r: r["options"][0].update(violates=["one-vm"]),
        }
        for message, change in cases.items():
            with self.subTest(message):
                code, out = self.run_record(change)
                self.assertEqual(code, 1, out)
                self.assertIn(message, out)

    def test_dominated_choice_fails_even_with_an_override(self):
        def change(r):
            r["scores"] = scores({("inline", "durable"): 5, ("inline", "simple"): 5, ("outbox", "durable"): 5, ("outbox", "simple"): 4})
            r["override"] = "we like it"
        code, out = self.run_record(change)
        self.assertEqual(code, 1, out)
        self.assertIn("Inline is at least as good on every driver", out)

    def test_override_with_a_reason_is_fragile(self):
        code, out = self.run_record(lambda r: r.update(choice="inline", override="ships today"))
        self.assertEqual(code, 2, out)
        self.assertIn("Override: ships today", out)

    def test_result_that_rests_on_an_assumption_is_fragile(self):
        def change(r):
            r["scores"][4]["evidence"] = r["scores"][5]["evidence"] = {"kind": "assumption", "note": "n"}
        code, out = self.run_record(change)
        self.assertEqual(code, 2, out)
        self.assertIn("Sensitive to outbox/durable: 5 could be 1", out)

    def test_perspectives_from_one_agent_are_fragile(self):
        code, out = self.run_record(lambda r: r.update(method="alone"))
        self.assertEqual(code, 2, out)
        self.assertIn("not independent", out)

    def test_result_that_rests_on_the_ranking_is_fragile(self):
        def change(r):
            r["scores"] = scores({("inline", "durable"): 2, ("inline", "simple"): 5, ("outbox", "durable"): 4, ("outbox", "simple"): 2})
        code, out = self.run_record(change)
        self.assertEqual(code, 2, out)
        self.assertIn("Ranking simple above durable changes the result to Inline.", out)

    def test_quoted_evidence_must_be_in_the_file(self):
        def cite(path, quote):
            return lambda r: r["scores"][0].update(evidence={"kind": "file", "path": path, "quote": quote})
        self.assertEqual(self.run_record(cite("app.py", "def send(): post(url)"))[0], 0)
        for path, quote in (("app.py", "def receive()"), ("gone.py", "x"), ("../etc/passwd", "root")):
            with self.subTest(path):
                self.assertEqual(self.run_record(cite(path, quote))[0], 1)

    def test_commands_run_only_on_request(self):
        def change(r):
            r["checks"][0]["run"] = "exit 7"
        self.assertEqual(self.run_record(change)[0], 0)
        code, out = self.run_record(change, "--run")
        self.assertEqual(code, 1)
        self.assertIn("exit 7", out)

    def test_malformed_record_is_reported_not_raised(self):
        for change in (
            lambda r: r["drivers"][1].update(rank=1),
            lambda r: r["scores"][0].update(score=6),
            lambda r: r["scores"][0].update(option="nope"),
            lambda r: r["scores"][0].update(evidence={"kind": "file", "path": "app.py"}),
            lambda r: r.pop("choice"),
            lambda r: r.pop("method"),
            lambda r: r.update(options=["inline"]),
            lambda r: r.update(checks=["x"]),
        ):
            code, out = self.run_record(change)
            self.assertEqual(code, 3, out)
            self.assertTrue(out.startswith("UNREADABLE"))


if __name__ == "__main__":
    unittest.main()
