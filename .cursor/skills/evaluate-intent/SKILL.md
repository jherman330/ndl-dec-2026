---
name: evaluate-intent
description: Compare scene prose with literary intent, reader learning, reader wonder, beats, and author requirements. Use when evaluating whether generated prose achieved the intended experience. Does not require the prose to repeat specification wording.
disable-model-invocation: true
---

# Evaluate narrative intent

Read `schemas/rubrics/intent.v2.yaml`, the scene card, the beats, and the prose.

Write `domain/<world>/book1/evaluations/<slug>-evaluate-intent.md` with `intent_checks`. Mark each requirement `achieved`, `partially_achieved`, `not_achieved`, `contradicted`, or `not_assessable`. A flexible beat may be absent. A required beat must happen. The prose need not paraphrase the beat file. A withhold that appears on the page is `contradicted`. An author requirement that was designated exact must appear exactly.

Do not reward prose for restating literary intent, reader learning, or reader wonder. An inference established by the events can succeed without being explained.

An acceptable creative variation is not a failure. Quote the evidence.
