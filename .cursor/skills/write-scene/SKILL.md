---
name: write-scene
description: Write prose for one original scene from the assembled creative brief. Use only when the author says the scene is ready and asks to generate that scene's prose. Does not revise existing prose, critique the prose, or change the prescribed target.
disable-model-invocation: true
---

# Write one scene

## Gate

Run only when the author has said the scene card, beats, and prescribed heatmap are ready for prose. If that instruction is missing, stop and say `specify-scene` is the open pass.

## Roles

The orchestrator manages the workflow. The novelist writes the novel.

The orchestrator assembles the creative prompt, keeps persistence and validation, and does not ask the novelist to manage the repository.

The novelist receives only the assembled creative prompt. Creative invention is permitted. Contradiction of established fictional truth is prohibited. Newly invented details are not promoted into approved canon in this pass.

## Mode

This skill is fresh generation. It writes the scene from the brief alone and excludes previous prose.

If generated prose already exists and the author asks to revise it, stop and name `revise-prose`. Full regeneration of existing prose requires explicit authorization, and even then this pass still excludes the previous body.

## Inputs

The deterministic brief is the authoritative source of scene authoring context.

Before assembling the brief, confirm a current complete context selection exists. If none exists, if inspection reports that the stored selection is stale, or if source requests remain unresolved, run `select-context` first and complete discovery. Do not ask the novelist to retrieve context. Do not reuse a stale or incomplete selection.

Fresh generation:

```text
python -m ndl brief --scene <scene-id>
```

Inspection, when the author wants provenance rather than the novelist prompt:

```text
python -m ndl brief --scene <scene-id> --inspect
```

Read the creative prompt. Do not assemble context by opening the scene files yourself.

On a fresh generation, do not open `scene.yaml` or `prose/prose.md`. The brief already carries the card fields the prose needs, relevant fictional context, and it omits previous prose. Do not read archived, candidate, or rejected prose.

The brief includes fictional truth the reader is not yet meant to know. Do not reopen the whole canon. Do not open `references/homeland/`.

Show the assembled creative prompt to the author before writing if they asked to inspect it. Use `--inspect` only when they ask for engineering provenance.

Fictional truth, author knowledge, and reader knowledge are distinct. Know the relevant fictional truth even when `reader_withhold` keeps it from the reader. Mystery comes from literary execution, not from writing in ignorance. Withholding a truth does not prohibit depicting its observable manifestations.

## Write

Give the novelist only the assembled creative prompt. Where the available invocation can start a clean writing call, do that. Do not add repository paths, run numbering, persistence steps, evaluation instructions, or extra prohibitions to that prompt.

If the writing call still inherits Cursor rules or conversation context, record that limitation. Do not pretend the novelist was isolated when it was not.

The novelist writes the complete scene. Narrative specifications are not an outline to translate mechanically into prose.

Keep every `author_requirements` sentence and every `required_text` line exact. Honor `reader_withhold` by not explicitly revealing those truths. Implication, omission, inference, and observable manifestation are allowed.

Write the new prose to a temporary file that is not the canonical prose file. Then persist it:

```text
python -m ndl write-prose --scene <scene-id> --prose <temp-file>
```

That command writes only `prose/prose.md`. If canonical prose already exists, it archives that body under `prose/revisions/` before replacement. It does not modify `scene.yaml` and does not print the previous prose. Do not open the scene files to paste the body or to check the result.

Do not change the prescribed heatmap. Leave `chapter_id` and `source_spans` omitted until a chapter outline exists and the prose is aligned. Do not invent paragraph ranges.

Newly invented details on the page are not approved canon. Do not write them into world files, bios, or the scene card in this pass.

## Done

Write `domain/<world>/book1/scenes/<slug>/runs/<n>-write-scene-<slug>.yaml` with `next_action` naming the author review of the prose. Use the next unused book-wide run number. Record that the brief was assembled, that the pass was fresh generation, whether voice was loaded, that previous prose was omitted, and whether the novelist received only the creative prompt. Validate. Stop. Do not call `critique-scene` in this pass. Show the author the prose. Do not reopen `prose/prose.md` to quote it.
