---
name: compare-prose
description: Compare two prose candidates without using model identity or candidate order as evidence. Use when the author asks which revision or draft is stronger. Evaluates both orders and allows a tie.
disable-model-invocation: true
---

# Compare prose

Label the candidates A and B. Do not record which model or person wrote them in the judgment. Judge A against B, then B against A. Allow a tie and uncertainty. Do not prefer the longer or more ornate passage for that reason alone.

Write `domain/<world>/book1/evaluations/<slug>-compare-prose.md` with `context_mode: comparative`. If the two orders disagree, set `consistent: false` and do not declare a winner.
