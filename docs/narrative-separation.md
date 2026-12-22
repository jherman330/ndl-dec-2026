# Narrative separation of concerns

Each artifact owns one job. Relationships are expected. Repeated creative direction is not.

| Artifact | Owns |
|---|---|
| Spine | Major events and progression |
| Scene | Literary intent, reader learning, reader wonder |
| Beats | Fictional events |
| Heatmap | Intensity and texture |
| Voice | Literary expression |
| Canon | Established truth |
| Worldstate | Current conditions |
| Prose | Literary realization |
| Evaluation | Assessment |

## Scene

Required creative field after a scene leaves `proposed`: `literary_intent`.

`reader_learning` is understanding, not chronology. `reader_wonder` keeps question ids. `summary` is navigation metadata. `withhold`, `pov`, `transition`, and `author_requirements` are narrow controls.

Observed reader feeling lives under `observed`. It is not authoring intent.

## Beats

A simple beat needs `id`, `order`, `beat_type`, and `action`. Reader outcomes do not belong here.

Capture is the default beat mode. Suggestions stay separate from accepted decisions.

## Brief

`python -m ndl brief --scene domain/anvernish/book1/scenes/000-cold-open` prints the fresh creative brief and an inspection block. Add `--revision` to include the current prose.

The brief omits hidden `world_truth`, evaluations, and previous prose on a fresh generation. An exact author requirement is copied unchanged.

## Rubrics

Homeland heatmaps remain `fantasy.v1`. New heatmaps use `fantasy.v2`. Intent evaluation uses `intent.v2`.

## Migration

`python -m ndl migrate-separation` rewrites live scenes, beats, and spines. Pre-separation copies stay under archive paths, which validation skips.
