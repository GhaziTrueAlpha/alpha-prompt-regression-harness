# Prompt Regression Harness with Fixture Grader

> Prompt edits often break output contracts silently, while paid model calls make CI slow and flaky. This local harness renders templated prompts, runs them through scripted local fixture providers, grades outputs with composable checks, and compares responses against a golden baseline. It produces CI-friendly Markdown or JSON reports with zero API keys required.

**Stack:** Gen AI

**Status:** v0.12.0 development checkpoint (2025-08-13)

## Recent checkpoints
- v0.7.0 (2024-01-10): record prompt-harness: add core text and regex graders with result details implementation notes in DEVLOG
- v0.8.0 (2024-11-18): prompt-harness: add core text and regex graders with result details
- v0.9.0 (2025-06-17): prompt-harness: add max_chars, JSON key, and numeric tolerance graders
- v0.10.0 (2025-06-27): document prompt-harness: add suite loader and render-provide-grade runner implementation notes in DEVLOG
- v0.11.0 (2025-08-05): prompt-harness: add suite loader and render-provide-grade runner
- v0.12.0 (2025-08-13): expand prompt-harness: add Markdown and JSON report renderer plus first CLI run implementation notes in DEVLOG

## Next milestone
- v0.13.0: prompt-harness: add Markdown and JSON report renderer plus first CLI run
