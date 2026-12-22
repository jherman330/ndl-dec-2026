---
name: analyze-scene
description: Write a scene's summary and literary intent, and write that scene's beats in a separate file. Use after scene cuts are approved and before literary scoring. Keep the source characters' real names.
disable-model-invocation: true
---

# Analyze one scene

## Inputs

One scene whose `status` is `reviewed` or `approved` for its boundaries. Read the scene file and print only its source span.

## Scene

The scene file holds two statements and the link to its beats.

- `summary` says what the scene is, for navigation.
- `literary_intent` says why the scene exists in the story.
- `beats_id` names the beat file. Do not put beats in the scene file.

Copy `word_count` from the outline for the covered paragraphs. Do not invent the count. Mark `confidence` as `observed` or `inferred`.

## Beats

Write the beats in `references/homeland/design/beats/<scene-slug>.yaml`. The beats file sets `scene_id` to the scene.

The file holds one or many ordered beats. Each beat names who is in it and what happens. Name the actual event, even when the page withholds that truth from the reader. Do not put reader outcomes or literary purpose on a beat. `beat_type` is one of reveal, decision, reversal, confrontation, pursuit, reflection, arrival, departure, loss, gain, alliance, betrayal, setup, payoff, levity, exposition, recognition, or `other` with `beat_type_label`.

## Done

The scene has a summary, a literary intent, and a beats file linked both ways. A run file exists. Set `status` to `draft` on the scene and on the beats file. Do not write the heatmap in this pass.
