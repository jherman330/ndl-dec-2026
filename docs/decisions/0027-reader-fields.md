# Reader fields

Status: accepted

Date: 21 December 2026

## Context

A proposed scene model split what happens, why the author wants it, and what the reader experiences. The spine, scene, question, journal, and heatmap contracts already keep those apart. Four gaps were worth adding. The rest of that proposal stays out.

## Decision

These fields are optional. Existing Homeland files stay valid without them.

- A scene may carry `reader_inference` and `withhold`. `reader_knowledge` remains what the page states. `reader_inference` is what the reader should conclude. `withhold` is what the scene must not reveal.
- Feel stays `reader_emotion_entering`, `reader_emotion_leaving`, and `reader_emotion_transition`. Wonder stays a reader question with a stable id.
- A beat may carry `reader_change` and `flexibility`. `state_change` remains the world. `reader_change` is what shifts for the reader when the world does not. `flexibility` is `required` or `flexible`. Absent means required.
- A question may carry `world_truth`. That is the author answer. The question text stays what the reader wonders. Events stay the record of introduced, reinforced, partially answered, or resolved.
- Journal `stance` remains the split between world fact and character belief. There is no separate reader-state file.
- Heatmaps stay one `fantasy.v1` vector per scene, scale 0 through 10. `prescribed` is the target. `observed` is a later file. The beat type list stays as it is.

## Consequences

- `schemas/scene.schema.json`, `schemas/beats.schema.json`, and `schemas/question.schema.json` allow the new fields and still reject unknown keys.
- `AGENTS.md` names the same split.
- Opening scenes can use the fields when they are written. This record does not write those scenes.
