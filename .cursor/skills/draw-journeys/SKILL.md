---
name: draw-journeys
description: Write one arc thread per person who changes, using bios already extracted from a reference book. Use after extract-knowledge for the chapters being studied. Does not add claims. The bios and arcs are the handoff for forward engineering.
disable-model-invocation: true
---

# Draw journeys

## Inputs

The bios under `references/homeland/knowledge/bios/`. The outline, for chapter order. The scene cards, for each scene's `order` inside its chapter. Do not load the novel. Do not open a scene card except to read `chapter_id` and `order`.

Run this once, after `extract-knowledge` has been finished for the chapters being studied. A journey may use every extracted chapter. It may not invent a change from a chapter that has no bio claim.

## A step

Sort each bio's claims by chapter `book_order`, then by the scene's `order`. `learned_in` is the scene. Use `true_in` as the scene id when the world changes in a different scene from the one where the reader learns it.

Keep a claim only when the person is different after it: a new or lost ability, a new intention, a belief that is contradicted, a choice, a wound, a death the bio already records, or a role they take or refuse. Drop a claim that only names them, places them, or repeats a fact already stepped.

The statement and the stance are copied from the bio claim. Do not rewrite a claim into a cleaner change. Do not add a change that is not on the bio.

A person with fewer than two steps does not get an arc. The bio is enough.

## Write

One file, `references/homeland/design/threads/<bio-slug>.yaml`:

- `type: thread`
- `thread_kind: arc`
- `work: references/homeland/work`
- `status: draft`
- `bio_ids` is the bio id
- `steps` is the kept claims in reading order. Each step has `scene_id`, `statement`, and `stance`
- `scene_ids` is those scene ids, in the same order
- `setup_id` is the first scene. `payoff_id` is the last
- `title` names the person and the change, in a few words
- `summary` is one sentence naming the first state and the last state

The id is the path without the extension. Do not edit the bios, the scenes, the journals, or the heatmaps. Do not write a plot thread, a mystery thread, or a technique note in this pass.

Write one run file, `skill: draw-journeys`, `status: completed` or `partial`, listing the arcs written. Then run `python -m ndl validate`.

## Forward engineering

A new book is handed bios and arc threads in this shape. The author supplies both. A scene is written to cause a step that is already on an arc. Do not invent a step, and do not reorder the steps to match a reference book's plot. A reference book's arcs show how a change is spaced. They are not the plot.
