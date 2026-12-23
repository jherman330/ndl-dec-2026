# NDL-001 — Journey tracks, milestones and tags

Status: completed  
Authorization: 2026-12-23. The author asked to study the work-order README, make an implementation plan, check it against this work order, and implement NDL-001. That instruction authorizes this engineering pass.  
Depends on: none  
Requested: 2026-12-23; revised after author review  
Owner: implementation agent (Cursor); creative journey design is deferred to NDL-002.5

## Objective

Support a book as an ordered narrative spine plus independently evolving, overlapping journey tracks. A character may have multiple meaningful dimensions of development inside their existing arc file. Design milestones and deltas independently of book placement, then tag existing or planned scenes to locate them. Later, optionally associate a tag with the precise beat that realizes it.

Power progression, emotional and philosophical change, relationships, reader discovery and threat escalation are meaningful tracks. Do not require all six for every character or a new file per track. A capability may be flat; an incidental character may need no track.

## Vocabulary and separation

- Track: a dimension of a character's or a subject's development, e.g. Kimmi's Vitality, romantic vulnerability or duty.
- Milestone: an individually identifiable planned turning point or meaningful transition. A delta states what is different from before to after (e.g. a new capability, belief, choice, relationship state, or reader knowledge). A retreat or setback is a valid delta. A discovery track may describe intended reader knowledge rather than a changed world fact.
- Tag: an association to where a milestone advances, an established state/capability is demonstrated/reinforced, or an emotion/character texture is expressed. Demonstration and texture are **not** state deltas. Lifting an ordinarily heavy object may reinforce Kimmi's strength; deliberately using a genuinely new Vitality capability is a delta. Flirtatiousness may be texture; deciding she wants to commit is a milestone.
- Scene-level tag: initial planning association, often before detailed beats exist. Optional beat-level tag: narrows the association to the existing beat that realizes it. A beat is the actual intended fictional action, not the milestone definition or an instruction to write a prescribed line of dialogue.
- Track order is the logical progression of that subject, not the book's narrative order. Reader exposure may be delayed or reordered in flashbacks. A planned delta is not observed or approved canon. The authoring workflow realizes it through prose; the existing observer/approval workflow establishes what actually became true. Do not treat a proposed or accepted tag as proof of current state.

## Existing implementation and constraints

Read `AGENTS.md`, `docs/narrative-separation.md`, existing original-fiction skills, current contracts and validators. Particularly:

- `domain/anvernish/book1/spine/spine.yaml` (major book-order points, not every scene).
- `domain/anvernish/book1/spine/act-1.yaml` through `act-4.yaml` (ordered written/proposed/maybe entries; existing `scene_id` must resolve to a real card).
- `domain/anvernish/book1/spine/{kaelin,kimmi,sylvan,nysera,aldemar,nhaleth}-arc.yaml` (existing arcs, enriched emotional notes at commit 9c3b59f).
- `schemas/arc.schema.json`, `schemas/act.schema.json`, `schemas/scene.schema.json`, `schemas/beats.schema.json`, `src/ndl/validate.py`, `src/ndl/resolve.py`, `src/ndl/repo.py` and architecture tests. Schemas currently reject unspecified properties; legacy arc scenes and act entries use sequential order checks. Beat records already have logical IDs, `order`, `action`, optional `emotional_change` and `state_change`.
- Full scene directories have their existing scene/beat/heatmap/prose/observation lifecycle. Homeland extracted threads use a separate contract and must remain valid and untouched.

## Proposed minimal contract

Implement unless inspection reveals a material incompatibility; document a necessary adaptation rather than over-engineer it.

