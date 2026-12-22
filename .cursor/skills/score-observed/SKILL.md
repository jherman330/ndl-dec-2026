---
name: score-observed
description: Write an observed heatmap from scene prose before comparing it with the prescribed heatmap. Use when evaluating how strongly narrative qualities are present. A high score is not a quality grade.
disable-model-invocation: true
---

# Score an observed heatmap

Read the rubric named by the prescribed heatmap, or `schemas/rubrics/fantasy.v2.yaml` when no prescribed heatmap exists, and the prose. Do not read the prescribed heatmap until the observed scores are written.

Write `domain/<world>/book1/scenes/<slug>/heatmap.observed.yaml` with `intent: observed` and the same rubric as the prescribed heatmap. The logical id is `domain/<world>/book1/heatmaps/<slug>-observed`. If that current observed file already exists, stop and do not overwrite it. Then read the prescribed heatmap and record discrepancies in the scene `evaluations/` directory. A discrepancy is a finding to investigate. An intentional contrast is not a defect. Do not force the prose toward a number. Do not rewrite a fantasy.v1 historical score onto fantasy.v2.

Until a chapter span exists, the locator is the scene id and the rationale quotes the passage. Keep the rationale short. Do not edit the prescribed heatmap.
