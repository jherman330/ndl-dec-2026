---
name: analyze-scene
description: Fill one approved scene card with dramatic analysis, reader effect, and ordered beats, keeping the source characters' real names. Use after scene cuts are approved and before literary scoring.
disable-model-invocation: true
---

# Analyze one scene

## Inputs

One scene whose `status` is `reviewed` or `approved` for its boundaries. Read the scene file and print only its source span.

## Capture

Purpose, point of view, participants, location, time, objectives, conflict, obstacles, stakes, outcome, state changes, plot progression, character development, worldbuilding, entry hook, exit hook, foreshadowing, and payoffs.

The reader block is inferred: knows at start, knows at end, wonders, feels, questions, expectations, and why the reader continues. Set `reader.confidence` to `inferred`.

Mark other claims `observed` or `inferred`. Copy `word_count` from the outline for the covered paragraphs. Do not invent the count.

## Beats

At least one ordered beat inside the scene file. `beat_type` is one of reveal, decision, reversal, confrontation, pursuit, reflection, arrival, departure, loss, gain, alliance, betrayal, setup, payoff, levity, exposition, recognition, or `other` with `beat_type_label`.

## Done

Required fields for a draft scene are filled, beats are ordered, and a run file exists. Set `status` to `draft`. Do not write the heatmap in this pass.
