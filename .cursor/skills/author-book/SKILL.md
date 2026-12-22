---
name: author-book
description: Orchestrate original-book scene authoring. Use when starting or resuming Book One scenes, asking which scene pass is next, or deciding whether a scene card is ready for prose. Inventories the book folders and runs one child skill. Stops for the author before prose and again after critique.
disable-model-invocation: true
---

# Author a book

This skill decides the next pass. It does not replace the child skills. Run one child skill, then stop.

Do not use the Homeland skills. Those reverse-engineer `references/homeland/`. Original scenes live under `domain/<world>/book1/`.

## Choose the pass

Read the scene's files on disk. Do not trust a previous summary.

| State on disk | Next skill | Stop after |
|---|---|---|
| No scene card, or the author wants the card revised | `specify-scene` | Show the card, beats, and prescribed heatmap. Do not write prose. |
| Card, beats, and prescribed heatmap exist, and the author has not said the card is ready | none | Wait. Revise only if the author asks. |
| Author says the card is ready and asks for prose | `write-scene` | Show the prose. Do not critique in the same turn. |
| Prose exists, and the author asks for a critique, evaluation, or observed scores | `evaluate-scene` | Run one evaluator, starting with `blind-reader`. Do not revise the subject. |
| Author asks to change prose after critique | `write-scene` | Revise the prose only. Leave the prescribed heatmap unless the author changes the target. |

One scene at a time. Do not start the next scene's prose because the previous card exists.

## Files

For slug `<slug>`:

- `domain/<world>/book1/scenes/<slug>.md` — card in the front matter. Prose in the body only after `write-scene`.
- `domain/<world>/book1/beats/<slug>.yaml`
- `domain/<world>/book1/heatmaps/<slug>.yaml` — prescribed
- `domain/<world>/book1/heatmaps/<slug>-observed.yaml` — observed, written only by `score-observed`
- `domain/<world>/book1/evaluations/<slug>-<skill>.md` — literary evaluation
- `domain/<world>/book1/questions/<question-slug>.md`
- `domain/<world>/book1/runs/<n>-<skill>-<slug>.yaml`

Status stays `draft` until the author approves. "Ready for prose" is the author's instruction, not a status change.

## Do not

Do not invent canon, approve artifacts, commit world state, or invent paragraph ranges. Do not run two child skills in one turn.
