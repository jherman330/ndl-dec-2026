# Narrative context resolution

Status: accepted

Date: 22 December 2026

## Context

Lexical matching assembled fragmented and sometimes irrelevant fictional context. The novelist needs coherent established knowledge. The novelist must not retrieve that knowledge.

## Decision

Scenes may declare optional `dependencies`. Logical artifact ids are preferred. Stable slugs resolve deterministically against existing headings, biography names, and named entities. Ambiguous references are reported.

`python -m ndl context-inventory` prepares a deterministic catalog. A separate semantic selection invocation returns selected sections and a proposed projection with provenance. `python -m ndl context-select` validates identifiers and stores a derived selection record. `python -m ndl brief` stays deterministic and uses only a current selection whose input hash still matches.

Selection records are derived, not authoritative. Historical records remain for traceability. Provenance validation does not prove semantic accuracy.

The resolver distinguishes withheld truths, unresolved questions, proposed future developments, and contradictions. It does not invent missing answers.

Worldstate resolution is a narrow interface. Missing worldstate and temporal uncertainty are reported. The worldstate lifecycle is not implemented in this decision.

## Consequences

- Live scene cards may gain structural dependency metadata. Other creative fields stay unchanged.
- Homeland scenes without dependencies remain valid. Original-fiction authored scenes now declare dependencies; see `0040-scene-cast-and-biography-filter.md`.
- Homeland brief behavior stays on the legacy path.
- Future scene and beat workflows propose dependencies for author review.
