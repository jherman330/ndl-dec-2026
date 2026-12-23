# NDL-001 — Journey tracks and scene placements

Status: proposed  
Depends on: none  
Requested: 2026-12-23  
Owner: implementation agent (Cursor), author review required for narrative decisions

## Objective

Support a book as an ordered narrative spine plus independently evolving, overlapping journeys. A character may have multiple meaningful developments in one existing arc file. Plan movements independently of book placement, then map them to existing or planned scenes. Support power progression, emotional and philosophical change, relationship development, reader discovery, and threat escalation without requiring six tracks for every character or a new file per track.

A movement is a design-level intended change or emphasis; a beat is the concrete fictional action that realizes it. A movement is not prose, a mandatory piece of dialogue, a canon fact, or automatically an observed event. The same scene may realize several movements. A character may have flat or no tracks. Track order is the character's or subject's progression, not book order. Flashbacks and other reader-facing revelations may occur out of chronological order.

## Existing implementation and constraints

Read `AGENTS.md`, `docs/narrative-separation.md`, the original-fiction skills, the following schemas and corresponding validators before changing anything:

- `domain/anvernish/book1/spine/spine.yaml` (major book-order points, not every scene).
- `domain/anvernish/book1/spine/act-1.yaml` through `act-4.yaml` (ordered written/proposed/maybe scene entries; written entries can link to real scene IDs).
- `domain/anvernish/book1/spine/{kaelin,kimmi,sylvan,nysera,aldemar,nhaleth}-arc.yaml` (existing arcs; emotional additions are in text now, commit 9c3b59f).
- `schemas/arc.schema.json`, `schemas/act.schema.json`, `schemas/scene.schema.json`, `src/ndl/validate.py`, `src/ndl/resolve.py`, `src/ndl/repo.py`, and existing architecture tests. Schemas currently reject unspecified properties; existing arc scenes and act entries have sequential order checks. Existing act scene_id references must resolve.
- Full original-fiction cards live at `scenes/<slug>/scene.yaml`; beats, prescribed heatmap, context selection and prose have their existing lifecycle. Homeland extracted threads use a different contract and must stay valid and untouched.

## Proposed minimal contract (implement unless inspection reveals a material incompatibility)

1. Extend the current arc schema with **optional** typed tracks, not a new artifact type. Keep legacy `scenes` and their established meaning intact for this pass. Tracks own the semantic definition of movements; existing prose arc entries retain their plot summary. Do not duplicate narrative prose into each track.
2. A track has a stable local id, display title, kind, ordered movements; optional participants (resolved bio IDs for a shared relationship when useful). Initial allowed kinds: external, capability, internal, relational, discovery, threat. These are broad labels, not required checkboxes. Each movement has a stable id, concise title, intended state change or emphasis, and optional before/after state, reader experience or disclosure note. List order expresses the track's logical progression; changes of order do not change identifiers. Use a stable compound reference of arc artifact ID + track ID + movement ID. Do not use display titles, scene numbering, numerical intensity, or array offsets as identity. Shared romance can be owned once in one character's arc with both participants and referenced by others, rather than cloning conflicting tracks. A second individual track can address that person's distinct internal journey.
3. Extend act scene entries with a stable book-local `plan_id` independent of act/order/title and an optional list of journey placements. An entry may represent an actual card (existing `scene_id`) or a lightweight planned scene (no fake or dangling full scene ID). Placements are references to movements, with optional concise realization note, optional role (e.g. advance/reinforce), and review status (proposed/accepted; accepted means approved planning intent, not occurred canon). Same scene can reference multiple tracks; a movement may be reinforced in other scenes; unplaced movements are valid and visible. Warn about redundant exact placements; reject duplicate identities and malformed references. Keep one canonical placement location, on the act plan entry. Full scene cards and visualization should resolve it rather than hand-maintaining duplicate placement lists. If a real scene card is later created, bind its resolved scene_id to the same plan entry and preserve its plan_id and placements. Do not rename existing scene folders or IDs.
4. Lightweight planning: where helpful, allow optional summary, literary intent, reader learning, reader wonder and reader withhold on a planned act entry. Do not require these for all existing rows. When a full card exists, the full scene card is authoritative for its literary fields; the act entry remains book order and placement metadata. Do not create full scene directories, beats, heatmaps or fabricated chapter spans merely to fill the plan. No mandatory schema changes to a full scene card are needed unless a real integration constraint is found.
5. Distinguish chronology from presentation. Preserve act list order for the book; do not sort by arc order, filename, scene-number prefix, or chronological date. Do not reject a valid flashback or a delayed reader revelation simply because a later movement appears earlier in presentation. Validate explicitly declared prerequisites where unambiguous; otherwise flag a possible continuity issue for the author, never assume all reader knowledge follows fictional chronology.

