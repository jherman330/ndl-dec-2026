# Enrichment application follow-up

Status: accepted, implemented by observation-journal contributions

Date: 22 December 2026

## Context

Observation can propose undeclared established identities, newly named characters, unnamed people who may deserve persistent identities, enduring character information, and other canon additions. Approving an observation must not write biographies or world files.

## Decision

Observation still captures structured, evidence-backed enrichment proposals only.

The author may later accept or reject those items with `python -m ndl enrich`. Accepted items remain on the observation. They are projected into later applicable context. Foundational biographies and world files are not rewritten automatically.

A newly named person may receive a lightweight identity stub. Persistent facts about that person remain observation contributions until independently authored. Later scene-card cast updates remain author-approved.

See `docs/decisions/0044-observations-as-contribution-journal.md`.

## Consequences

- Draft observations may carry `enrichment`.
- Existing observations without `enrichment` remain valid.
- Accepting enrichment does not rewrite foundational canon files.
