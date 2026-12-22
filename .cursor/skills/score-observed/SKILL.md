---
name: score-observed
description: Write an observed fantasy.v1 heatmap from scene prose before comparing it with the prescribed heatmap. Use when evaluating how strongly narrative qualities are present. A high score is not a quality grade.
disable-model-invocation: true
---

# Score an observed heatmap

Read `schemas/rubrics/fantasy.v1.yaml` and the prose. Do not read the prescribed heatmap until the observed scores are written.

Write `domain/<world>/book1/heatmaps/<slug>-observed.yaml` with `intent: observed`. Then read the prescribed heatmap and record discrepancies in `domain/<world>/book1/evaluations/<slug>-score-observed.md`. A discrepancy is a finding to investigate. An intentional contrast is not a defect. Do not force the prose toward a number.

Until a chapter span exists, the locator is the scene id and the rationale quotes the passage. Do not edit the prescribed heatmap.