1. Extend the existing arc schema with **optional** `tracks`. Keep legacy `scenes` and their meaning intact. Each track has stable local ID, title, kind, ordered milestones, and optional participants (resolved bio IDs for a shared relationship). Initial broad kinds are external, capability, internal, relational, discovery and threat. Each milestone has a stable local ID, title and concise intended `delta`; optional before/after state and reader/disclosure note where useful. List order expresses logical progression; IDs do not change when order/title changes. Use a stable compound ref of arc artifact ID, track ID and milestone ID (e.g. `…/kimmi-arc#romantic-vulnerability/retreat`). Shared romance can be owned once with both participants rather than duplicated in conflicting tracks. Distinct personal responses can still have their own tracks. Never invent quantitative power or emotional scores.
2. Extend act scene entries with stable book-local `plan_id`, independent of act/order/title, and optional `journey_tags`. A planned row has no dummy scene ID. An optional alternative-to-plan reference may identify a mutually exclusive placement of an existing scene idea (e.g. the Act 3 rift alternative); validate the target and exclude the alternative from the primary sequence until selected. It is not a second authored scene. A written or fully specified row may also link to its real `scene_id`. A tag uses either a milestone ref (required for delta/advance) or a track ref (for texture or reinforcement with no particular milestone), not two independent competing targets. Role is `delta`, `reinforce` or `texture`; the latter two may reference an existing milestone to reinforce it but do not claim another delta. Optional note and review status (`proposed` or `accepted`, explicitly author-accepted planning intent only). For written scenes, optionally distinguish `existing` alignment supported by actual prose from `planned` enrichment; neither is an approval of facts.
3. Keep act plan entry tags as the canonical scene association. Support an optional `beat_id` on a tag once a real beat exists. Resolve it within the linked scene's actual beats file, not by order or label. A tag with no beat ID stays scene-level; one with a beat ID is still represented in that scene in the overlay and exposes its precise beat in details. No phantom beat IDs on lightweight rows. Beat-level targets must belong to that scene; stale/inactive/missing beat targets are reported for review, never silently retargeted. Do not duplicate editable mappings in arc, full scene card and beats files. Derived displays can surface tags at either level.
4. Preserve stable plan ID and tags when a full scene card is later bound; do not rename existing scene folders or IDs. Unmapped milestones and untagged scenes are normal. Optional summary, literary intent, reader learning/wonder/withhold may be useful on a lightweight act entry; a linked full card is authoritative for its literary fields. Do not create full directories, beats, heatmaps or chapter spans merely to populate the plan.
5. Distinguish fictional chronology from presentation. Read actual act list order for the book, not arc order, filename or scene number. Do not invalidate flashbacks or delayed reader revelations based on presentation order. Validate explicit references and clear prerequisites; flag possible continuity issues for author review, do not infer hidden chronology from presentation alone.

### Example (illustrative fixture, not a new author decision)

```yaml
# In existing kimmi-arc.yaml (legacy fields omitted)
tracks:
  - id: magical-mastery
    kind: capability
    title: Magical mastery
    milestones:
      - id: vitality-awakens
        title: Vitality awakens
        delta: Her inherent strength becomes something she can develop deliberately.
      - id: first-deliberate-weave
        title: First deliberate weave
        delta: She consciously develops her internal Vitality weave.
  - id: romantic-vulnerability
    kind: internal
    title: Romantic vulnerability
    milestones:
      - id: retreat
        title: Retreat
        delta: She withdraws when she recognizes the emotional consequence of acting on the attraction.

# Inside a planned act entry (illustrative fields, not a full act)
- order: 1
  title: Example planned scene
  status: proposed
  plan_id: example-stable-slot
  journey_tags:
    - milestone_ref: domain/anvernish/book1/spine/kimmi-arc#romantic-vulnerability/retreat
      role: delta
      status: proposed
      note: She pulls back after closeness; no prescribed speech.
    - track_ref: domain/anvernish/book1/spine/kimmi-arc#magical-mastery
      role: reinforce
      status: proposed
      note: Show existing strength, not a new power.
# If the slot is later linked to a full card, an optional beat_id can point to
# an existing beat ID in that scene's beats.yaml. No duplicate tag is needed.
```

Field names may be refined once if technically necessary; preserve the milestone/delta vocabulary and single canonical tag association. Prefer explicit optional metadata over a new generalized graph model.

## Implementation tasks

- Add schema definitions, deterministic loading/indexing of tracks and tags, stable ref resolution, work-scope uniqueness/reference validation, and active beat-target validation. Reuse existing validation and logical-ID conventions; exclude archive or superseded artifacts correctly. Keep legacy documents compatible.
- Provide a read-only projection by work ID containing ordered plan rows, real-card links, tracks, milestones, tags, optional precise beat targets, unmapped milestones and diagnostics (e.g. a stale beat target). A JSON-compatible internal API is enough; a small module such as `src/ndl/journeys.py` is appropriate.
- Test with fixtures and a **small, explicitly proposed pilot** of known existing Anvernish material (e.g. Kimmi's locked panther awakening, Nysera's acknowledged fear/cooperation). Either use fixture data or add the minimum proposed tags needed to demonstrate the real overlay; do not author the rest of the journeys or fresh canon. Creative journey definition is NDL-002.5. No bulk composition in this order.
- Document contract and optional beat refinement, the canonical tag source, and how a plan row becomes a real scene. Update existing docs/skills only as necessary. No new journey artifact type, database, mandatory multi-track model for every character or full application.
- Preserve all existing prose, approvals, observed state, reference corpus, legacy arc notes and world locks.

