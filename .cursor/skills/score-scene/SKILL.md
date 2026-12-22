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
- eleven scores, integers 0 through 10, one for each dimension in `fantasy.v1`

Each score has `dimension`, `value`, `rationale`, `locator` (`<chapter-id>#p<start>-p<end>`), and `confidence` of high, medium, or low. The rationale says what that level of presence does for the reader. A quiet scene may score low on action and high on emotion.

`character_development` is how much a person changes. `character_revelation` is how much the reader's understanding of a person changes. A scene can reveal a nature that was already there and still score low on development. Score them apart. `emotional_intensity` is how strongly feeling is present. Observed reader feeling, when recorded, lives under the scene's `observed` block and is not a heatmap score.

A score with no locator is invalid. Set `status` to `draft`. Do not edit the scene card in this pass.
