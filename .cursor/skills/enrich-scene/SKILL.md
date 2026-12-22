---
name: enrich-scene
description: Add reader learning and reader wonder to one analyzed scene. Use after analyze-scene, before literary scoring on a new chapter. Does not rewrite the summary, the literary intent, or the beat statements.
disable-model-invocation: true
---

# Enrich one scene

## Inputs

One scene that already has a summary, a literary intent, and a beats file. Read that scene card, its beats, and the question files already under the work. Print only that scene's source span.

## Scene

Add these fields to the scene front matter. Leave `summary` and `literary_intent` as they are.

- `pov` names whose perception controls the scene. Use `external` when the narration watches without entering a mind. Name each person when the scene cuts between minds.
- `reader_learning` lists what the reader is in a position to understand by the end, including understanding a character in the scene does not have. Do not restate the beat chronology.
- `reader_wonder` lists what the reader is invited to wonder. Each item has `question_id`, `text`, and `state`. `state` is `introduced`, `reinforced`, `partially_answered`, or `resolved`. `question_id` is `references/homeland/knowledge/questions/<slug>`. Before coining an id, read the question files already under that work and reuse the id when this scene continues the same question. Keep the text from the scene that introduced it. A question still open at the end of the scene is not `resolved`.
- `reader_withhold` lists fictional truths the page does not yet explicitly reveal. Record the truth, not a writing instruction. Omit the field when the scene withholds nothing.
- Observed reader feeling, when recorded, goes under `observed`: `reader_emotion_entering`, `reader_emotion_leaving`, and `reader_emotion_transition`. These are observations from the page, not a second literary intent. Do not add `reader_emotion` on a new scene. Leave that line under `observed` when a scene already has it.
- `transition` says how and why the chapter moves into the next scene. On a chapter's last scene, say what the ending hands to the next chapter.

These extracted observations do not become author-approved intent.

## Beats

When a beat occupies a clear run of the scene's paragraphs, set `paragraph_start` and `paragraph_end` on that beat. Paragraph numbers are the chapter's numbers, the same series as the scene span. Leave both fields off when two beats share the same sentences. Do not change `beat_type` or `action`.

## Done

The scene has point of view, reader learning, reader wonder with ids and states, observed reader feeling when it can be read from the page, and a transition. A run file exists. Leave `status` unchanged. Do not write question files, the heatmap, bios, or threads in this pass. The question file is written later by `extract-knowledge`.

## Do not

Do not copy chapter prose into the scene file. Do not retell the scene in `literary_intent`.
