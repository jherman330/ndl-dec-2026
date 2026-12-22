---
name: evaluate-intent
description: Compare scene prose with the scene card and beats. Use when evaluating whether generated prose achieved narrative intent, required events, reader effects, and withholds. Does not require the prose to repeat beat wording.
disable-model-invocation: true
---

# Evaluate narrative intent

Read `schemas/rubrics/intent.v1.yaml`, the scene card, the beats, and the prose.

Write `domain/<world>/book1/evaluations/<slug>-evaluate-intent.md` with `intent_checks`. Mark each requirement `achieved`, `partially_achieved`, `not_achieved`, `contradicted`, or `not_assessable`. A flexible beat may be absent. A required beat must happen, not be paraphrased from the beat file. A withhold that appears on the page is `contradicted`.

An acceptable creative variation is not a failure. Quote the evidence.
