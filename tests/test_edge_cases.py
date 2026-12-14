import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from harness.providers import FixtureProvider
from harness.runner import SuiteError, load_baseline, load_suite, run_suite, write_baseline
from harness.template import TemplateError


def write_json(path, payload):
    path.write_text(json.dumps(payload), encoding="utf-8")


class EdgeTests(unittest.TestCase):
    def test_load_suite_rejects_duplicate_ids_bad_vars_and_empty_graders(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            payloads = {
                "dup.json": {"template": "{{x}}", "cases": [
                    {"id": "a", "vars": {"x": 1}, "graders": [{"type": "contains", "value": "1"}]},
                    {"id": "a", "vars": {"x": 1}, "graders": [{"type": "contains", "value": "1"}]},
                ]},
                "vars.json": {"template": "{{x}}", "cases": [{"id": "a", "vars": [], "graders": [{"type": "contains", "value": "1"}]}]},
                "graders.json": {"template": "{{x}}", "cases": [{"id": "a", "vars": {"x": 1}, "graders": []}]},
                "template.json": {"template": "  ", "cases": []},
            }
            for name, payload in payloads.items():
                target = root / name
                write_json(target, payload)
                with self.assertRaises(SuiteError):
                    load_suite(target)

    def test_missing_template_variable_and_baseline_edge_cases(self):
        missing_suite = {"name": "tiny", "template": "Hello {{name}}", "cases": [{"id": "a", "vars": {}, "graders": [{"type": "contains", "value": "Hello"}]}]}
        with self.assertRaises(TemplateError):
            run_suite(missing_suite, FixtureProvider({"a": "Hello"}))
        ok_suite = {"name": "tiny", "template": "Hello {{name}}", "cases": [{"id": "a", "vars": {"name": "Ada"}, "graders": [{"type": "contains", "value": "Ada"}]}]}
        report = run_suite(ok_suite, FixtureProvider({"a": "Hello Ada"}), baseline={})
        self.assertEqual(report["results"][0]["baseline"]["status"], "missing")
        self.assertFalse(report["results"][0]["passed"])
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad-baseline.json"
            path.write_text("[1, 2]", encoding="utf-8")
            with self.assertRaises(SuiteError):
                load_baseline(path)
            target = Path(tmp) / "baseline.json"
            write_baseline(target, report)
            self.assertEqual(json.loads(target.read_text(encoding="utf-8")), {"a": "Hello Ada"})

    def test_cli_missing_response_and_failed_baseline_update_guard(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            responses = root / "responses.json"
            write_json(responses, {"other": "x"})
            baseline = root / "baseline.json"
            proc = subprocess.run([sys.executable, str(ROOT / "prompt_regression.py"), "--suite", str(ROOT / "fixtures/suite.json"), "--responses", str(responses), "--baseline", str(baseline)], capture_output=True, text=True, cwd=ROOT)
            self.assertEqual(proc.returncode, 2)
            self.assertIn("no fixture response", proc.stderr)
            bad = root / "bad_responses.json"
            write_json(bad, {"refund": "refund in 3 business days for A-1042", "shipping": "B-7712 arrives in 2 business days"})
            proc2 = subprocess.run([sys.executable, str(ROOT / "prompt_regression.py"), "--suite", str(ROOT / "fixtures/suite.json"), "--responses", str(bad), "--baseline", str(baseline), "--update-baseline"], capture_output=True, text=True, cwd=ROOT)
            self.assertEqual(proc2.returncode, 1)
            self.assertFalse(baseline.exists())
            self.assertIn("baseline not updated", proc2.stderr)


if __name__ == "__main__":
    unittest.main()
