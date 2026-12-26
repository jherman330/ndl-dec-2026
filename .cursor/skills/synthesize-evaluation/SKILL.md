---
name: synthesize-evaluation
description: Consolidate literary evaluation findings for one scene into an editorial report. Use after the selected evaluators have written their files. Deduplicates findings, separates defects from preferences, and does not rewrite prose.
disable-model-invocation: true
---

# Synthesize an evaluation

Read the literary-evaluation files for the scene whose `prose_hash` matches the current normalized prose. If more than one current file exists for the same skill, stop and ask which one to use. Historical reports stay readable and are not treated as current findings. Keep the source skill on each finding. Merge duplicates. Put canon contradictions and intent contradictions first. Keep preferences labeled as preferences. Keep positive findings.

For a full literary validation, require a current `evaluate-narrative-logic` report alongside the other selected evaluators. If missing, report the validation as incomplete and request that pass; a synthesis of a specifically requested partial evaluation remains partial. Do not treat a historical report as current.

Say whether the prose is ready for author review. Recommend only changes that address a finding. Do not rewrite the prose. Do not drop a critical finding because other scores are high.

Write the synthesis under `domain/<world>/book1/scenes/<slug>/evaluations/`. The first file may be `<slug>-synthesis.md`. A later pass writes a new file and does not overwrite.
