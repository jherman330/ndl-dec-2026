# Worldstate foundation

Status: accepted for Iteration A

Date: 22 December 2026

## Context

Persistent fictional knowledge describes the world. Continuity also needs the current condition of that world, the events that changed it, and the immediate circumstances that connect one scene to the next. Homeland journals already record scene-level changes, but they are draft study records, not approved original-fiction continuity.

## Decision

Original fiction extends the existing `world-state` artifact type. Homeland journals remain valid without keyed entries, temporal scopes, or prose hashes. Draft Homeland journals are not treated as approved authoritative continuity. Homeland brief behavior stays unchanged.

Book One stores initial conditions in `domain/<world>/book1/worldstate/initial.yaml`. Each scene may later store incremental changes in `scenes/<slug>/worldstate.yaml`. The scene file is not a snapshot. Derived resolved state is inspection output, not an independently editable source of truth.

A continuity-relevant condition is identified by temporal scope, subject, dimension, and key. Updating one capability, possession, injury, or relationship condition does not replace the others. An explicit change can supersede a previous value for the same identity. Legacy Homeland changes without those fields remain schema-valid and are not folded into original-fiction resolution.

A scene may declare optional structural `temporal_scope`. That value is available before prose and before a scene worldstate sidecar exists. Scope identifiers are book data. Historical scopes do not overwrite present-day state. Within a scope, presentation order is the initial sequencing mechanism. Presentation order is not necessarily fictional chronology. Iteration A does not propagate changes between scopes.

Only approved, applicable, and non-stale changes contribute to authoritative resolved state. A rejected individual change stays non-authoritative even if its file is approved. Staleness is derived from the shared prose hash. Draft initial worldstate is inspectable and is not novelist context.

Temporary and immediate conditions persist until an applicable change ends or invalidates them. They do not expire automatically at the next scene boundary. Not every realized event becomes a permanent worldstate entry.

## Consequences

- Live scene cards may gain `temporal_scope`. Literary fields stay unchanged.
- A draft Anvernish initial worldstate may be prepared for author review. It is not approved by this decision.
- `python -m ndl worldstate` inspects resolved state. Context selection may become stale when scene metadata or worldstate inventory changes.
- Narrative Observer extraction is Iteration B. Novelist-prompt consumption remains Iteration C.
- Original-fiction scene records require keyed identities, explicit effects, scope, and prose hash. Homeland journals remain compatible.
- Unkeyed original-fiction changes are excluded. Non-factual stances do not enter authoritative factual state.
- Completeness requires an approved initial baseline. A later approved observation cannot by itself make resolution complete.
