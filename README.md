# Prompt Regression Harness with Fixture Grader

> Prompt edits often break output contracts silently, while paid model calls make CI slow and flaky. This local harness renders templated prompts, runs them through scripted local fixture providers, grades outputs with composable checks, and compares responses against a golden baseline. It produces CI-friendly Markdown or JSON reports with zero API keys required.

**Stack:** Gen AI

**Status:** v0.19.0 development checkpoint (2026-11-20)

## Recent checkpoints
- v0.14.0 (2026-06-28): outline prompt-harness: add golden baseline diffing, atomic baseline updates, and golden fixture...
- v0.15.0 (2026-09-15): prompt-harness: add golden baseline diffing, atomic baseline updates, and golden fixture
- v0.16.0 (2026-10-13): prompt-harness: add template, provider, grader, and suite tests
- v0.17.0 (2026-10-20): document prompt-harness: add baseline diff, update-baseline, and CLI integration tests implementation...
- v0.18.0 (2026-11-08): prompt-harness: add baseline diff, update-baseline, and CLI integration tests
- v0.19.0 (2026-11-20): prepare prompt-harness: add edge-case tests for suite validation, missing baselines, and update guards...

## Next milestone
- v1.0.0: prompt-harness: add edge-case tests for suite validation, missing baselines, and update guards
