#!/usr/bin/env python3
"""Local-first prompt regression harness with fixture providers and baselines."""
import argparse
import sys
from pathlib import Path

from harness.graders import GraderError
from harness.providers import FixtureProvider, ProviderError
from harness.report import render_report
from harness.runner import SuiteError, load_baseline, load_suite, run_suite, write_baseline
from harness.template import TemplateError


def build_parser():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--suite", required=True, help="suite JSON path")
    parser.add_argument("--responses", required=True, help="local fixture provider responses JSON")
    parser.add_argument("--baseline", help="baseline JSON path (default: baseline.json next to the suite)")
    parser.add_argument("--update-baseline", action="store_true", help="write current passing outputs as the new baseline")
    parser.add_argument("--format", choices=("md", "json"), default="md")
    parser.add_argument("--output", help="write report to a file")
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    suite_path = Path(args.suite)
    baseline_path = Path(args.baseline) if args.baseline else suite_path.with_name("baseline.json")
    try:
        suite = load_suite(suite_path)
        provider = FixtureProvider.from_file(args.responses)
        baseline = None if args.update_baseline else load_baseline(baseline_path)
        report = run_suite(suite, provider, baseline=baseline)
    except (SuiteError, ProviderError, TemplateError, GraderError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if args.update_baseline:
        if report["summary"]["failed"] == 0:
            try:
                write_baseline(baseline_path, report)
            except OSError as exc:
                print(f"error: cannot write baseline {baseline_path}: {exc}", file=sys.stderr)
                return 2
        else:
            print("error: baseline not updated because grading failed", file=sys.stderr)
    text = render_report(report, args.format)
    if args.output:
        try:
            Path(args.output).write_text(text, encoding="utf-8")
        except OSError as exc:
            print(f"error: cannot write report {args.output}: {exc}", file=sys.stderr)
            return 2
    else:
        sys.stdout.write(text)
    return 0 if report["summary"]["failed"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
