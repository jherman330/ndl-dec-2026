---
name: score-scene
description: Score one analyzed scene on the fantasy.v1 presence scale and write an observed heatmap. Use in a fresh pass after analyze-scene. High scores mean the dimension is strongly present, not that the scene is better.
disable-model-invocation: true
---

# Score one scene

Start clean. Read `schemas/rubrics/fantasy.v1.yaml`, the scene card, and the same source span. Do not reuse the analysis chat as the authority.

Write `references/homeland/design/heatmaps/<scene-slug>.yaml`:

- `type: heatmap`
- `intent: observed`
- `rubric: fantasy.v1`
- `scene_id` pointing at the scene
- ten scores, integers 0 through 10

Each score has `dimension`, `value`, `rationale`, `locator` (`<chapter-id>#p<start>-p<end>`), and `confidence` of high, medium, or low. The rationale says what that level of presence does for the reader. A quiet scene may score low on action and high on emotion.

A score with no locator is invalid. Set `status` to `draft`. Do not edit the scene card in this pass.
