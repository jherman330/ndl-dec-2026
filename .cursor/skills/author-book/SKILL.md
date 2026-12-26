---
name: author-book
description: Orchestrate original-book scene authoring. Use when starting or resuming Book One scenes, asking which scene pass is next, or deciding whether a scene is ready for prose. Inventories the book folders and runs one child skill. Stops for the author before prose and again after critique.
disable-model-invocation: true
---

# Author a book

This skill decides the next pass. It does not replace the child skills. Run one child skill, then stop.

Do not use the Homeland skills. Those reverse-engineer `references/homeland/`. Original scenes live under `domain/<world>/book1/`.

## Choose the pass

Read the scene directory on disk. Resolve logical ids with `python -m ndl resolve --id <id>`. Do not trust a previous summary.

| State on disk | Next skill | Stop after |
|---|---|---|
| No scene card, or the author wants literary intent, reader learning, reader wonder, or reader withhold revised | `specify-scene` | Show the card and prescribed heatmap. Do not write prose. |
| Scene card exists, and beats are missing or the author wants the events revised | `capture-beats` | Show the beats. Do not write prose. |
| Card, beats, and prescribed heatmap exist, and the author has not said the scene is ready | none | Wait. If the author wants the assembled brief, run `select-context` when no current complete selection exists, then offer `python -m ndl brief --scene <scene-id>`. |
| Author says the scene is ready and asks for prose | `write-scene` | Fresh generation uses a current context selection, `python -m ndl brief --scene <scene-id>`, and `python -m ndl write-prose`. The novelist receives only the creative prompt. Do not open `scene.yaml` or `prose/prose.md`. Show the prose. Do not critique in the same turn. |
| Generated prose exists, and the author asks what the page established or asks for continuity observation | `observe-scene` | Store a draft observation. Do not approve it. Do not revise prose. |
| The author reviews enrichment proposals on a stored observation | none | Use `python -m ndl enrich --scene <scene-id> --accept <item-id>` or `--reject <item-id>` with `--reviewer`. Do not rewrite foundational biographies or world files. If the observation was already approved, it returns to draft and needs approval again. |
| The author explicitly approves or rejects initial worldstate, scene prose, or a reviewed observation | none | Use `python -m ndl approve` or `python -m ndl reject`. Approving prose does not approve extracted consequences. Do not approve derived scene worldstate independently. |
| The author asks to supersede a scene or a declared group of scenes | none | Run `python -m ndl supersede --preview` first. Show the impact. Apply only after explicit author authorization with `--reviewer`. Do not regenerate downstream prose. Report affected scene cards rather than editing them. |
| Generated prose exists, and the author asks for a critique, evaluation, or observed scores | `evaluate-scene` | Run one evaluator, starting with `blind-reader`, unless the author asks for full literary validation; then run the full `evaluate-scene` sequence, including mandatory `evaluate-narrative-logic`. Do not revise the subject. A placeholder body is not generated prose. |
| Author asks to change existing prose | `revise-prose` | Revision uses the selected baseline prose, `python -m ndl brief --scene <scene-id> --revision`, and a candidate under `prose/revisions/`. Promote only after the author authorizes a named version. Leave the prescribed heatmap unless the author changes the target. |

One scene at a time. Do not start the next scene's prose because the previous card exists.

## Files

The slug starts with a three-digit order. `000` is the cold open. Chapter One is `100`, `110`, `120`. Chapter Two starts at `200`.

For slug `<slug>`, the scene directory is `domain/<world>/book1/scenes/<slug>/`:

- `scene.yaml` — literary intent, reader learning, reader wonder, and reader withhold. Declared `cast` and `dependencies`. Optional structural `temporal_scope`. Logical id `domain/<world>/book1/scenes/<slug>`. Cast is an expectation, not an allowlist.
- `prose/prose.md` — canonical literary content only. Omit it until prose is generated. A leftover summary sentence is a placeholder, not generated prose.
- `beats.yaml` — logical id `domain/<world>/book1/beats/<slug>`
- `heatmap.yaml` — prescribed heatmap. Logical id `domain/<world>/book1/heatmaps/<slug>`
- `heatmap.observed.yaml` — current observed heatmap, written only by `score-observed`
- `evaluations/` — literary evaluations, created when the first evaluation is written
- `runs/` — scene-owned runs. Keep the book-wide numbering `<n>-<skill>-<slug>.yaml`
- `observation.yaml` — current draft narrative observation. Logical id `domain/<world>/book1/observations/<slug>`. Historical observations stay under `observations/history/`. Accepted enrichment items on an approved observation are scene-derived contributions.
- `prose/revisions/prose-vN.md` — historical prose bodies and editorial candidates. Available for explicit comparison and restoration. They do not contribute to active narrative context.
- `revisions/<nnn>/` — historical coherent scene revision. Inspectable. It does not contribute to active narrative context. This is distinct from editorial prose revisions.
- `worldstate.yaml` — incremental continuity changes derived from the current observation. Omit it until that pass exists. Logical id `domain/<world>/book1/worldstate/<slug>`. Do not edit it independently of the observation.
- `context/selection.yaml` — current derived context selection. Historical selections stay under `context/history/`. These records are not authoritative narrative artifacts.

Shared files stay outside the scene directory:

- `domain/<world>/book1/questions/<question-slug>.md`
- `domain/<world>/book1/spine/spine.yaml`
- `domain/<world>/book1/spine/<name>-arc.yaml` — character arc. Optional `tracks` hold journey milestones. Legacy `scenes` notes stay intact.
- `domain/<world>/book1/spine/act-<n>.yaml` — draft act. May list the proposed scenes for that act. Optional `plan_id` and `journey_tags` locate milestones or reinforcement on a planned or written row. Tags are planning intent, not canon. A written scene sets `act_id` to that act. See `docs/journeys.md`.
- `domain/<world>/book1/worldstate/initial.yaml`
- `domain/<world>/voice.md`

Word count is derived from `prose/prose.md`. Do not store `word_count` on `scene.yaml`.

Status stays `draft` until the author approves. "Ready for prose" is the author's instruction, not a status change.

## Do not

Do not approve artifacts unless the author explicitly asks. Do not invent paragraph ranges. Do not promote newly invented prose details into approved canon. Do not contradict established fictional truth. Do not run two child skills in one turn.
