import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from harness.graders import GraderError, grade_all, grade_one
from harness.providers import CallableProvider, FixtureProvider, ProviderError
from harness.runner import load_suite, run_suite
from harness.template import TemplateError, render


class CoreTests(unittest.TestCase):
    def test_template_renders_and_rejects_missing_null_or_blank(self):
        rendered = render("Ticket: {{ticket}} / Plan: {{ plan }}", {"ticket": "A-1", "plan": "refund"})
        self.assertEqual(rendered, "Ticket: A-1 / Plan: refund")
        with self.assertRaises(TemplateError):
            render("Hi {{name}}", {})
        with self.assertRaises(TemplateError):
            render("Hi {{name}}", {"name": None})
        with self.assertRaises(TemplateError):
            render("   ", {})

    def test_fixture_provider_returns_text_and_reports_missing_or_non_string(self):
        provider = FixtureProvider({"a": "hello"})
        self.assertEqual(provider.complete("ignored", {"id": "a"}), "hello")
        with self.assertRaises(ProviderError):
            provider.complete("ignored", {"id": "missing"})
        with self.assertRaises(ProviderError):
            FixtureProvider({"a": 123}).complete("x", {"id": "a"})
        self.assertEqual(CallableProvider(lambda prompt, case: prompt.upper()).complete("hi", {"id": "x"}), "HI")

    def test_basic_graders_and_invalid_regex(self):
        self.assertTrue(grade_one({"type": "contains", "value": "Refund"}, "Refund issued")["passed"])
        self.assertTrue(grade_one({"type": "not_contains", "value": "cannot help"}, "We can help")["passed"])
        self.assertTrue(grade_one({"type": "regex", "pattern": "A-\\d+"}, "Order A-1042")["passed"])
        self.assertFalse(grade_one({"type": "exact", "value": "yes"}, " no ")["passed"])
        with self.assertRaises(GraderError):
            grade_one({"type": "regex", "pattern": "["}, "x")
        with self.assertRaises(GraderError):
            grade_one({"value": "x"}, "x")

    def test_advanced_graders_and_validation(self):
        self.assertTrue(grade_one({"type": "max_chars", "value": 5}, "hello")["passed"])
        self.assertFalse(grade_one({"type": "max_chars", "value": 4}, "hello")["passed"])
        self.assertTrue(grade_one({"type": "json_keys", "keys": ["answer", "citations"]}, '{"answer": "x", "citations": []}')["passed"])
        self.assertFalse(grade_one({"type": "json_keys", "keys": ["answer"]}, "not json")["passed"])
        self.assertTrue(grade_one({"type": "numeric_tolerance", "value": 0.8, "tolerance": 0.05}, "0.83")["passed"])
        self.assertFalse(grade_one({"type": "numeric_tolerance", "value": 0.8, "tolerance": 0.01}, "abc")["passed"])
        with self.assertRaises(GraderError):
            grade_one({"type": "unknown"}, "x")
        with self.assertRaises(GraderError):
            grade_all([], "x")

    def test_load_suite_and_run_without_baseline(self):
        suite = load_suite(ROOT / "fixtures/suite.json")
        provider = FixtureProvider({"refund": "duplicate A-1042 refund in 3 business days", "shipping": "B-7712 arrives in 2 business days"})
        report = run_suite(suite, provider)
        self.assertEqual(report["summary"]["cases"], 2)
        self.assertEqual(report["summary"]["failed"], 0)
        self.assertFalse(report["summary"]["baseline_checked"])
        self.assertEqual(len(report["results"][0]["grades"]), 5)


if __name__ == "__main__":
    unittest.main()
