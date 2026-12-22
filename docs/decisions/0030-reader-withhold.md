# Reader withhold

Status: accepted

Date: 22 December 2026

## Context

`withhold` began as a disclosure constraint. Later briefs also kept hidden answers away from the prose writer. That made mystery depend on the writer not knowing the truth.

## Decision

A scene may carry `reader_withhold`, an optional list of fictional truths that should not yet be explicitly revealed to the reader. It is a creative dimension beside literary intent, reader learning, and reader wonder.

Fictional truth, author knowledge, and reader knowledge are distinct. The authoring agent should know the relevant fictional truth even when that information is intentionally withheld from the reader. Mystery should be created through literary execution, not by depriving the writer of information.

Beats name actual events, including withheld truths. Evaluation checks premature disclosure, excessive obscurity, and appropriate inference. The author keeps freedom in how information is withheld or implied.

`withhold` remains valid on older cards. Existing scene and beat files are not rewritten by this decision.

## Consequences

- `schemas/scene.schema.json` allows `reader_withhold`.
- The creative brief includes relevant fictional truth for the author.
- `specify-scene`, `capture-beats`, `write-scene`, `evaluate-intent`, and `compare-reader` honor the new field.
