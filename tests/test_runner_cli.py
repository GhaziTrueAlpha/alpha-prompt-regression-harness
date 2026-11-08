import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from harness.providers import CallableProvider
from harness.runner import load_suite, run_suite


class RunnerCliTests(unittest.TestCase):
    def test_baseline_match_and_changed_output_fail(self):
        suite = load_suite(ROOT / "fixtures/suite.json")
        responses = json.loads((ROOT / "fixtures/responses.json").read_text(encoding="utf-8"))
        baseline = json.loads((ROOT / "fixtures/baseline.json").read_text(encoding="utf-8"))
        provider = CallableProvider(lambda prompt, case: responses[case["id"]])
        matching = run_suite(suite, provider, baseline=baseline)
        self.assertEqual(matching["summary"]["failed"], 0)
        self.assertEqual(matching["results"][0]["baseline"]["status"], "match")
        changed = run_suite(suite, CallableProvider(lambda prompt, case: responses[case["id"]] + " Extra."), baseline=baseline)
        self.assertEqual(changed["summary"]["failed"], 2)
        self.assertEqual(changed["results"][0]["baseline"]["status"], "changed")

    def test_bundled_fixtures_cli_passes_and_reports_json(self):
        proc = subprocess.run([sys.executable, str(ROOT / "prompt_regression.py"), "--suite", str(ROOT / "fixtures/suite.json"), "--responses", str(ROOT / "fixtures/responses.json"), "--format", "json"], capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        report = json.loads(proc.stdout)
        self.assertEqual(report["summary"]["suite"], "support-reply-suite")
        self.assertEqual(report["summary"]["passed"], 2)
        self.assertTrue(report["summary"]["baseline_checked"])

    def test_update_baseline_writes_current_outputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            baseline = Path(tmp) / "baseline.json"
            proc = subprocess.run([sys.executable, str(ROOT / "prompt_regression.py"), "--suite", str(ROOT / "fixtures/suite.json"), "--responses", str(ROOT / "fixtures/responses.json"), "--baseline", str(baseline), "--update-baseline", "--format", "json"], capture_output=True, text=True, cwd=ROOT)
            self.assertEqual(proc.returncode, 0, proc.stderr)
            data = json.loads(baseline.read_text(encoding="utf-8"))
            self.assertEqual(sorted(data.keys()), ["refund", "shipping"])
            rerun = subprocess.run([sys.executable, str(ROOT / "prompt_regression.py"), "--suite", str(ROOT / "fixtures/suite.json"), "--responses", str(ROOT / "fixtures/responses.json"), "--baseline", str(baseline), "--format", "json"], capture_output=True, text=True, cwd=ROOT)
            self.assertEqual(rerun.returncode, 0, rerun.stderr)
            self.assertEqual(json.loads(rerun.stdout)["summary"]["failed"], 0)


if __name__ == "__main__":
    unittest.main()
