# Creative authoring boundary

Status: accepted

Date: 22 December 2026

## Context

The novelist was receiving a procedural brief, inspection metadata, and thin fictional context. External sessions with richer narrative context produced fuller prose. Replacing `voice.md` alone did not change that boundary.

## Decision

The orchestrator manages workflow. The novelist writes the novel.

`python -m ndl brief` prints a readable creative prompt. `python -m ndl brief --inspect` prints provenance, conflicts, and selection limitations. Fresh generation still omits previous prose, archives, and evaluations. Relevant fictional context is gathered by deterministic lexical matching over current world, biography, geography, magic, politics, spine, question, and preceding-scene artifacts. Historical raw discussion does not override current scene cards or beats.

Creative invention is permitted. Contradiction of established fictional truth is prohibited. Newly invented details are not approved canon until a later governance pass.

Heatmaps remain prescribed artifacts. The novelist sees them as literary guidance.

## Consequences

- Scene cards, beats, heatmap scores, `voice.md`, schemas, and Homeland artifacts stay unchanged.
- Lexical matching cannot prove semantic relevance. Missing worldstate and relationship files are reported, not invented.
- Where current artifacts conflict, the brief reports the conflict and does not rewrite the sources.
- A Cursor writing call may still inherit always-applied rules or conversation context. That limitation is recorded when it cannot be removed.
