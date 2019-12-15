# Prompt Regression Harness with Fixture Grader

> Prompt edits often break output contracts silently, while paid model calls make CI slow and flaky. This local harness renders templated prompts, runs them through scripted local fixture providers, grades outputs with composable checks, and compares responses against a golden baseline. It produces CI-friendly Markdown or JSON reports with zero API keys required.

**Stack:** Gen AI

**Status:** v0.2.0 development checkpoint (2019-12-15)

## Recent checkpoints
- v0.1.0 (2019-12-11): prompt-harness: scaffold CLI that loads suite and fixture response JSON
- v0.2.0 (2019-12-15): clarify prompt-harness: add support-reply suite fixtures and scripted local responses implementation notes...

## Next milestone
- v0.3.0: prompt-harness: add support-reply suite fixtures and scripted local responses
