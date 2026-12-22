---
name: select-context
description: Select and project fictional context for one original scene. Use after a scene card and beats exist, and before assembling the novelist brief. Does not write prose.
disable-model-invocation: true
---

# Select context for one scene

The orchestrator manages this invocation. The novelist does not retrieve context.

## Inputs

```text
python -m ndl context-inventory --scene <scene-id>
```

The inventory is deterministic. It lists resolved dependencies, the declared cast, a biography catalog without undeclared biography text, source sections, preceding events, approved narrative continuity, approved current conditions, linked questions, worldstate status, and the current `input_hash`.

The declared cast is an expectation, not an allowlist. Biography inclusion does not mean every biography section should reach the novelist.

## Selection

Read the inventory. Do not open raw discussion. Do not invent fictional facts.

Return both:

- selected source sections, each with `source_id`, `section_id`, and rationale
- a proposed coherent projection of the relevant fictional knowledge, with provenance references

Optimize for sufficient relevant knowledge, not the smallest prompt. When unsure whether established information is useful, retain meaningful context.

Character and monster dependencies, and cast ids that resolve to biographies, must retrieve the relevant biographies. Then choose the biography sections and facts useful for this scene. Do not discard personality, relationships, behavior, or history merely because the beats omit them.

Project viewpoint familiarity from the cast: personal knowledge, recognition by sight, reputation, or a stranger. Preserve the distinction between knowing someone and knowing that person's name. Preserve `reader_withhold`: the novelist may know an identity the reader is not yet given.

Distinguish persistent character knowledge from later narrative developments. Prefer biography `facts` with `true_in` when they are present. Include facts applicable at the beginning of the scene. Leave intended scene events to the beats. Keep withheld truths available as author knowledge. Exclude future facts rather than listing them as not yet true. If worldstate cannot confirm temporal status, keep the limitation visible. Do not invent worldstate. Do not carry later-scope or later-book character developments backward into an earlier scene. Personality and relationships may change.

Use approved resolved worldstate, approved narrative observations, and accepted scene-derived contributions when they are present. Include accepted opening contributions that apply at the beginning of the scene. Leave rejected, repeated-only, superseded, and later-scene contributions out. Do not treat a planned beat as an established current condition. Select by the target scene's characters, locations, entities, literary intent, intended events, temporal scope, and relevant preceding circumstances. Preserve narrative momentum: recent realized events, immediate scene-boundary circumstances, temporary conditions, unfinished activities, commitments, unresolved implications, relationship manifestations, and relevant newly introduced details.

Distinguish immediate predecessor continuity from enduring worldstate. Do not assume that the previous presented scene shares the target scene's temporal scope or directly precedes it in fictional chronology. Do not include unrelated observations from another scope. Do not include every resolved state entry or every observation category. Do not treat prior observations as mandatory beats. Preserve uncertainty. Do not present an unresolved implication as established fact.

When projecting continuity, write one concise literary account of the relevant preceding circumstances. Do not repeat the same information merely because it appears in more than one observation category. Keep unspecified implications visible without turning them into creative prohibitions. Preserve explicit author-reserved decisions and reader-withholding requirements.

Distinguish four kinds of knowledge:

- Relevant established fictional knowledge.
- Relevant current narrative state.
- Future narrative knowledge that is useful for intentional foreshadowing or continuity.
- Future narrative knowledge that is irrelevant to the current scene.

Labeling information as future knowledge does not justify including it. Exclude irrelevant future information rather than listing it as not yet true. Preserve relevant future knowledge when it serves a legitimate narrative purpose. Do not use scene-specific exclusion lists. Do not aggressively minimize context or remove useful fictional richness.

Preserve established facts, limitations, uncertainty, temporal distinctions, unresolved questions, and genuine contradictions. Do not silently resolve conflicts. Do not treat an unanswered question as a withheld truth.

Required dependency sources must appear in `selected`.

If the catalog shows an established biography that this scene needs and the inventory omitted, put that source id in `requested_sources`. Do not invent its contents. Do not select a source that is absent from the inventory.

Write the selector output to a temporary YAML file that is not the stored selection record. Include the inventory `input_hash` and the inventory `inventory_includes`.

## Discovery

A selection with unresolved `requested_sources` is not final.

If the first selection requests additional sources:

1. Rebuild the inventory with one `--include` for each requested id:

```text
python -m ndl context-inventory --scene <scene-id> --include <source-id>
```

2. Repeat selection once against that expanded inventory.
3. If every request now resolves, store the completed selection.
4. If a request still cannot be resolved, stop and surface it for author review. Do not loop.

Store only a completed selection, with empty `requested_sources`.

## Store

```text
python -m ndl context-select --scene <scene-id> --selection <temp-file>
```

That command validates identifiers and provenance, then stores a derived selection record. A stored selection is not an authoritative narrative artifact. The stored record keeps `inventory_includes` so a later brief rebuilds the same inventory.

If relevant inputs change, the stored selection becomes stale and must not be reused.

## Done

Stop. Do not call `write-scene` in this pass. The author reviews the assembled creative prompt before prose.
