---
name: extract-knowledge
description: Extract bios, articles, relationships, reader-question files, and the after-scene journal from enriched scenes. Use after enrich-scene. Does not rewrite scene cards, beats, or heatmaps, and does not write thread files.
disable-model-invocation: true
---

# Extract knowledge

## Inputs

One chapter whose scenes already have reader fields. Read those scene cards and their beats. Print a source span only when a claim depends on the wording.

Use only that chapter and the chapters already extracted. Do not fill a gap with a later chapter.

## Write

Under `references/homeland/knowledge/`:

- `bios/characters/<slug>.yaml` for a person, and `bios/monsters/<slug>.yaml` for a creature kind or an individual.
- `locations/`, `factions/`, or `articles/` for a place, a house, a practice, or a magic.
- `relationships/<slug>.yaml` for a bond that the chapter establishes or changes.
- `questions/<slug>.yaml` for a reader question whose scene entry is an object with `question_id`, `text`, and `state`. The file id is that `question_id`.
- `journal/<scene-slug>.yaml` for every scene in the chapter. `after` is the scene id.

A claim has `statement`, `confidence`, `stance`, and `sources`. `stance` is `fact`, `belief`, `intention`, `speculation`, or `contradicted`. `learned_in` is the scene where the reader learns it. `true_in` is the scene where it becomes true in the world, when that is a different scene.

`confidence: observed` means the text states it. `inferred` means the study is reading through a gap, a report, or a corrupted line.

A character's hope is an intention. A declaration the text does not confirm is a belief. A corrupted sentence is not repaired into a clean fact. Do not record a death the scenes do not show.

## Questions

Write a question file only for a structured scene question. Prose-string questions stay on the scene until a later enrichment. The file's `text` is the question text. Each event is the scene id and the state recorded on that scene. Append the event for a scene in this chapter. If that scene is already an event, leave the event. Leave events from other chapters as they are. Do not edit the scene.

## Journal

Each entry lists what is newly true, believed, or intended after that scene. The sequence of entries is how a later pass reconstructs the world at a scene.

Each change names a `domain`: `characters`, `knowledge`, `abilities`, `locations`, `world`, or `threads`. `characters` covers people and their relationships. `knowledge` is what a person knows. `abilities` covers abilities and possessions. `locations` is where the story is. `world` is a condition of the world. `threads` names a plot thread in `subject` and does not write a thread file.

`fact` is the state after the scene. `before` is the prior state when this chapter or an earlier journal already had one. Omit `before` when the scene introduces the state.

## Done

A run file exists. Leave scenes, beats, and heatmaps unchanged. Do not write thread files or technique notes in this pass. `draw-journeys` writes the arc threads after the chapters being studied have been extracted.
