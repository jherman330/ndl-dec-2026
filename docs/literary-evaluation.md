# Literary evaluation

The author-facing workflow for judging original prose. Scores are advisory. The author decides.

## What stays separate

| Concern | Artifact | Question |
|---|---|---|
| Presence | heatmap, `fantasy.v1` or `fantasy.v2` | How strongly is this quality present? |
| Prose quality | literary-evaluation, `prose-quality.v1` | How well is the writing executed? |
| Intent | literary-evaluation, `intent.v2` | Did the prose realize literary intent, reader learning, reader wonder, reader withhold, and the beats? |
| Reader | literary-evaluation, context `blind` | What does a reader appear to take away? |
| Canon | literary-evaluation | Does the prose contradict established truth? |
| Narrative logic | literary-evaluation, `narrative-logic.v1` | Given what characters know, can do, and want at that moment, do their actions, omissions, reactions, and outcomes make sense? |
| Patterns | literary-evaluation | Is a stylistic habit hurting this passage? |

A scene can match its heatmap and still be poorly written. A well-written scene can still miss its intent. Do not average these into one score.

## Order

1. `blind-reader` reads only the prose and earlier approved prose. It does not read the card, bios, or canon.
2. In a full literary validation, run `evaluate-prose`, `audit-prose-patterns`, `evaluate-intent`, `evaluate-canon`, `evaluate-narrative-logic`, and `score-observed`; also run `evaluate-dialogue` if there is speech and `evaluate-combat` if there is a fight. Narrative logic is mandatory for every full scene validation, including quiet scenes. It checks consequential omissions as well as actions; synthesis deduplicates overlap with canon and combat.
3. `compare-reader` compares the blind report with reader learning, reader wonder, and reader withhold. It looks for premature disclosure, excessive obscurity, and appropriate inference.
4. `synthesize-evaluation` consolidates findings. It does not rewrite prose.
5. A revision happens only if the author asks, and it does not overwrite the original.
6. `compare-prose` may compare original and revision in both orders.
7. World state changes only after the author approves.

`evaluate-scene` selects the passes. `author-book` still stops for the author before prose.

## Invoke

Ask to evaluate a scene that already has prose. Name the scene. The agent follows `evaluate-scene`. Ask for full literary validation to run the full sequence, including narrative logic. A named single-evaluator request remains a focused pass. Mechanical `python -m ndl validate` checks artifacts and schemas; it does not perform semantic literary evaluation.

## Files

A literary evaluation lives in `domain/<world>/book1/scenes/<slug>/evaluations/`. The first file for a skill may be `<slug>-<skill>.md`. A later pass writes a new file and does not overwrite. The older Homeland `<slug>.md` evaluation file remains the short challenge record.

`prose_hash` is the SHA-256 of the normalized prose text. A finding whose hash does not match the current prose is historical relative to the current version. That mismatch does not invalidate the historical evaluation. Current-version comparison uses the matching hash.

## Limits

A simulated reader is a hypothesis. Historical Homeland heatmaps stay on `fantasy.v1`. New heatmaps use `fantasy.v2`, which can score wonder. Do not reward prose for repeating the scene specification. Paragraph locators wait for a chapter span. Until then the locator is the scene id and the evidence is a quoted passage.
