---
name: write-scene
description: Write prose for one original scene from the assembled creative brief. Use only when the author says the scene is ready and asks to generate or revise that scene's prose. Does not critique the prose or change the prescribed target.
disable-model-invocation: true
---

# Write one scene

## Gate

Run only when the author has said the scene card, beats, and prescribed heatmap are ready for prose. If that instruction is missing, stop and say `specify-scene` is the open pass.

## Inputs

Assemble the brief with `python -m ndl brief --scene <scene-id>`. On a revision, add `--revision`. Read that brief. Do not reopen the whole canon. Do not open `references/homeland/`. Do not read archived or rejected prose on a fresh generation.

Show the assembled brief to the author before writing if they asked to inspect it. The brief is the authoring context.

## Write

Narrative specifications describe intended outcomes and fictional events. They are not text to translate into prose. Literary execution belongs to this pass: dialogue, sensory detail, gesture, rhythm, atmosphere, and imagery, so long as they stay inside the approved direction and established truth.

Put the prose in the body of `domain/<world>/book1/scenes/<slug>.md`. Keep the front matter. Realize the beats. Do not copy beat wording onto the page. Do not explain a reader inference the events can carry. Do not convert a withhold into a sentence about what did not happen. Omit the forbidden thing. Keep every `author_requirements` sentence exact. Do not add canon. Do not change the prescribed heatmap.

Set `word_count` from the prose. Leave `chapter_id` and `source_spans` omitted until a chapter outline exists and the prose is aligned. Do not invent paragraph ranges.

## Done

Write `domain/<world>/book1/runs/<n>-write-scene-<slug>.yaml` with `next_action` naming the author review of the prose. Record that the brief was assembled, whether voice was loaded, and whether previous prose was included. Validate. Stop. Do not call `critique-scene` in this pass.
