---
name: write-scene
description: Write prose for one original scene from the assembled creative brief. Use only when the author says the scene is ready and asks to generate or revise that scene's prose. Does not critique the prose or change the prescribed target.
disable-model-invocation: true
---

# Write one scene

## Gate

Run only when the author has said the scene card, beats, and prescribed heatmap are ready for prose. If that instruction is missing, stop and say `specify-scene` is the open pass.

## Mode

Fresh generation and revision are different.

- Fresh generation writes the scene from the brief alone. Use this when the author asks to generate or regenerate the prose.
- Revision may use the current prose. Use this only when the author asks to revise existing prose.

## Inputs

The deterministic brief is the authoritative source of scene authoring context.

Fresh generation:

```text
python -m ndl brief --scene <scene-id>
```

Revision:

```text
python -m ndl brief --scene <scene-id> --revision
```

Read that brief. Do not assemble context by opening the scene files yourself.

On a fresh generation, do not open the destination scene Markdown file. Do not read its front matter or its body. The brief already carries the card fields the prose needs, and it omits previous prose. Do not read archived or rejected prose.

On a revision, previous prose may appear only because `--revision` put it in the brief. Still do not open the destination scene Markdown file.

The brief may include fictional truth the reader is not yet meant to know. Do not reopen the whole canon. Do not open `references/homeland/`.

Show the assembled brief to the author before writing if they asked to inspect it.

Fictional truth, author knowledge, and reader knowledge are distinct. Know the relevant fictional truth even when `reader_withhold` keeps it from the reader. Mystery comes from literary execution, not from writing in ignorance.

## Write

Narrative specifications describe intended outcomes and fictional events. They are not text to translate into prose. Literary execution belongs to this pass: dialogue, sensory detail, gesture, rhythm, atmosphere, and imagery, so long as they stay inside the approved direction and established truth.

Write the new prose to a temporary file that is not the scene Markdown file. Then persist it:

```text
python -m ndl write-prose --scene <scene-id> --prose <temp-file>
```

That command replaces the scene body and preserves the existing YAML front matter. It does not print the previous prose. Do not open the scene Markdown file to paste the body or to check the result.

Realize the beats. Do not copy beat wording onto the page. Do not explain a reader inference the events can carry. Honor `reader_withhold` by not explicitly revealing those truths. Implication, omission, and inference are allowed. Do not prescribe one method of withholding. Do not convert a withheld truth into a sentence about what did not happen. Keep every `author_requirements` sentence and every `required_text` line exact. Do not add canon. Do not change the prescribed heatmap.

Leave `chapter_id` and `source_spans` omitted until a chapter outline exists and the prose is aligned. Do not invent paragraph ranges.

## Done

Write `domain/<world>/book1/runs/<n>-write-scene-<slug>.yaml` with `next_action` naming the author review of the prose. Record that the brief was assembled, whether the pass was fresh or revision, whether voice was loaded, and whether previous prose was included. Validate. Stop. Do not call `critique-scene` in this pass. Show the author the prose you wrote. Do not reopen the scene file to quote it.
