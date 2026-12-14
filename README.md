# Prompt Regression Harness with Fixture Grader

Prompt edits often break output contracts silently, while paid model calls make CI slow and flaky. This local harness renders templated prompts, runs them through scripted local fixture providers, grades outputs with composable checks, and compares responses against a golden baseline. It produces CI-friendly Markdown or JSON reports with zero API keys required.

**Stack:** Gen AI  
**Edition:** Public  
**Maintainer:** Alpha Insiders

## Features
- Strict template renderer for double-brace variables with clear missing or null variable errors
- Local FixtureProvider and CallableProvider options with validated per-case string responses
- Composable graders for contains, not_contains, exact, regex, max_chars, JSON keys, and numeric tolerance
- Golden baseline diffing and atomic baseline updates, plus Markdown/JSON reports and unittest coverage

## Quick start
```bash
Run python prompt_regression.py --suite fixtures/suite.json --responses fixtures/responses.json --format md to grade the bundled cases against fixtures/baseline.json. Add --update-baseline after intentional passing changes, or --format json --output report.json for CI. The CLI exits 1 on grade or baseline regressions and 2 on configuration errors. Run python -m unittest discover -s tests.
```

## Project layout
- `CHANGELOG.md`
- `LICENSE`
- `README.md`
- `VERSION`
- `docs/DEVLOG.md`
- `fixtures/baseline.json`
- `fixtures/responses.json`
- `fixtures/suite.json`
- `harness/__init__.py`
- `harness/graders.py`
- `harness/providers.py`
- `harness/report.py`
- `harness/runner.py`
- `harness/template.py`
- `prompt_regression.py`
- `tests/test_core.py`
- `tests/test_edge_cases.py`
- `tests/test_runner_cli.py`

## Versioning
This repository follows a versioned commit timeline: each commit in the history records a concrete milestone, starting from 0.1.0 up to v1.0.0. See `CHANGELOG.md` for the full release timeline.

## License
MIT © 2026 Alpha Insiders
