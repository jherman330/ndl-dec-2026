---
name: specify-scene
description: Write or revise one original scene card and its prescribed heatmap. Use when the author asks to specify, plan, or iterate a Book One scene before prose. Does not write beats, prose, an observed heatmap, or a critique.
disable-model-invocation: true
---

# Specify one scene

## Inputs

One scene slug, and the spine point it serves. Read only the locks, bios, and world files that scene needs. Do not load a whole book. Do not open `references/homeland/`.

## Write

The slug starts with a three-digit order so the folders sort. The cold open, before Chapter One, is `000`. Chapter One starts at `100` and steps by 10: `100`, `110`, `120`. Chapter Two starts at `200`. A later insertion takes a free number, such as `105`. Use the same slug on the scene, the beats, and the heatmaps.

- Scene card at `domain/<world>/book1/scenes/<slug>/scene.yaml`. It holds literary intent, reader learning, reader wonder, and reader withhold when the scene needs it. Declare `cast.appearing` and `cast.impacting`, even when a list is empty. Cast is an expectation of who appears or materially affects the scene. It is not an allowlist of who may appear. Incidental people, creatures, and names may still be invented later. A cast entry needs `name`. Add `id` only when an established biography or other resolvable identity exists. Do not invent biographies for farmers, children, soldiers, or other incidental people. Record viewpoint familiarity as `personal`, `sight`, `reputation`, or `stranger`. Record `name_known` separately: knowing someone does not always mean knowing the name. Declare `dependencies` with `characters`, `locations`, `factions`, `entities`, and `artifacts`, even when a list is empty. Established appearing or impacting identities that have biographies belong in dependencies. A cast `id` still loads its biography if the dependency list omitted it. Use logical artifact ids where they exist, and stable slugs only when resolution is unambiguous. Propose optional structural `temporal_scope` when the book's initial worldstate names scopes. `temporal_scope` is continuity metadata, not literary direction. Do not write canonical or candidate prose in this pass. Do not store `word_count`.
- Prescribed heatmap at `domain/<world>/book1/scenes/<slug>/heatmap.yaml`, `intent: prescribed`, rubric `fantasy.v2`. Logical id remains `domain/<world>/book1/heatmaps/<slug>`.
- A question file for each new reader-wonder item, at `domain/<world>/book1/questions/`, with `world_truth` when the answer is known. `world_truth` is author knowledge. It is not a substitute for `reader_withhold`.
- Create only the scene directory and the files this pass needs. Do not create empty `evaluations/`, `runs/`, or observed-heatmap files.

`origin` is `authored`. `status` is `draft`. Set `act_id` to the draft act in `domain/<world>/book1/spine/` that the scene belongs to, when that act is known. Omit `chapter_id` and `source_spans` until prose is aligned to a chapter. Heatmap locators are the scene id. Do not invent paragraph ranges.

`literary_intent` is why the scene exists. `reader_learning` is what the reader should understand, not the event list. `reader_wonder` is intended curiosity. `reader_withhold` is an optional list of fictional truths that should not yet be explicitly revealed to the reader. Capture a withhold only when the author intends one. Write the truth itself, not a prohibition such as "do not name the dragon." `summary` is navigation metadata. `withhold`, `pov`, `transition`, and `author_requirements` remain available for older cards. Prefer `reader_withhold` for new reader-facing secrets. `pov`, `transition`, and `author_requirements` are narrow controls. Populate a control only when the scene needs it. Do not put physical progression on the scene. Beats are captured by `capture-beats`.

Fictional truth, author knowledge, and reader knowledge are distinct. Record the truth the author needs. Do not hide that truth from later authoring passes.

Keep an author-approved sentence exact in `author_requirements` or `required_text`. Do not paraphrase it into `reader_learning`.

## Done

Write `domain/<world>/book1/scenes/<slug>/runs/<n>-specify-scene-<slug>.yaml` with `next_action` naming the author review. Use the next unused book-wide run number. Validate. Stop. Do not call `write-scene`.
