# Narrative Data Layer

NDL is a file-based study and authoring system for long-form fiction. Homeland, by Robert Anthony Salvatore, is the first reference book. The study keeps his characters, bios, scenes, and scores so it is possible to see how he uses a bio, pacing, and emotion. Those characters are not cast into original fiction.

## Layout

- `references/homeland/` is the study book: `work.yaml`, `source.yaml`, `source/outline.yaml`, `design/`, `knowledge/`, `evaluations/`, `approvals/`, `runs/`.
- `domain/` is original fiction. Each world has one root. `domain/anvernish/raw/` is the source of truth: the talk, the decision log, and the archive of earlier drafts. `domain/anvernish/world/` and `domain/anvernish/book1/` wait for files rebuilt one at a time and reviewed. `domain/anvernish/voice.md` is how Anvernish prose is written. `book1/work.yaml` is the book record. Anvernish Book One scenes live in `domain/anvernish/book1/scenes/<slug>/`: `scene.yaml`, `beats.yaml`, `heatmap.yaml`, and `prose.md` after prose exists. A scene card, its beats, and its prescribed heatmap are written before prose. The author reviews that card before prose is written. Shared questions stay in `book1/questions/`.
- `patterns/` holds technique notes that cite the real study scenes.
- `schemas/` and the rubrics under `schemas/rubrics/` are the contracts. Historical Homeland heatmaps use `fantasy.v1`. New heatmaps use `fantasy.v2`.
- `.cursor/skills/reverse-engineer-book/` is the study runbook. `.cursor/skills/author-book/` is the original-book runbook. `.cursor/skills/evaluate-scene/` selects literary evaluators after prose exists. Child skills are invoked by name.

The narrative tree is book, act, sequence, scene, beat. A book's spine is `domain/<world>/book1/spine.yaml`, one file, type `spine`. It is the ordered points of that book. Each point holds what happens and what it serves. Beats are not the spine. Chapters are a separate source index. Act count is not fixed at three. A scene owns literary intent, reader learning, reader wonder, and reader withhold. `reader_withhold` is an optional list of fictional truths that should not yet be explicitly revealed to the reader. Fictional truth, author knowledge, and reader knowledge are distinct. The authoring agent should know the relevant fictional truth even when that information is withheld from the reader. Beats own fictional events and live in their own file, linked both ways to the scene. Beats name what happens, including truths the reader is not yet meant to know. A heatmap owns intensity. Historical Homeland heatmaps are eleven `fantasy.v1` scores. New heatmaps use `fantasy.v2`, which adds wonder, intimacy, and discovery. Character development scores how much a person changes. Character revelation scores how much the reader's understanding of that person changes. Observed reader feeling, when recorded, lives under `observed` and is not authoring intent. Before prose exists, `chapter_id` and `source_spans` may be omitted. An approved scene requires both. Do not invent paragraph ranges to satisfy validation. `withhold` remains a backward-compatible disclosure constraint. New cards use `reader_withhold`. A reader question has a stable id and a state of introduced, reinforced, partially answered, or resolved. `world_truth` on a question is the author answer. The prose brief includes that truth as author knowledge. The page still honors `reader_withhold`. A beat's `state_change` is the world. `flexibility` is `required` or `flexible`. Absent means required. A scene may declare optional `dependencies` for characters, locations, factions, entities, and artifacts. `python -m ndl context-inventory --scene <scene-id>` prints the deterministic fictional-knowledge catalog. A separate semantic selection invocation returns selected sections and a projected representation with provenance. `python -m ndl context-select --scene <scene-id> --selection <file>` validates and stores that derived record. `python -m ndl brief --scene <scene-id>` prints the novelist creative prompt from a current valid selection. Fresh generation uses that prompt and does not open `scene.yaml` or `prose.md`. Add `--revision` only when the author asks to revise existing prose. Add `--inspect` to print engineering provenance, included sources, conflicts, classification mismatches, and selection limitations. Stale selections are not reused. Creative invention on the page is permitted. Contradiction of established fictional truth is prohibited. Newly invented details are not approved canon until a later governance pass. `python -m ndl write-prose --scene <scene-id> --prose <temp-file>` writes only `prose.md` for a scene-centric scene. Word count is derived from `prose.md`. A journal change names a domain and can record the state before the scene. The fact is the state after it. Stance separates world fact from character belief.

## Identity

For artifact-centric files, the `id` is the path from the repo root without the extension. `references/homeland/work.yaml` has id `references/homeland/work`. Scene-centric files keep stable logical ids even when the physical path changes. `domain/anvernish/book1/scenes/000-cold-open/beats.yaml` keeps id `domain/anvernish/book1/beats/000-cold-open`. Resolve a logical id with `python -m ndl resolve --id <id>`. Do not silently choose between two files that claim the same id.

Status values are `proposed`, `draft`, `reviewed`, `approved`, and `superseded`. Runs use `completed` or `partial`.

## Commands

```text
python -m ndl outline --work references/homeland
python -m ndl validate
python -m ndl index
python -m ndl span --work references/homeland --locator fb2:body/section[1]/section[2]
python -m ndl resolve --id domain/anvernish/book1/scenes/000-cold-open
python -m ndl context-inventory --scene domain/anvernish/book1/scenes/000-cold-open
python -m ndl context-select --scene domain/anvernish/book1/scenes/000-cold-open --selection <temp-file>
python -m ndl brief --scene domain/anvernish/book1/scenes/000-cold-open
python -m ndl brief --scene domain/anvernish/book1/scenes/000-cold-open --inspect
python -m ndl brief --scene domain/anvernish/book1/scenes/000-cold-open --revision
python -m ndl write-prose --scene domain/anvernish/book1/scenes/000-cold-open --prose <temp-file>
```

`outline` and `index` are generated. `span` prints one source range to the terminal. Do not save that print into the repo. Do not redirect it into a tracked file.

## Current limit

Chapters 1 through 29 have draft scenes, beats, and reader-experience fields. Each scene has literary intent, reader learning, reader wonder, a transition, and observed reader feeling under `observed`. Journals name a domain, and some changes also record the prior fact. Chapters 1 through 21 also have observed heatmaps, including a character-revelation score, and chapter evaluations. Chapters 22 through 29 do not have heatmaps or challenge evaluations. The knowledge layer covers chapters 1 through 29: bios, articles, relationships, one journal file per scene, and 402 reader questions. Acts stay empty until the book is decomposed. `draw-journeys` has written arc threads from the bios for the people who change at least twice. Technique notes are not written yet.
