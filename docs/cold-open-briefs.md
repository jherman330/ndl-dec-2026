# Cold-open creative briefs

## Before

Pass 2 was not assembled by a brief command. `write-scene` told the agent to read the scene card, beats, prescribed heatmap, question files, and voice. In that pass the agent also opened the archived pass-one prose.

The live card then contained:

- description, narrative intent, scene objective
- reader knowledge that restated the events
- reader inference
- withhold lines that named the dragon, Avernesh, and the sun
- reader questions
- entering, leaving, and transition emotions
- transition and POV

The beats included `reader_change: Wonder at his incomprehensible scale.`

The heatmap was `fantasy.v1` with long rationales and no wonder score.

The question files included `world_truth`, including that the presence is the dragon and the fire becomes the sun.

The previous prose was available.

## After

The fresh creative prompt is printed by:

```text
python -m ndl brief --scene domain/anvernish/book1/scenes/000-cold-open
```

Engineering provenance is printed separately with `--inspect`.

It includes a novelist assignment, relevant fictional context, literary intent, reader learning, reader wonder, reader withhold when present, relevant fictional truth for the author, exact author requirements, transition, POV, beat actions, heatmap scores as literary guidance, and voice guidance.

It excludes summary, observed feeling, evaluations, historical raw discussion, engineering inspection, and previous prose. Question `world_truth` is author knowledge. The page still honors reader withholding. Lexical context selection cannot prove semantic relevance.

Fresh generation reads that brief. It does not open `scene.yaml` or `prose/prose.md`. New prose is stored with `python -m ndl write-prose`, which writes only `prose/prose.md` and does not print the previous body. Revision is a separate `revise-prose` pass and uses `--revision` when the current prose is needed.

The approved opening sentence is preserved exactly:

`He existed before time and space knew which direction to go.`
