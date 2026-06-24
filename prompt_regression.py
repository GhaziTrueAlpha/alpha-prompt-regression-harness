#!/usr/bin/env python3
"""Local-first prompt regression harness with fixture providers."""
import argparse
import sys
from pathlib import Path

from harness.graders import GraderError
from harness.providers import FixtureProvider, ProviderError
from harness.report import render_report
from harness.runner import SuiteError, load_suite, run_suite
from harness.template import TemplateError


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--suite", required=True)
    parser.add_argument("--responses", required=True)
    parser.add_argument("--format", choices=("md", "json"), default="md")
    parser.add_argument("--output")
    args = parser.parse_args(argv)
    try:
        report = run_suite(load_suite(args.suite), FixtureProvider.from_file(args.responses))
    except (SuiteError, ProviderError, TemplateError, GraderError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    text = render_report(report, args.format)
    if args.output:
        Path(args.output).write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)
    return 0 if report["summary"]["failed"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
