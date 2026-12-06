# Narrative Data Layer

NDL is a file-based study and authoring system for long-form fiction. Homeland, by Robert Anthony Salvatore, is the first reference book. The study keeps his characters, bios, scenes, and scores so it is possible to see how he uses a bio, pacing, and emotion. Those characters are not cast into original fiction.

## Layout

- `references/homeland/` is the study book: `work.yaml`, `source.yaml`, `source/outline.yaml`, `design/`, `knowledge/`, `evaluations/`, `approvals/`, `runs/`.
- `worlds/` and `works/` are for original casts and original books. Leave them empty until that work starts.
- `patterns/` holds technique notes that cite the real study scenes.
- `schemas/` and `schemas/rubrics/fantasy.v1.yaml` are the contracts.
- `.cursor/skills/reverse-engineer-book/` is the runbook. Child skills are invoked by name.

The narrative tree is book, act, sequence, scene, beat. Chapters are a separate source index. Act count is not fixed at three. Beats live inside the scene file. A heatmap is one vector of ten presence scores on a scene: observed when read from a book, prescribed when writing an original scene.

## Identity

The `id` of a file is its path from the repo root without the extension. `references/homeland/work.yaml` has id `references/homeland/work`.

Status values are `proposed`, `draft`, `reviewed`, `approved`, and `superseded`. Runs use `completed` or `partial`.

## Commands

```text
python -m ndl outline --work references/homeland
python -m ndl validate
python -m ndl index
python -m ndl span --work references/homeland --locator fb2:body/section[1]/section[2]
```

`outline` and `index` are generated. `span` prints one source range to the terminal. Do not save that print into the repo. Do not redirect it into a tracked file.

## Current limit

The outline and contracts are in place. Scene segmentation of a sample chapter has not been run. Acts stay empty until several chapters have scenes.
