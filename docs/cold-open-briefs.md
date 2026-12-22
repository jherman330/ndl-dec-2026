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

The fresh brief is printed by:

```text
python -m ndl brief --scene domain/anvernish/book1/scenes/000-cold-open
```

It includes literary intent, reader learning, reader wonder, exact author requirements, disclosure constraints that do not name the hidden identities, transition, POV, beat actions, heatmap scores without rationales, and voice guidance from section 1 onward.

It excludes summary, observed feeling, question `world_truth`, evaluations, unrelated canon, and previous prose.

The approved opening sentence is preserved exactly:

`He existed before time and space knew which direction to go.`
