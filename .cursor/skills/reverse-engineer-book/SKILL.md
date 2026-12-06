---
name: reverse-engineer-book
description: Runbook for reverse engineering a purchased fantasy novel into NDL study artifacts. Use when segmenting scenes, scoring literary dimensions, extracting bios, or deriving observed heatmaps from Homeland or another reference book. Keeps real names so the craft is visible, and does not cast those characters into original fiction.
disable-model-invocation: true
---

# Reverse engineer a book

Study how the author uses bios, pacing, emotion, and the other `fantasy.v1` dimensions. Keep the real characters and scenes in the study files. Do not import those characters into `worlds/` or into an original book.

The novel text stays gitignored. Do not write chapter prose into the repository. A short quotation is allowed inside a study file when it shows the technique.

## Commands

- `python -m ndl outline --work references/homeland` rebuilds the chapter index. It stores titles, locators, and counts.
- `python -m ndl validate` checks schemas and ids.
- `python -m ndl index` rebuilds `index/catalog.yaml`.
- `python -m ndl span --work references/homeland --locator fb2:body/section[1]/section[2]` prints one source span to the terminal. Do not redirect that output into a file in the repo.

## Order of work

1. Outline, then a human spot-checks titles and counts.
2. `segment-chapter` for one chapter. Stop until the scene cuts are approved.
3. `analyze-scene` for each approved scene.
4. `score-scene` in a fresh pass. It writes an observed heatmap.
5. `validate-analysis` challenges the sample and does not edit it.
6. After approval, extract knowledge and the after-scene journal, then render heatmaps.
7. A technique note cites the real scene and bio and says how the device is used. A retelling goes back to draft.

Acts and sequences stay provisional until several chapters exist. Do not assume three acts.

## Resume

Write `references/homeland/runs/<n>-<skill>-<target>.yaml` with inputs, outputs, prompt path, commit, status `completed` or `partial`, and `next_action`. Resume from the latest partial run.

## Regeneration

Re-running one skill downgrades that artifact to `draft` and lists dependents. Do not rewrite the dependents in the same pass.
