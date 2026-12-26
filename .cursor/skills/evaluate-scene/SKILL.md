---
name: evaluate-scene
description: Select and sequence literary evaluators for one original scene that already has prose. Use when the author asks to evaluate, critique, or judge a generated scene. Runs one evaluator, keeps the blind reader isolated, and stops before rewriting prose.
disable-model-invocation: true
---

# Evaluate one scene

Read `docs/literary-evaluation.md`. Resolve the scene with `python -m ndl resolve --id <scene-id>`. Evaluate only generated prose. A placeholder body is not ready for evaluation. Run one evaluator skill, then stop, unless the author asked for the full sequence.

## Select

Always, and in this order:

1. `blind-reader` before any informed evaluator.
2. `evaluate-prose`
3. `audit-prose-patterns`
4. `evaluate-intent`
5. `evaluate-canon`
6. `evaluate-narrative-logic`
7. `score-observed`
8. `compare-reader`
9. `synthesize-evaluation`

`evaluate-narrative-logic` is mandatory for every full literary scene validation, not only combat or scenes with a known continuity defect. Run it after the blind reader and before synthesis. A specifically requested single-evaluator pass remains a single pass.

Also run `evaluate-dialogue` when the prose contains speech. Run `evaluate-combat` when the scene contains a fight or a magical confrontation.

Do not run dialogue evaluation on a scene with no dialogue. Do not run combat evaluation on a scene with no fight.

## Do not

Do not rewrite prose. Do not change canon or world state. Do not give the blind reader the scene card.
