---
name: evaluate-prose
description: Score prose quality independently of heatmap intensity and plot correctness. Use when evaluating how well an original scene is written. Marks a dimension not applicable when the scene does not use it.
disable-model-invocation: true
---

# Evaluate prose quality

Read `schemas/rubrics/prose-quality.v1.yaml`, the scene prose, and `domain/<world>/voice.md`. Voice is an author preference. Label a voice mismatch `preferential` unless it also breaks clarity or viewpoint.

Score only applicable dimensions. No dialogue means dialogue is `not_applicable`, with no numeric value. No figurative language is `not_applicable`.

Write `domain/<world>/book1/evaluations/<slug>-evaluate-prose.md`. Every applicable score needs a quoted passage. Do not average the scores. Do not treat a heatmap value as a quality score.
