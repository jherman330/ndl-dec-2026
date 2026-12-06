---
name: segment-chapter
description: Split one chapter of a reference novel into proposed scenes with source spans. Use after ndl outline, before scene analysis. Does not score dimensions or write bios.
disable-model-invocation: true
---

# Segment one chapter

## Inputs

One chapter id from `references/homeland/source/outline.yaml`, for example `references/homeland/source/chapter-01`.

## Context

Read that outline entry only, then print its locator with `python -m ndl span`. Do not load other chapters or existing bios.

## Output

One proposed scene file per scene at `references/homeland/design/scenes/<slug>.md` with YAML front matter:

- `type: scene`
- `status: proposed`
- `origin: extracted`
- `work: references/homeland/work`
- `chapter_id` and `source_spans` covering the chapter without gaps or overlaps
- `act_id: null` and `sequence_id: null` until later evidence
- `id` equal to the path without extension

Paragraph numbers are 1-based within the chapter.

## Done

Spans cover every paragraph of the chapter. Write a run file. Stop for human approval before `analyze-scene`.

## Do not

Do not copy the chapter into the scene file. Do not assign an act.