### Example (illustrative, not new locked canon)

```yaml
# In the existing kimmi-arc.yaml (legacy scenes omitted from this illustration)
tracks:
  - id: romantic-vulnerability
    kind: internal
    title: Romantic vulnerability
    movements:
      - id: playful-attraction
        title: Playful attraction
        change: She hides deeper attraction behind familiar teasing.
      - id: wants-to-act
        title: Impulsive desire
        change: She wants to act on her attraction.
      - id: retreat
        title: Retreat
        change: The possible emotional consequence scares her.
      - id: longing
        title: Growing longing
        change: Avoidance no longer feels comfortable.
      - id: chooses-connection
        title: Chosen vulnerability
        change: She and Kaelin choose each other in the canyon.
# In an existing act entries list (other fields omitted)
- order: 1
  title: Example planned scene
  status: proposed
  plan_id: example-stable-plan-id
  journey_placements:
    - movement_ref: domain/anvernish/book1/spine/kimmi-arc#romantic-vulnerability/retreat
      role: advance
      status: proposed
      note: A moment of withdrawal after closeness, not a prescribed speech.
```

Field names may be refined once during implementation with a documented rationale. Prefer optional fields and simple explicit identifiers over general-purpose graph infrastructure.

## Implementation tasks

- Add schema definitions with examples, load and index tracks/placements with pure deterministic Python, resolve refs, cross-check work IDs and uniqueness, validate referential integrity across active artifacts; exclude archival revisions. Extend existing validation rather than create a competing validator. Integrate with existing logical-ID conventions and CLI. Keep old schema documents valid.
- Provide a read-only data projection by work ID containing ordered plan rows, linked real cards, tracks, movements, placements, missing/unplaced movements, and diagnostics. A JSON-compatible internal API is enough for the overlay; use a small module such as `src/ndl/journeys.py` following repository conventions.
- Add a pilot for the contract without overfilling novel data: Kimmi emotional movements and Nysera's assignment, fear of unassessable power, grudging acknowledgment of good, aligned aims, cooperation without trust. Existing user decisions constrain these; placement proposals stay reviewable. Use existing act rows, stable plan IDs, and no dummy scene folders. Bulk enrichment of other tracks is in NDL-003.
- Add a short contract guide or ADR under existing docs conventions and update AGENTS/skills guidance only where necessary. Document the single source of truth and promotion from a plan row to a full scene card. Do not recast the entire narrative tree or introduce a database.
- Preserve exactly the current authored prose and approvals. Do not silently migrate observed state, turn a proposed arc change into a fact, replace reference-book artifacts, or make the author accept new creative choices to run validation.

## Acceptance criteria

- [ ] Existing repository validates to baseline; all existing tests pass or pre-existing failures are documented with evidence, no new failures. Run `python -m ndl validate` and repository test suites (inspect test runner); add focused architecture tests.
- [ ] Existing legacy arc and act records remain valid unchanged; old Homeland files are not mutated.
- [ ] One existing character arc supports zero or multiple independently labeled tracks; another character can have no new tracks.
- [ ] Stable movement refs resolve exactly; duplicate track/movement/plan IDs, unknown refs, invalid cross-book references, and dangling real scene IDs are rejected with useful diagnostics.
- [ ] A planned row without full scene file supports multiple placements. Reordering act entries, renaming a title or binding a real scene card preserves stable references.
- [ ] Unmapped movements and unlinked planned entries remain valid. The book projection includes both, in a useful form.
- [ ] Two or more tracks may intersect at one scene; proposed placements do not become approved scene facts.
- [ ] Nonlinear presentation case covers Aldemar's rift and earlier historical companionship shown later; no forced reordering or future leakage.
- [ ] No existing prose, approval, worldstate, or reference corpus is changed by implementing this order.

## Definition of done

Show the schema diff, representative pilot records, validation/test results, migrations or compatibility choices, and deviations from this order. Commit the implementation; record its SHA and status here. NDL-002 can begin only after the projected data contract and pilot pass the checks.
