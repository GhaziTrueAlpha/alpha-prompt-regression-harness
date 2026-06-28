# Prompt Regression Harness with Fixture Grader

> Prompt edits often break output contracts silently, while paid model calls make CI slow and flaky. This local harness renders templated prompts, runs them through scripted local fixture providers, grades outputs with composable checks, and compares responses against a golden baseline. It produces CI-friendly Markdown or JSON reports with zero API keys required.

**Stack:** Gen AI

**Status:** v0.14.0 development checkpoint (2026-06-28)

## Recent checkpoints
- v0.9.0 (2025-06-17): prompt-harness: add max_chars, JSON key, and numeric tolerance graders
- v0.10.0 (2025-06-27): document prompt-harness: add suite loader and render-provide-grade runner implementation notes in DEVLOG
- v0.11.0 (2025-08-05): prompt-harness: add suite loader and render-provide-grade runner
- v0.12.0 (2025-08-13): expand prompt-harness: add Markdown and JSON report renderer plus first CLI run implementation notes in DEVLOG
- v0.13.0 (2026-06-24): prompt-harness: add Markdown and JSON report renderer plus first CLI run
- v0.14.0 (2026-06-28): outline prompt-harness: add golden baseline diffing, atomic baseline updates, and golden fixture...

## Next milestone
- v0.15.0: prompt-harness: add golden baseline diffing, atomic baseline updates, and golden fixture
