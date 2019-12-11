#!/usr/bin/env python3
"""Local-first prompt regression harness with fixture providers and baselines."""
import argparse
import json
from pathlib import Path


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--suite", required=True)
    parser.add_argument("--responses", required=True)
    args = parser.parse_args(argv)
    try:
        suite = json.loads(Path(args.suite).read_text(encoding="utf-8"))
        responses = json.loads(Path(args.responses).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise SystemExit(f"error: cannot read fixture: {exc}")
    cases = suite.get("cases", []) if isinstance(suite, dict) else []
    name = suite.get("name", "unnamed") if isinstance(suite, dict) else "invalid"
    print(f"loaded suite {name} with {len(cases)} case(s) and {len(responses)} fixture response(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
