---
name: validate-analysis
description: Challenge a reverse-engineering sample for coverage gaps, unsupported claims, and scoring jumps. Use after scene cards and observed heatmaps exist. Writes an evaluation file and does not edit the subject artifacts.
disable-model-invocation: true
---

# Validate a sample

Read the scene cards, their beat files, the heatmaps, and the rubric for the sample only. Run `python -m ndl validate` first and report mechanical errors separately.

Write `references/homeland/evaluations/<scope>.md` with front matter `type: evaluation`. Each challenge names `target_id`, the claim, the reason, and a locator when the text contradicts the claim. Set `severity` to `note`, `question`, or `defect`, and set `suggested_skill` to the skill that should regenerate the artifact.

An enrichment check uses a new file, such as `chapter-01-enrich.md`. It does not replace the segmentation evaluation. Look for reader knowledge that the span does not support, a reader question whose state the span does not support, and an emotional intent that only restates a character's feeling. Entering, leaving, and the transition are one move. A transition that does not connect the two emotions is a defect.

A question marked `introduced` should be the first scene for that id. `reinforced` and `partially_answered` should press a question an earlier scene opened. `resolved` should close it. The same id keeps the same text.

`character_revelation` is the change in what the reader understands about a person. `character_development` is the change in the person. A rationale that uses one dimension to mean the other is a defect.

A journal `before` should be the prior state, and `fact` the state after. A domain that does not match the change is a defect. A thread named only in the journal is not required to have a thread file.

Look for paragraphs in no scene, overlapping spans, facts or scores without locators, beat types that contradict their function, journal contradictions, unresolved ids, and dimension jumps of 4 or more between adjacent scenes with no rationale for the change.

Do not edit the scene cards, beat files, heatmaps, or bios. A failed check names which skill should regenerate the artifact.
