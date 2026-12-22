---
name: evaluate-intent
description: Compare scene prose with literary intent, reader learning, reader wonder, reader withhold, beats, and author requirements. Use when evaluating whether generated prose achieved the intended experience. Does not require the prose to repeat specification wording.
disable-model-invocation: true
---

# Evaluate narrative intent

Read `schemas/rubrics/intent.v2.yaml`, the scene card, the beats, and the prose.

Write the evaluation under `domain/<world>/book1/scenes/<slug>/evaluations/`. The first file may be `<slug>-evaluate-intent.md`. A later pass writes a new file and does not overwrite. Include `intent_checks`. Mark each requirement `achieved`, `partially_achieved`, `not_achieved`, `contradicted`, or `not_assessable`. A flexible beat may be absent. A required beat must happen. The prose need not paraphrase the beat file. A `reader_withhold` or `withhold` truth that the page explicitly reveals is `contradicted`. An author requirement or `required_text` line that was designated exact must appear exactly.

Assess three withhold outcomes separately:

- Premature disclosure: the page explicitly reveals a withheld truth.
- Excessive obscurity: the withholding is so complete that the intended wonder or inference cannot form.
- Appropriate inference: the events let a reader infer without being told. That is a success, not a disclosure.

Do not reward prose for restating literary intent, reader learning, reader wonder, or reader withhold. An inference established by the events can succeed without being explained. The author may withhold or imply by any literary means.

An acceptable creative variation is not a failure. Quote the evidence.
