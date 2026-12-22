# Enrichment application follow-up

Status: follow-up, not implemented

Date: 22 December 2026

## Context

Observation can now propose undeclared established identities, newly named characters, unnamed people who may deserve persistent identities, enduring character information, and other canon additions. Approving an observation must not write biographies or world files.

## Decision

This implementation captures structured, evidence-backed enrichment proposals only.

A later workflow should let the author review accepted proposals and apply them. That workflow should be able to:

- establish a persistent identity and a lightweight biography for a named person the novelist introduced, such as a watch soldier the author wants to keep
- add enduring details to established character biographies
- add enduring details to places, cultures, institutions, and other world files
- update later scene cards when a newly established identity becomes part of the expected cast

Application remains an explicit authoring pass. It is not a side effect of observation approval.

## Consequences

- Draft observations may carry `enrichment`.
- Existing observations without `enrichment` remain valid.
- Canon files stay unchanged until a later approved application pass.
