# Scene-centric storage

Status: accepted

Date: 22 December 2026

## Context

Anvernish Book One stored each scene across type folders. Opening one scene meant gathering the card, beats, heatmap, evaluations, and runs from separate directories. Homeland remains a study book and keeps its artifact-centric layout.

## Decision

Anvernish Book One scenes live in `domain/anvernish/book1/scenes/<slug>/`. The card is `scene.yaml`. Literary content is `prose.md`. Beats, the prescribed heatmap, evaluations, and scene-owned runs live in that directory. Shared questions, the spine, voice, and world files stay at their existing scopes.

Logical ids stay stable. `python -m ndl resolve --id <id>` maps a logical id to one physical file and reports a conflict if two authoritative files exist. Homeland keeps path identity.

Word count is derived from `prose.md`. Scene-centric cards do not store `word_count`. Fresh generation still uses the brief and does not open the scene files. `write-prose` writes only `prose.md`.

Later prose organization moved canonical literary content to `prose/prose.md`. See `docs/prose-organization.md`.

## Consequences

- Opening a scene directory shows the live authoring files for that scene.
- Homeland paths, ids, and brief behavior stay unchanged.
- Archives stay in place.
- The generated catalog is rebuilt after the move.
