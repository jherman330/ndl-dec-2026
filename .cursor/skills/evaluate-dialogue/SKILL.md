---
name: evaluate-dialogue
description: Evaluate speech in an original scene for naturalness, distinct voices, subtext, and exposition. Use only when the prose contains dialogue. Do not require exaggerated verbal mannerisms.
disable-model-invocation: true
---

# Evaluate dialogue

Run only if the prose contains speech. Otherwise stop and record nothing.

Read the prose and the bios of the speakers. Judge naturalness, distinct voices, subtext, rhythm, humor, exposition in dialogue, tags, and whether the exchange does work. Ordinary talk may stay ordinary.

Write the evaluation under `domain/<world>/book1/scenes/<slug>/evaluations/`. The first file may be `<slug>-evaluate-dialogue.md`. A later pass writes a new file and does not overwrite. Quote the exchange.
