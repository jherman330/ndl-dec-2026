---
name: enrich-scene
description: Add reader-experience fields to one analyzed scene. Use after analyze-scene, before literary scoring on a new chapter. Does not rewrite the description, the narrative intent, or the beat statements.
disable-model-invocation: true
---

# Enrich one scene

## Inputs

One scene that already has a description, a narrative intent, and a beats file. Read that scene card, its beats, and the question files already under the work. Print only that scene's source span.

## Scene

Add these fields to the scene front matter. Leave `description` and `narrative_intent` as they are.

- `pov` names whose perception controls the scene. Use `external` when the narration watches without entering a mind. Name each person when the scene cuts between minds.
- `scene_objective` says the concrete job the scene finishes. Do not restate `narrative_intent`.
- `reader_knowledge` lists what the reader is in a position to know by the end, including facts a character in the scene does not have.
- `reader_questions` lists what the reader is invited to wonder. Each item has `question_id`, `text`, and `state`. `state` is `introduced`, `reinforced`, `partially_answered`, or `resolved`. `question_id` is `references/homeland/knowledge/questions/<slug>`. Before coining an id, read the question files already under that work and reuse the id when this scene continues the same question. Keep the text from the scene that introduced it. A question still open at the end of the scene is not `resolved`.
- `reader_emotion_entering` is the feeling the reader is meant to have at the start of the scene.
- `reader_emotion_leaving` is the feeling the reader is meant to have at the end.
- `reader_emotion_transition` is the intended move between them. It may name a middle feeling the scene passes through, as in curiosity, then awe, then unease.
- These three are the reader's intended emotions. They are distinct from what a character feels, and distinct from the emotional-intensity score. Do not add `reader_emotion` on a new scene. Leave that line in place when a scene already has it.
- `transition` says how and why the chapter moves into the next scene. On a chapter's last scene, say what the ending hands to the next chapter.

## Beats

When a beat occupies a clear run of the scene's paragraphs, set `paragraph_start` and `paragraph_end` on that beat. Paragraph numbers are the chapter's numbers, the same series as the scene span. Leave both fields off when two beats share the same sentences. Do not change `beat_type`, `action`, `function`, or the other beat statements.

## Done

The scene has point of view, a scene objective, reader knowledge, reader questions with ids and states, the three emotional-intent fields, and a transition. A run file exists. Leave `status` unchanged. Do not write question files, the heatmap, bios, or threads in this pass. The question file is written later by `extract-knowledge`.

## Do not

Do not copy chapter prose into the scene file. Do not retell the scene in `scene_objective`.
