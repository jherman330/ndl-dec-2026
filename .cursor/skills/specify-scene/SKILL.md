---
name: specify-scene
description: Write or revise one original scene card, its beats, and its prescribed heatmap. Use when the author asks to specify, plan, or iterate a Book One scene before prose. Does not write prose, an observed heatmap, or a critique.
disable-model-invocation: true
---

# Specify one scene

## Inputs

One scene slug, and the spine point it serves. Read only the locks, bios, and world files that scene needs. Do not load a whole book. Do not open `references/homeland/`.

## Write

- Scene card at `domain/<world>/book1/scenes/<slug>.md`. Front matter holds the specification. The body repeats the description. Do not write prose.
- Beats at `domain/<world>/book1/beats/<slug>.yaml`, linked both ways.
- Prescribed heatmap at `domain/<world>/book1/heatmaps/<slug>.yaml`, `intent: prescribed`, rubric `fantasy.v1`.
- A question file for each new reader question, with `world_truth` when the answer is known and must stay off the page.

`origin` is `authored`. `status` is `draft`. Omit `chapter_id` and `source_spans` until prose is aligned to a chapter. Heatmap locators are the scene id. Do not invent paragraph ranges.

`reader_knowledge` is what the page will state. `reader_inference` is what the reader should conclude. `withhold` is what the scene must not reveal. A beat may set `reader_change` and leave `state_change` empty when only the reader moves.

## Done

Write `domain/<world>/book1/runs/<n>-specify-scene-<slug>.yaml` with `next_action` naming the author review. Validate. Stop. Do not call `write-scene`.
