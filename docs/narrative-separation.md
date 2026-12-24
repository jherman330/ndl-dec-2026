# Narrative separation of concerns

Each artifact owns one job. Relationships are expected. Repeated creative direction is not.

| Artifact | Owns |
|---|---|
| Spine | Major events and progression |
| Scene | Literary intent, reader learning, reader wonder, reader withhold |
| Beats | Fictional events |
| Heatmap | Intensity and texture |
| Voice | Literary expression |
| Canon | Established truth |
| Worldstate | Current conditions |
| Prose | Literary realization |
| Evaluation | Assessment |

Fictional truth, author knowledge, and reader knowledge are distinct. The authoring agent should know the relevant fictional truth even when that information is intentionally withheld from the reader. Mystery should be created through literary execution, not by depriving the writer of information.

## Scene

Required creative field after a scene leaves `proposed`: `literary_intent`.

`reader_learning` is understanding, not chronology. `reader_wonder` keeps question ids when a question file exists. `reader_withhold` is an optional list of fictional truths that should not yet be explicitly revealed to the reader. Write the truth, not a prohibition. `summary` is navigation metadata. `withhold` remains for older cards. `pov`, `transition`, and `author_requirements` are narrow controls.

Observed reader feeling lives under `observed`. It is not authoring intent.

## Beats

A simple beat needs `id`, `order`, `beat_type`, and `action`. Beats name what actually happens, including truths withheld from the reader. Reader outcomes do not belong here.

Capture is the default beat mode. Suggestions stay separate from accepted decisions.

## Brief

`python -m ndl brief --scene domain/anvernish/book1/scenes/000-cold-open` prints the novelist creative prompt. `python -m ndl brief --scene <scene-id> --inspect` prints engineering provenance separately. The brief is the authoritative source of scene authoring context. Add `--revision` to include the current prose.

On a fresh generation the authoring agent does not open `scene.yaml` or `prose/prose.md`. Previous prose stays out of the brief and out of the agent's reading. The novelist receives the creative prompt, not repository workflow. `python -m ndl write-prose --scene <scene-id> --prose <temp-file>` writes only `prose/prose.md` for a scene-centric scene. That command does not print the previous prose. Word count is derived from canonical prose. Editorial revision of existing prose uses `revise-prose`.

The brief includes relevant fictional context and fictional truth for the author, including `reader_withhold` and question `world_truth` when those records exist. It omits evaluations and previous prose on a fresh generation. An exact author requirement is copied unchanged. The prose honors reader withholding. Withholding a truth does not prohibit depicting its observable manifestations. The brief does not hide the truth from the writer. Heatmap scores are literary guidance, not quotas.

## Rubrics

Homeland heatmaps remain `fantasy.v1`. New heatmaps use `fantasy.v2`. Intent evaluation uses `intent.v2`.

## Migration

`python -m ndl migrate-separation` rewrites live scenes, beats, and spines. It skips scene-centric directories. Pre-separation copies stay under archive paths, which validation skips. Anvernish Book One now uses scene directories. Homeland stays artifact-centric.
