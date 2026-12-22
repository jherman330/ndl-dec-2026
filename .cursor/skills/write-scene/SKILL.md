---
name: write-scene
description: Write prose for one original scene from its scene card, beats, and prescribed heatmap. Use only when the author says the card is ready and asks to generate or revise that scene's prose. Does not critique the prose or change the prescribed target.
disable-model-invocation: true
---

# Write one scene

## Gate

Run only when the author has said the scene card, beats, and prescribed heatmap are ready for prose. If that instruction is missing, stop and say `specify-scene` is the open pass.

## Inputs

Read the scene card, its beats file, its prescribed heatmap, the question files named on the card, and `domain/<world>/voice.md`. Do not reopen the whole canon. Do not open `references/homeland/`.

## Write

Put the prose in the body of `domain/<world>/book1/scenes/<slug>.md`. Keep the front matter. Follow the beats. Honor `withhold` and each question's `world_truth`. Do not add canon. Do not change the prescribed heatmap.

Set `word_count` from the prose. Leave `chapter_id` and `source_spans` omitted until a chapter outline exists and the prose is aligned. Do not invent paragraph ranges.

## Done

Write `domain/<world>/book1/runs/<n>-write-scene-<slug>.yaml` with `next_action` naming the author review of the prose. Validate. Stop. Do not call `critique-scene` in this pass.
