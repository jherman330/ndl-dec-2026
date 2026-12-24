# Fresh prose isolation

Status: accepted

Date: 22 December 2026

## Context

A scene Markdown file holds both the card and the prose. Opening that file during a fresh generation exposes the authoring agent to the previous body, even when the brief omitted it.

## Decision

The deterministic brief is the authoritative source of scene authoring context. Fresh generation does not open the destination scene Markdown file. Revision may include existing prose only through `python -m ndl brief --scene <scene-id> --revision`.

`python -m ndl write-prose` replaces the canonical scene body. For a scene-centric scene that body is `prose/prose.md`. It does not return the previous prose. Editorial revision of existing prose is a separate pass.

## Consequences

- `write-scene` reads the brief and persists prose through `write-prose`.
- Fresh generation and revision stay distinct.
- Scene cards, beats, heatmaps, schemas, and the voice file are unchanged by this decision.
