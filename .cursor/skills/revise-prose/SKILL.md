---
name: revise-prose
description: Revise existing scene prose against a stated editorial objective. Use when the author asks to revise, correct, enrich, compress, or otherwise change prose that already exists. Treats the selected manuscript as the primary input, writes a separate candidate, and promotes canonical prose only after explicit author authorization.
disable-model-invocation: true
---

# Revise existing prose

Fresh generation and editorial revision are different skills. Use `write-scene` only when the scene has no generated prose, or when the author explicitly authorizes full regeneration. This skill treats the selected existing prose as a valued manuscript.

Literary judgment stays in this skill. Do not invent a scoring system, a version manifest, or a new approval path.

## Gate

Run only when generated prose already exists and the author asks to change it. If the author wants a first draft, stop and name `write-scene`. If the author asked only for critique, stop and name `evaluate-scene`.

One scene at a time. Do not regenerate later scenes because this revision changed continuity.

## Objective

Resolve the editorial objective from the author's request or from changed scene specifications. Separate the requested change from unrelated improvements.

Supported objectives include narrative alignment, journey integration, continuity correction, emotional enrichment, literary refinement, pacing or compression, and character or magical identity.

Record any passages or qualities the author wants preserved. If the request is ambiguous on a material creative point, stop and ask.

## Inputs

Reuse the existing context assembly. Do not open a whole book.

Before assembling the brief, confirm a current complete context selection exists. If none exists, if inspection reports that the stored selection is stale, or if source requests remain unresolved, run `select-context` first.

Assemble the revision brief:

```text
python -m ndl brief --scene <scene-id> --revision
```

The brief is the authoritative source of scene card, beats, heatmap, filtered bios, world and magic context, temporal worldstate, literary voice, and the selected baseline prose. Do not open `scene.yaml` or `prose/prose.md` to reconstruct that context.

If the scene's act row has `journey_tags`, read only that row. Tags are planning intent, not observed canon. Do not invent tags, and do not treat a missing tag as a defect.

List available versions when comparison or restoration is needed:

```text
python -m ndl prose-revisions --scene <scene-id>
```

Historical revisions and candidates are editorial material. They are not automatic narrative context. Do not feed them into observation, worldstate, or later-scene generation.

Exclude unnecessary future knowledge. Honor `reader_withhold` on the page. The author may know more than the reader.

## Gap analysis

Compare the baseline prose with current scene intent, beats, heatmap, and applicable journey tags.

Classify each requirement as already satisfied, partial, missing, contradicted, or no longer applicable. Identify effective passages to preserve. A new beat or tag does not automatically require new text. Already satisfied requirements need no edits.

Where earlier specifications are available, note meaningful changes. Do not reconstruct missing history.

## Intervention

Choose the least disruptive coherent intervention:

- no change
- surgical correction
- local enrichment
- passage restructuring
- substantial revision

Full regeneration requires explicit authorization. Prefer enriching existing interactions over disconnected insertions. Avoid gratuitous paraphrasing. Allow local restructuring when that is what makes the missing intent organic.

Preserve effective dialogue, characterization, imagery, voice, emotional texture, humor, rhythm, worldbuilding, and structure unless the objective requires changing them.

## Candidate

Write the revised candidate to a temporary file. Store it without replacing canonical prose:

```text
python -m ndl write-prose --scene <scene-id> --prose <temp-file> --candidate
```

That command writes the next `prose/revisions/prose-vN.md`. It does not change `prose/prose.md`, does not approve anything, and does not print the previous body as a substitute for the candidate.

If no prose change is warranted, say so and stop. Do not write a candidate that only paraphrases the page.

## Comparison

Compare the candidate with the original and with the objective. Report, concisely:

- intent fulfillment
- literary strengths preserved
- organic integration
- character consistency
- continuity
- reader knowledge
- unintended changes
- regressions
- material assumptions

Do not declare a winner from length, ornament, or candidate order. If the author wants a formal pairwise judgment, use `compare-prose`. Do not build automated scoring.

Show the author the candidate and the comparison. The author may compare further, accept, reject, or ask for another revision.

## Promotion

Canonical continuity changes only after the author explicitly authorizes promotion of a named version.

```text
python -m ndl promote-prose --scene <scene-id> --revision prose-vN
```

Promotion archives the previous canonical body under the next unused revision name, then writes the selected version to `prose/prose.md`. The selected revision file stays available. Promotion does not approve the prose.

After promotion, reconcile through existing mechanisms:

- The previous prose approval no longer matches if the body changed. Do not approve unless the author asks.
- Store a new draft observation with `observe-scene` when the page changed. Do not approve it unless the author asks.
- Derived worldstate follows that observation. Do not edit `worldstate.yaml` independently.
- Identify downstream scenes whose continuity or context may now be stale. Do not regenerate them.

If the author rejects the candidate, leave canonical prose unchanged.

## Done

Write `domain/<world>/book1/scenes/<slug>/runs/<n>-revise-prose-<slug>.yaml` with the next unused book-wide run number. Record the editorial objective, the baseline revision or canonical hash, the intervention chosen, whether a candidate was stored, and whether promotion was authorized. Validate. Stop. Show the author the candidate or the unchanged page. Do not start the next scene.
