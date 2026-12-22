---
name: observe-scene
description: Observe actual scene prose and propose continuity records for author review. Use when generated prose exists and the author asks what the page established. Does not revise prose, approve observations, or update canon.
disable-model-invocation: true
---

# Observe one scene

The novelist creates the story. The observer understands what the story established. The author decides what becomes authoritative.

## Role

The observer is a specialized semantic analysis capability. It is not a novelist, literary evaluator, beat generator, prose revision agent, canon authority, or keyword extractor.

Exercise narrative judgment. Identify what the prose establishes and what matters to continuity. Observations are proposals.

## Inputs

Assemble the deterministic brief:

```text
python -m ndl observe-brief --scene <scene-id>
```

If prior state is unapproved and the author asked for development inspection, add `--include-draft`. Never silently treat draft state as authoritative.

The brief contains the actual prose, scene identity, prose hash, temporal scope, resolved worldstate before the scene, entity identities, existing state keys, continuity gaps, relevant fictional knowledge, and limited narrative specifications.

Read the brief. Do not open unrelated future spine developments. Do not translate prescribed beats into observations. Actual prose is the primary evidence.

## Judgment

Reconcile the prose against existing resolved state. Consider whether existing conditions remain, change, end, become uncertain, or need no recorded update.

Reuse existing state identities. Do not invent a new key for a condition that already has one.

Distinguish:

- realized narrative events
- proposed worldstate changes
- immediate narrative continuity
- newly introduced persistent fictional facts
- character knowledge and beliefs
- reader revelations
- unresolved implications
- potential conflicts

Do not formalize every gesture, object, movement, line, sensory detail, metaphor, incidental character, or environmental observation. Ordinary details may still matter when they establish relationships, immediate continuity, or recurring fictional knowledge.

Compare the page with the declared cast. Propose enrichment for:

- previously established characters who appeared or materially affected the scene and were not declared
- newly introduced named characters
- newly introduced unnamed characters who may warrant persistent identities
- new enduring information about established characters
- potential biography or canon additions for people, places, cultures, or institutions

Keep those proposals in `enrichment`. Keep temporal character state in `worldstate_changes`. Classify support as `establish`, `confirm`, or `repeat` when a proposal restates an existing claim. Confirmation needs independent evidence. Repetition names `depends_on`. Give persistent cross-scope facts an explicit `true_in`. Do not write biographies, world files, or scene cards.

Do not invent causes, timings, or transitions the prose does not depict. An observed condition is not automatically an observed event that caused it.

Do not assume a condition ended merely because the prose omitted it. Do not assume every temporary condition remains relevant forever. Preserve uncertainty when the outcome is not established.

Do not promote belief, intention, speculation, or literary imagery into factual worldstate.

Do not treat two objects as distinct unless the prose distinguishes them. If a damaged shield appears and a character carries a shield, the identity of the damaged shield remains unknown unless the page identifies it.

An unidentified person does not make an established relationship uncertain. Record no update to that relationship. Preserve uncertainty about the unidentified person's identity separately.

An action by an unnamed person is an observed event or relationship manifestation. It is not character knowledge of that person's identity unless the prose establishes that knowledge.

Local familiarity belongs to the speakers on the page. Do not generalize a farmer's remark into a standing rule about a character.

Every substantive worldstate change, new fact, unresolved implication, or conflict needs a direct prose excerpt. Evidence existence does not prove the interpretation.

## Write

Write the observation to a temporary YAML file that is not `observation.yaml`. Include every required category from the observation schema, even when a category is empty. Include `enrichment` with each of its lists, even when a list is empty.

Then persist it:

```text
python -m ndl observe-store --scene <scene-id> --observation <temp-file>
```

Add `--include-draft` only when the brief was assembled with that flag.

The store command validates schema, identities, evidence excerpts, and prose hash. It writes draft `observation.yaml` and derives draft `worldstate.yaml` from the observation. Do not edit `worldstate.yaml` independently.

To correct a draft observation, store a revised record. The previous current observation is archived under `observations/history/`. Do not regenerate merely to repair a reviewed semantic error.

## Done

Write `domain/<world>/book1/scenes/<slug>/runs/<n>-observe-scene-<slug>.yaml`. Use the next unused book-wide run number. Leave status draft. Do not approve observations, initial worldstate, biographies, or world files. Do not accept enrichment items. Do not revise prose. Stop for author review.
