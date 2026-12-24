# Narrative Observer contract

Status: implemented for Iteration B. Observations remain draft until author review.

The Narrative Observer reads actual scene prose and proposes continuity records for author review. It does not translate prescribed beats into observations, and it does not treat unapproved generated prose as authoritative.

The observer reconciles existing resolved state against the prose. It does not merely extract newly noticed conditions.

The novelist creates the story. The observer understands what the story established. The author decides what becomes authoritative. The NDL preserves the consequences.

## Inputs

Assemble inputs with `python -m ndl observe-brief --scene <scene-id>`.

- The scene id and current canonical prose
- The shared normalized prose hash
- The scene `temporal_scope`
- Resolved worldstate before the scene, including existing state identities
- Whether that prior state is authoritative, incomplete, or draft
- Relevant entity identities
- Relevant established fictional knowledge
- Continuity gaps and unresolved conditions
- Limited narrative specifications needed to recognize conflicts or withheld truths

Add `--include-draft` only for explicitly requested development inspection. Draft state is never silently treated as authoritative.

The observer operates on the page that exists. If the prose hash changes, previous observations become stale.

## Distinctions

The observer must keep these separate:

- Realized narrative events: what the prose establishes as having happened
- Worldstate changes: independently addressable conditions that the prose establishes, changes, ends, or marks unknown
- Newly introduced persistent fictional facts: knowledge that belongs in biographies, world files, or questions, not merely in current condition
- Temporary conditions: conditions that matter after the scene and do not automatically expire
- Immediate narrative continuity: scene-boundary circumstances that the next scene may need
- Character knowledge and beliefs: what a person knows or believes, distinct from world fact
- Reader revelations: what the page discloses to the reader
- Unresolved implications: possibilities the prose suggests and does not establish
- Potential canon and continuity conflicts: disagreements with established knowledge or resolved prior state
- Observed conditions versus observed events: a condition may be visible without the prose establishing when or how it began

## Reconciliation

The observer must:

- Reuse an existing state identity when the prose concerns a condition already resolved under that identity.
- Identify whether the prose establishes, changes, ends, or newly makes unknown a condition.
- Recognize when a temporary or immediate condition has explicitly ended.
- Distinguish an observed condition from an observed event that caused it.
- Avoid inventing causes, timings, or transitions that the prose does not depict.
- Supply direct prose evidence for each proposed observation.
- Avoid duplicating an existing condition under a newly invented key.
- Preserve uncertainty when the prose does not establish a definitive outcome.
- Avoid formalizing incidental details that have no meaningful continuity consequence.
- Record a reconciliation disposition for existing prior-state identities that the scene makes relevant.

Ordinary-life prose may establish that Kimmi is carrying another soldier's equipment. It does not, by that fact alone, establish when she took it or that the borrowed equipment was damaged. The observer must preserve that distinction.

If one shield in a column shows damage, do not identify it as a different shield from the one a character carries unless the prose makes that distinction. The damaged shield's identity remains unknown.

An unidentified person does not make an established partnership uncertain. Record no update to that partnership. Preserve uncertainty about the person's identity separately.

An unnamed person's action is an observed event or relationship manifestation. It is not character knowledge of that person's identity unless the prose establishes that knowledge.

Local familiarity belongs to the speakers on the page. Do not generalize it into a standing rule.

## Prohibitions

- Do not infer explanations that the prose does not establish.
- Do not promote literary imagery, character belief, intention, or speculation into authoritative fictional truth.
- Do not invent a previous value when the prior condition is unknown.
- Do not treat an omitted change as proof that the fictional condition remained unchanged.
- Do not invent a new key for a condition that already has an identity.
- Do not approve its own observations.
- Do not write novelist prose.
- Do not update biographies or world files from observations.

## Outputs

The current observation lives at `scenes/<slug>/observation.yaml`. Logical id `domain/<world>/book1/observations/<slug>`.

That artifact owns events, proposed worldstate changes, immediate continuity, new-fact proposals, character knowledge, reader revelations, unresolved implications, conflicts, reconciliations, and prose-version provenance.

`scenes/<slug>/worldstate.yaml` is derived from the observation's proposed worldstate changes. It is not an independently editable copy.

Historical observations stay under `scenes/<slug>/observations/history/`.

Proposed records remain draft until the author approves them. Only `stance: fact` may later enter authoritative factual worldstate. Beliefs, intentions, speculation, and contradicted claims remain representable for later knowledge integration.

## Approval boundary

Approving prose does not approve extracted consequences. An observation contributes authoritative continuity only after the corresponding prose version and the observation have been explicitly approved. Derived scene worldstate follows the observation and cannot be approved independently.

The observer brief includes relevant established knowledge and prior-state identities. It does not dump unrelated future book developments, and it does not repeat resolved facts already present in prior state.
