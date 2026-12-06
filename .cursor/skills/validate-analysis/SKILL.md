---
name: validate-analysis
description: Challenge a reverse-engineering sample for coverage gaps, unsupported claims, and scoring jumps. Use after scene cards and observed heatmaps exist. Writes an evaluation file and does not edit the subject artifacts.
disable-model-invocation: true
---

# Validate a sample

Read the scene cards, heatmaps, and rubric for the sample only. Run `python -m ndl validate` first and report mechanical errors separately.

Write `references/homeland/evaluations/<scope>.md` with front matter `type: evaluation`. Each challenge names `target_id`, the claim, the reason, and a locator when the text contradicts the claim.

Look for paragraphs in no scene, overlapping spans, facts or scores without locators, reader claims marked observed, beat types that contradict their function, journal contradictions, unresolved ids, and dimension jumps of 4 or more between adjacent scenes with no rationale for the change.

Do not edit the scene cards, heatmaps, or bios. A failed check names which skill should regenerate the artifact.
