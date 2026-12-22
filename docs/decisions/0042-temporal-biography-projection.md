# Temporal biography projection

Status: accepted

Date: 22 December 2026

## Context

Biography markdown mixes opening facts, scene outcomes, withheld truths, and later developments. Selection often carried future facts into the novelist prompt with warnings that they were not current.

## Decision

Biography `facts` may use `true_in` to name a temporal scope or a scene. Inventory marks each fact as opening, scene, prior, or future for the target scene. Presentation order is not fictional chronology.

The novelist projection includes facts applicable at the beginning of the scene. Scene beats carry intended events and outcomes. `reader_withhold` carries existing truths kept from the reader. Future facts are excluded rather than included with warnings.

Personality and relationship facts may be scoped. They are not assumed timeless.

Approved worldstate may overlay current conditions. Draft worldstate remains non-authoritative.

## Consequences

- Kimmi and Kaelin biographies carry temporally tagged facts.
- Brief assembly filters future statements and warning language out of the novelist projection.
- Unwritten later scenes may be named in `true_in` so later developments stay future until those scenes exist.
