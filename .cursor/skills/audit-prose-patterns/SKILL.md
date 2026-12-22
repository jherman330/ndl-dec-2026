---
name: audit-prose-patterns
description: Find stylistic habits that weaken a specific passage, such as melodrama, repeated contrast, or explained feeling. Use during scene evaluation. Does not treat a pattern as proof of AI authorship and does not ban words mechanically.
disable-model-invocation: true
---

# Audit prose patterns

Read the scene prose and `domain/<world>/voice.md`. Look for melodrama, artificial profundity, metaphor pile-up, inflated diction, repeated cadence, contrast formulas, explained emotion, generic fantasy diction, ornamental adjectives, polished interchangeable speech, announced foreshadowing, and ordinary events treated as portent.

A pattern is a finding only when it weakens this passage. Intentional repetition is not a defect. Quote the passage, say the literary problem, and suggest a correction. Do not call the text AI-written.

Write the evaluation under `domain/<world>/book1/scenes/<slug>/evaluations/`. The first file may be `<slug>-audit-prose-patterns.md`. A later pass writes a new file and does not overwrite. If the prose is clean, write a positive observation and do not invent a defect.
