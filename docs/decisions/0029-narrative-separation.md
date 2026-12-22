# Narrative separation of concerns

Status: accepted

Date: 21 December 2026

## Context

Scene cards, beats, and heatmaps were repeating intent, events, reader outcomes, and constraints. Generated prose then translated those requirements onto the page.

## Decision

Each artifact owns one semantic job. The spine holds major events. The scene holds literary intent, reader learning, and reader wonder. Beats hold fictional events. The heatmap holds intensity. Voice holds literary expression. Canon holds truth. Worldstate holds current conditions. Prose realizes the scene. Evaluation judges the result.

`reader_knowledge` and `reader_inference` consolidate into `reader_learning`. Reader questions remain as `reader_wonder`, with the same question ids. Beat `function`, `reader_change`, and `tension_change` leave the active beat contract. Historical Homeland heatmaps stay on `fantasy.v1`. New heatmaps use `fantasy.v2`.

The prose author receives an assembled brief, not the whole repository. An author-approved sentence stays exact. A withhold is omitted from the page. It is not written as a statement of absence.

## Consequences

- Pre-separation scene, beat, spine, and cold-open files are kept under archive paths.
- `python -m ndl brief --scene <scene-id>` prints the assembled brief.
- Cold-open prose was not regenerated in this change.
