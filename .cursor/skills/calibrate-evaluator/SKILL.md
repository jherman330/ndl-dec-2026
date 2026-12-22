---
name: calibrate-evaluator
description: Test whether a literary evaluator finds planted defects and leaves clean prose alone. Use when checking evaluator reliability, bias, or agreement with an author preference. Does not turn one preference into a universal rule.
disable-model-invocation: true
---

# Calibrate an evaluator

Read `tests/literary/fixtures.yaml`. For each fixture, apply the named evaluator's criteria to the fixture prose. Record whether the expected finding appeared and whether a clean control stayed clean.

Also record length bias and order bias when comparing two fixtures. An author preference may be logged as a preference. It does not become a rubric rule unless the author says so.

Write the result under `tests/literary/results/`. Do not edit the fixtures to make a run pass.
