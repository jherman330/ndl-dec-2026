---
name: reverse-engineer-book
description: Conduct every reverse-engineering pass for one reference book. Use when starting or resuming a book, asking which chapters are done, or which pass can run next. Inventories the outline, rewrites the progress file from disk, and runs one pass.
disable-model-invocation: true
---

# Reverse engineer a book

Study how the author uses bios, pacing, emotion, and the other `fantasy.v1` dimensions. Keep the real characters and scenes in the study files. Do not import those characters into `domain/` or into an original book.

The novel text stays gitignored. Do not write chapter prose into the repository. A short quotation is allowed inside a study file when it shows the technique.

This skill does not replace the pass skills. It decides which one pass runs next. A pass may be repeated later. Do not run two passes in the same turn.

## Start

1. Read `references/<book>/source/outline.yaml`. If it is missing, run `python -m ndl outline --work references/<book>` and stop. The human checks titles and counts before any chapter is cut.
2. List every section whose `kind` is `chapter`, in `book_order`. Epigraphs are not chapters.
3. Rewrite `references/<book>/progress.yaml` from the files on disk. Do not hand-edit it, and do not trust the previous copy. `status` is `draft`.
4. Say the next pass, the chapters it covers, and the proof that the pass before it is done. Then run that one pass by its own skill. A pass marked `deferred` stays stopped until the human asks for it.

## Passes

| Order | Name | Scope | Skill | Done when |
|---|---|---|---|---|
| 1 | outline | book | `python -m ndl outline` | `source/outline.yaml` lists the chapters |
| 2 | segment | chapter | `segment-chapter` | Scene cards exist for the chapter. Stop for a human check of the cuts before analyze. |
| 3 | analyze | chapter | `analyze-scene` | Each scene has a description, a narrative intent, and a beat file |
| 4 | enrich | chapter | `enrich-scene` | Each scene has reader knowledge |
| 5 | score | chapter | `score-scene` | Each scene has an observed heatmap |
| 6 | challenge | chapter | `validate-analysis` | `evaluations/chapter-NN.md` exists. An enrich check is a separate file and is not this proof |
| 7 | knowledge | chapter | `extract-knowledge` | Each scene has a journal file. Bios, places, and articles are updated |
| 8 | journeys | book | `draw-journeys` | Arc threads exist for the people who change. Bios are the input |
| 9 | technique | book | none | Unbuilt. Do not invent the pass |
| 10 | acts | book | none | Unbuilt. Leave acts empty. Do not assume three acts |

A book pass does not wait for an earlier chapter pass that does not feed it. Journeys wait on knowledge. They do not wait on heatmaps. Score waits on enrich. Challenge waits on score.

Record a state as `done`, `missing`, `deferred`, or `unbuilt`. `unbuilt` means no skill exists. `deferred` means the human stopped that pass. Do not start it again unless they ask.

## Commands

- `python -m ndl outline --work references/homeland` rebuilds the chapter index. It stores titles, locators, and counts.
- `python -m ndl validate` checks schemas and ids. Run it after the pass, before rewriting progress.
- `python -m ndl index` rebuilds `index/catalog.yaml`.
- `python -m ndl span --work references/homeland --locator fb2:body/section[1]/section[2]` prints one source range to the terminal. Do not redirect that output into a file in the repo.

## Resume

Write `references/<book>/runs/<n>-<skill>-<target>.yaml` with inputs, outputs, prompt path, commit, status `completed` or `partial`, and `next_action`. The progress file's `next_action` names the same next pass.

## Regeneration

Re-running one skill downgrades that artifact to `draft` and lists dependents. Do not rewrite the dependents in the same pass.

## Forward engineering

Forward engineering is not this skill. It consumes bios and arc threads of the shape `extract-knowledge` and `draw-journeys` write. The author supplies them. A scene is written to cause a step that is already on an arc.
