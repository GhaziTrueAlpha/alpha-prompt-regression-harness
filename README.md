# Prompt Regression Harness with Fixture Grader

> Prompt edits often break output contracts silently, while paid model calls make CI slow and flaky. This local harness renders templated prompts, runs them through scripted local fixture providers, grades outputs with composable checks, and compares responses against a golden baseline. It produces CI-friendly Markdown or JSON reports with zero API keys required.

**Stack:** Gen AI

**Status:** v0.5.0 development checkpoint (2021-12-26)

## Recent checkpoints
- v0.1.0 (2019-12-11): prompt-harness: scaffold CLI that loads suite and fixture response JSON
- v0.2.0 (2019-12-15): clarify prompt-harness: add support-reply suite fixtures and scripted local responses implementation notes...
- v0.3.0 (2020-01-14): prompt-harness: add support-reply suite fixtures and scripted local responses
- v0.4.0 (2021-12-18): prompt-harness: add strict double-brace template renderer
- v0.5.0 (2021-12-26): document prompt-harness: add fixture-backed and callable local model providers implementation notes in DEVLOG

## Next milestone
- v0.6.0: prompt-harness: add fixture-backed and callable local model providers