## Acceptance criteria

- [x] Existing validation and test suites pass to baseline, with pre-existing issues evidenced; no new failures. Run `python -m ndl validate` and the repository test runner; add focused architecture tests.
- [x] Legacy arc and act records work unchanged; a character can have zero or multiple tracks in one arc file.
- [x] Stable milestone/track refs resolve; duplicate IDs, malformed/unknown refs, cross-work links and dangling real scene or beat targets yield useful diagnostics.
- [x] A planned row can be tagged without a full scene. Reordering/renaming/moving it between acts or binding an actual scene preserves IDs and tags.
- [x] A tag can be refined to a valid existing same-scene beat ID; cannot bind to a different scene's beat or an imaginary beat. A stale historical beat target is diagnosed, not remapped automatically. Optional beat tagging is not required to plan a scene.
- [x] Delta vs reinforce/texture is represented distinctly; a demonstration is never interpreted as another unlock/state change. Planned tags are not an observation or approved fact. Existing written alignment vs planned enrichment can be distinguished.
- [x] Multiple tracks intersect at a scene; unplaced milestones are valid and visible. Nonlinear Aldemar reveal and chronological progression remain distinct.
- [x] No fictional canon, prose, approvals, worldstate or reference corpus is changed by the engineering pass.

## Implementation record

Completed: 2026-12-23

References:
- `schemas/arc.schema.json`, `schemas/act.schema.json`
- `src/ndl/journeys.py`, `src/ndl/validate.py`
- `docs/journeys.md`
- `tests/architecture/test_journeys.py`
- Pilot: `domain/anvernish/book1/spine/act-1.yaml` through `act-4.yaml`, `kimmi-arc.yaml`, `nysera-arc.yaml`

Checks:
- `python -m ndl validate`: 2 errors, unchanged from baseline (`prose-v1.md` unexpected path; missing YAML front matter). Left in place.
- `python -m pytest -q`: 10 failed, 94 passed. Baseline was 10 failed, 82 passed. The 12 new journey tests passed. The same 10 pre-existing failures remain: 8 `validate_repo(ROOT) == []` from `prose-v1.md`, and 2 observation status `approved` vs expected `draft` in `tests/architecture/test_continuity.py`.
- `python -m ndl index`: catalog unchanged.
- Childhood prose hash remains `495a042f160af5fad940fec66287d88b11123c639fa003fbfb769b9ea640e6e2`.

Compatibility:
- Legacy arcs keep required `scenes`. Optional `tracks` may be omitted or empty.
- Legacy act rows need no `plan_id`, tags, or dummy `scene_id`.
- Homeland threads untouched.
- Tags live only on act plan rows. Proposed/accepted tags are planning intent, not observed canon.
- Book order is read from act `order` and act scene lists.

Pilot, proposed only:
- Stable `plan_id`s on current Anvernish act rows. Scene folders and scene ids unchanged.
- Act 3 rift `alternative_to: act1-rift`.
- Kimmi capability track `vitality` with `vitality-awakens` tagged as a proposed delta on the Act 1 panther row. `first-deliberate-weave` left unplaced.
- Mine-fight reinforce tag on existing strength, with real beat `.../170-stonehollow-mine-encounter#5` and `alignment: existing`.
- Nysera track `acknowledged-cooperation` with `cooperate-without-trust` tagged on the Act 3 meeting. `fear-of-unassessable-power` left unplaced. No temple-journey meeting invented.

Deviations:
- No journey CLI. NDL-002 owns the HTML overlay.
- No chronology inference from presentation order.
- Did not start NDL-002, NDL-002.5, or NDL-003.

SHA: `50dd08887f971a71af84a4af50553d0f9f32c7fe`

## Definition of done

Show schema diff, fixture/pilot records, validation and test results, compatibility choices and deviations. Commit implementation; record SHA and status. NDL-002 can begin only after projection and contract checks pass. Stop short of supplying the complete set of creative journeys.
