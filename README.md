# Narrative Data Layer

NDL is a file-based study system for long-form fiction. Python keeps the indexes, schemas, and checks honest. Cursor skills read one chapter range at a time and write the study files. Homeland, by R. A. Salvatore, is the first reference book. The study keeps his real characters, scenes, and scores so the craft is visible. Those characters stay in the study.

The novel text stays outside the repository. `ndl span` prints one source range to the terminal. Leave that print on the terminal.

## What is built

The narrative tree is book, act, sequence, scene, beat. Chapters are a separate source index. Act count is not fixed at three. A beat file links both ways to its scene. A heatmap is eleven presence scores on a scene, from the `fantasy.v1` rubric: pacing, action intensity, dramatic tension, emotional intensity, character development, character revelation, worldbuilding, mystery and intrigue, stakes, humor and levity, and narrative progression. A high score means the dimension is strongly present. It is not a quality grade.

Character development scores how much a person changes. Character revelation scores how much the reader's understanding of that person changes.

| Layer | What it does |
|---|---|
| `src/ndl/` | Outline, validation, catalog, and one-span reads |
| `schemas/` | Contracts for every artifact, plus `schemas/rubrics/fantasy.v1.yaml` |
| `.cursor/skills/` | The reading passes. `reverse-engineer-book` is the conductor |
| `references/homeland/` | The Homeland study |
| `domain/` | Original worlds and books. Anvernish lives in `domain/anvernish/` |
| `patterns/` | Technique notes that cite real study scenes. The pass that writes them is unbuilt |
| `docs/status.md` | Where the Homeland study stands |

The conductor runs one pass, then stops. These passes exist:

1. **Outline.** Chapter titles, locators, and word counts. No prose.
2. **Segment.** Scene cards with paragraph spans. Stop and check the cuts before the next pass.
3. **Analyze.** Description, narrative intent, and a beat file.
4. **Enrich.** Point of view, scene objective, what the reader knows, what they may wonder, entering and leaving feelings, and the transition.
5. **Score.** An observed heatmap on each scene.
6. **Challenge.** A new evaluation file. It does not edit the scene, the beats, or the heatmap.
7. **Knowledge.** Bios, articles, factions, locations, relationships, reader questions, and one journal file after each scene.
8. **Journeys.** One arc thread per person who actually changes, copied from the bios in reading order. This pass has not been run on Homeland.

Technique notes and acts are on the checklist and have no skill yet. Forward engineering, writing a new book from bios and arc threads, is not a skill yet. The study is what produces those two artifacts.

## What it generates

An artifact's `id` is its path from the repo root without the extension, with forward slashes. `references/homeland/work.yaml` has id `references/homeland/work`. Status is `proposed`, `draft`, `reviewed`, `approved`, or `superseded`. A run is `completed` or `partial`.

For a reference book under `references/<book>/`:

| Path | Written by |
|---|---|
| `source/outline.yaml` | `ndl outline`. Generated. Do not hand-edit |
| `design/scenes/*.md` | Segment, analyze, enrich |
| `design/beats/*.yaml` | Analyze, then enrich adds paragraph ranges |
| `design/heatmaps/*.yaml` | Score |
| `design/threads/*.yaml` | Journeys. Arc threads only |
| `evaluations/chapter-NN.md` | Challenge |
| `knowledge/bios/` | Knowledge. Characters and monsters |
| `knowledge/articles/`, `factions/`, `locations/` | Knowledge |
| `knowledge/relationships/*.yaml` | Knowledge. One claim per file. A changed bond is a new file |
| `knowledge/journal/*.yaml` | Knowledge. One file per scene |
| `knowledge/questions/*.yaml` | Knowledge. One reader question |
| `runs/*.yaml` | Each pass, with inputs, outputs, and the next action |
| `progress.yaml` | The conductor, rewritten from the files on disk. Do not hand-edit |
| `index/catalog.yaml` | `ndl index`. Generated. Do not hand-edit |

`design/acts/` and `design/sequences/` stay empty until an acts pass exists.

## How to use it

Python 3.11 or newer. From the repo root:

```text
pip install -e .
```

If the package is not installed, set `PYTHONPATH` to `src` before the same commands.

```text
python -m ndl outline --work references/homeland
python -m ndl validate
python -m ndl index
python -m ndl span --work references/homeland --locator fb2:body/section[1]/section[2]
```

`outline` rebuilds the chapter index from the local FB2 named in `source.yaml`. Check the titles and counts before any chapter is cut. `validate` checks schemas, ids, scene and beat links, and chapter coverage. `index` rebuilds the catalog. `span` prints one locator and writes nothing.

To study a book, ask for `reverse-engineer-book` and name the book. The conductor reads the outline, rewrites `progress.yaml` from disk, names the next pass, and runs that pass by its own skill. Read `next_action` in the progress file to see what is ready. A book pass does not wait on a chapter pass that does not feed it. Journeys wait on knowledge. They do not wait on heatmaps.

Run `python -m ndl validate` after a pass. Then let the conductor rewrite progress. One pass per turn. A pass marked `deferred` stays stopped until you ask for it again.

To start another reference book, add `references/<book>/` with a `work.yaml` and a `source.yaml`, run `outline`, and check the chapter list. An original world goes under `domain/<world>/`, with `raw/`, `world/`, and one folder per book. A markdown file under `domain/` needs YAML front matter with a `type`, or `validate` rejects it.

Original-fiction continuity uses observations as the journal of scene-derived contributions. `python -m ndl enrich` accepts or rejects enrichment items. `python -m ndl supersede --preview` reports the impact of superseding a scene or group. Foundational biographies and world files stay independently authored.

## Homeland now

`references/homeland/progress.yaml` is the checklist. Chapters 1–29 have scenes, beats, reader fields, bios, and journals. Chapters 1–21 also have heatmaps and chapter evaluations. Chapters 22–29 still need score and challenge. Journeys are drawn: 24 arc threads under `references/homeland/design/threads/`. Eleven bios stay bios, because fewer than two changes were kept. `docs/status.md` is the short status note.

`python -m ndl validate` currently reports one error: `domain/anvernish/raw/raw-context.md` has no front matter. That file is source material for a later original world. It has not been turned into bios.
