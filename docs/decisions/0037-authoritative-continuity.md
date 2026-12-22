# Authoritative continuity integration

Status: implemented for Iteration C, awaiting author review

Date: 22 December 2026

## Context

Narrative observations can record what a scene established, but those records must not become continuity until the author approves both the prose and the extracted consequences. Worldstate is not the complete representation of narrative continuity. Subsequent scenes also need recent events, immediate circumstances, unfinished activities, commitments, unresolved implications, and relationship manifestations.

## Decision

Approval is explicit. The author may approve initial worldstate, scene prose, and a complete reviewed observation. Approving prose does not approve extracted consequences. An observation contributes authoritative continuity only when the corresponding prose version and the observation are approved. Derived scene worldstate follows its source observation and cannot be approved or edited independently.

Approved scene consequences enter deterministic worldstate resolution. Temporal scope isolation, identity reuse, initial baseline requirements, sequential reconciliation, prose-hash freshness, historical records, conflict reporting, completeness reporting, and exclusion of rejected, superseded, and non-factual stances remain in force.

Approved observation content is available to context selection. Immediate predecessor continuity is distinct from enduring worldstate. A previous presented scene is not assumed to share temporal scope or fictional chronology. Continuity is selected by the target scene's characters, locations, entities, intent, events, scope, and preceding circumstances.

The novelist receives a literary projection of relevant fictional conditions and narrative continuity. Raw observation records, worldstate records, evidence metadata, approval metadata, and resolver diagnostics stay outside the creative prompt. Prior observations are opportunities, not mandatory beats. Uncertainty remains visible.

The observer may receive broader context than the novelist, but unrelated future narrative information and duplicated state facts are reduced.

## Consequences

- `python -m ndl approve` and `python -m ndl reject` record explicit decisions.
- Live Anvernish artifacts remain unapproved until the author approves them.
- Context selection becomes stale when relevant approved observations or worldstate inputs change.
- Homeland journals and Homeland brief behavior remain compatible.
