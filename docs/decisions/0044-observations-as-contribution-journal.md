# Observations as the contribution journal

Status: accepted

Date: 22 December 2026

## Context

Scene-derived continuity and enrichment need provenance, revision history, and reversibility. A separate journal subsystem would duplicate the observation lifecycle.

## Decision

Approved observations are the authoritative source of accepted scene-derived contributions. Foundational biographies and world files remain independently authored.

Accepted enrichment items receive stable contribution ids of the form `{observation-id}@{revision}#{item-id}`. Each accepted item keeps source scene, prose hash, observation revision, approval provenance, subject, temporal applicability, support classification, and evidence.

Support is `establish`, `confirm`, or `repeat`. Confirmation is independent support. Repetition does not keep a condition or fact alive after its origin is superseded.

A newly named person may receive a lightweight identity stub with origin provenance. Facts about that person remain observation contributions. If the originating contribution is superseded and no independent support remains, the identity is reported as potentially orphaned. It is not silently deleted, and it is not treated as established.

Temporal state changes continue through worldstate. Persistent cross-scope facts use explicit `true_in` applicability. Childhood-only conditions do not automatically become book-present opening state.

Local history preserves previous prose, approval records, and a coherent scene revision snapshot. Historical revisions remain inspectable and do not contribute to active narrative context. Git remains complementary file-level recovery.

Supersession of one scene or a declared group begins with a non-mutating preview. Apply requires explicit author authorization. Group apply snapshots first and restores if a later step fails. Downstream prose is not regenerated. Scene-card cast and dependency updates remain author-approved.

A planned beat is an intention. It does not independently preserve realized state after the scene that realized it has been superseded.

## Consequences

- `python -m ndl enrich` accepts or rejects observation enrichment items.
- `python -m ndl supersede --preview` reports impact without mutating files.
- Accepted opening contributions enter context inventory for later scenes.
- Rejected or superseded enrichment does not enter authoritative context.
