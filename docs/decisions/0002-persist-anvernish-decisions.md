# Persist Anvernish decisions

Status: accepted

Date: 21 December 2026

## Context

Anvernish talk lands in `domain/anvernish/raw/`. The decision log in `domain/anvernish/raw/decisions.md` records locks, opens, and contradictions. Review replies can still restate an old contradiction after the author has closed it.

## Decision

Standing Anvernish decisions are also written as records in `docs/decisions/`, in the same form as `docs/decisions/0001-file-spine.md`. Each record names the question, the decision, and the files that now follow it. Later work cites the record instead of reopening the closed question.

Raw talk stays in raw. A later lock still stands over an older raw sentence. The record is how we say the question was addressed.

## Consequences

- A closed contradiction is marked addressed in the decision log and given a record here.
- The archived spine and other emptied drafts stay history. Later locked content is what working files follow.
- Open items stay open until a later record closes them.
