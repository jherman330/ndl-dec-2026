---
name: blind-reader
description: Record what a reader appears to learn, infer, feel, and wonder from scene prose alone. Use as the first evaluation pass, before any comparison with the scene card. Must not read bios, canon, intent, beats, or withhold lists, including reader_withhold.
disable-model-invocation: true
---

# Blind reader

## Allowed

The scene prose. Earlier scene prose the author has already accepted for reading, if any. A short instruction to read as a first-time reader.

## Forbidden

Scene card, beats, prescribed heatmap, questions, `world_truth`, `reader_withhold`, bios, world files, spine, the assembled creative brief, and any explanation of intent.

## Write

Write the evaluation under `domain/<world>/book1/scenes/<slug>/evaluations/`. The first blind-reader file may be `<slug>-blind-reader.md`. A later blind-reader pass writes a new file and does not overwrite: `<slug>-blind-reader-<prose_hash first 12 characters>.md`. Type `literary-evaluation`, `context_mode: blind`, `skill: blind-reader`, `skill_version: "1"`, `rubric: reader.v1`. `scene_id` and `prose_ref` stay the scene id.

Fill `reader_report`: learned, inferred, believed, unclear, questions, emotions, continue_reading, misunderstandings. Distinguish productive mystery from confusion. Quote the passage that caused each strong reaction.

Compute `prose_hash` as SHA-256 of the normalized canonical prose text. Status `draft`. Do not compare with the card in this pass. Do not read `scene.yaml`. Do not read `prose/revisions/`.
