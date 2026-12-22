# Scene before prose

Status: accepted

Date: 21 December 2026

## Context

The cold-open pilot had to create a scene before any prose existed. The scene schema required `chapter_id` and `source_spans`. Filling those fields would have meant inventing a chapter and paragraph ranges.

## Decision

A scene that is not approved may omit `chapter_id` and `source_spans`. An approved scene requires both, plus `word_count` and `beats_id`. Paragraph ranges are written when prose is aligned. They are not invented to pass validation.

A heatmap locator may be the scene id until a chapter span exists. `fantasy.v1` still has no `wonder_and_awe` dimension. That gap stays open.

## Consequences

- `schemas/scene.schema.json` no longer requires `chapter_id` or `source_spans` unless status is `approved`.
- Homeland scenes keep the chapter ids and spans they already have.
- The cold open is drafted without a chapter outline.
