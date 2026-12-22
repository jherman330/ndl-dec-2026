# Narrative Observer

Status: accepted for Iteration B

Date: 22 December 2026

## Context

Worldstate can record current conditions, but those records must come from actual prose rather than from prescribed beats. Observation is semantic work. Persistence, hashing, evidence checks, and identity resolution are deterministic.

## Decision

The Narrative Observer is a skill-driven semantic pass. `python -m ndl observe-brief` assembles deterministic inputs. The observer model writes a temporary observation. `python -m ndl observe-store` validates and stores it.

The scene observation artifact owns the complete observation, including proposed worldstate changes. Scene `worldstate.yaml` is derived from that observation so the same proposals are not independently edited in two places.

Draft prior state may be inspected only when `--include-draft` is requested. Observations remain draft. Initial worldstate remains draft until the author approves it.

Homeland study journals are unchanged. The observer applies to original-fiction scene directories.

## Consequences

- Scene directories may gain `observation.yaml` and `observations/history/`.
- Evidence excerpts are checked for existence in the identified prose version. Existence does not prove interpretation.
- Novelist prompts still do not consume observations or resolved worldstate.
- Approval and later-scene context integration remain Iteration C.
