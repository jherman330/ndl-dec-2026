---
name: synthesize-evaluation
description: Consolidate literary evaluation findings for one scene into an editorial report. Use after the selected evaluators have written their files. Deduplicates findings, separates defects from preferences, and does not rewrite prose.
disable-model-invocation: true
---

# Synthesize an evaluation

Read every literary-evaluation file for the scene. Keep the source skill on each finding. Merge duplicates. Put canon contradictions and intent contradictions first. Keep preferences labeled as preferences. Keep positive findings.

Say whether the prose is ready for author review. Recommend only changes that address a finding. Do not rewrite the prose. Do not drop a critical finding because other scores are high.

Write `domain/<world>/book1/evaluations/<slug>-synthesis.md`.
