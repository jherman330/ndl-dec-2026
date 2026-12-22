# Narrative Data Layer

NDL is a file-based study and authoring system for long-form fiction. Homeland, by Robert Anthony Salvatore, is the first reference book. The study keeps his characters, bios, scenes, and scores so it is possible to see how he uses a bio, pacing, and emotion. Those characters are not cast into original fiction.

## Layout

- `references/homeland/` is the study book: `work.yaml`, `source.yaml`, `source/outline.yaml`, `design/`, `knowledge/`, `evaluations/`, `approvals/`, `runs/`.
- `domain/` is original fiction. Each world has one root. `domain/anvernish/raw/` is the source of truth: the talk, the decision log, and the archive of earlier drafts. `domain/anvernish/world/` and `domain/anvernish/book1/` wait for files rebuilt one at a time and reviewed. `domain/anvernish/voice.md` is how Anvernish prose is written. `book1/work.yaml` is the book record. A scene card, its beats, and its prescribed heatmap are written before prose. The author reviews that card before prose is written.
- `patterns/` holds technique notes that cite the real study scenes.
- `schemas/` and `schemas/rubrics/fantasy.v1.yaml` are the contracts.
- `.cursor/skills/reverse-engineer-book/` is the study runbook. `.cursor/skills/author-book/` is the original-book runbook. `.cursor/skills/evaluate-scene/` selects literary evaluators after prose exists. Child skills are invoked by name.

The narrative tree is book, act, sequence, scene, beat. A book's spine is `domain/<world>/book1/spine.yaml`, one file, type `spine`. It is the ordered points of that book. Each point holds what happens, what it serves, what the reader learns, what the reader wonders, and the narrative intent. Beats are not the spine. Chapters are a separate source index. Act count is not fixed at three. Beats live in their own file, linked both ways to the scene. A heatmap is one vector of eleven presence scores on a scene: observed when read from a book, prescribed when writing an original scene. Character development scores how much a person changes. Character revelation scores how much the reader's understanding of that person changes. A scene records the reader's emotion on entry, on exit, and the transition between them. Before prose exists, `chapter_id` and `source_spans` may be omitted. An approved scene requires both. Do not invent paragraph ranges to satisfy validation. `reader_knowledge` is what the page states. `reader_inference` is what the reader should conclude from behavior. `withhold` is what that scene must not reveal. A reader question has a stable id and a state of introduced, reinforced, partially answered, or resolved. `world_truth` on a question is the author answer the prose must not speak. A beat's `state_change` is the world. `reader_change` is what shifts for the reader when the world does not. `flexibility` is `required` or `flexible`. Absent means required. A journal change names a domain and can record the state before the scene. The fact is the state after it. Stance separates world fact from character belief.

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

Chapters 1 through 29 have draft scenes, beats, and reader-experience fields. Each scene has entering and leaving feelings, a transition, and structured reader questions. Journals name a domain, and some changes also record the prior fact. Chapters 1 through 21 also have observed heatmaps, including a character-revelation score, and chapter evaluations. Chapters 22 through 29 do not have heatmaps or challenge evaluations. The knowledge layer covers chapters 1 through 29: bios, articles, relationships, one journal file per scene, and 402 reader questions. Acts stay empty until the book is decomposed. `draw-journeys` has written arc threads from the bios for the people who change at least twice. Technique notes are not written yet.
