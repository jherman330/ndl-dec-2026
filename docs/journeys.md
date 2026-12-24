# Journey tracks, milestones, and tags

A book is an ordered narrative spine plus independently evolving journey tracks. Tracks live on the existing arc files. Scene associations live on act plan rows. A planned delta is not observed or approved canon.

## Tracks and milestones

An arc may omit `tracks`, keep an empty list, or hold several tracks. Each track has a stable local `id`, `title`, `kind` (`external`, `capability`, `internal`, `relational`, `discovery`, `threat`), ordered `milestones`, and optional `participants` (bio ids). Each milestone has a stable local `id`, `title`, and concise `delta`. Optional `before`, `after`, and `disclosure` notes are allowed. There are no quantitative scores.

Track order is the logical progression of that subject. It is not book order. Unplaced milestones are normal.

Compound refs:

- Track: `domain/<world>/book1/spine/<name>-arc#<track-id>`
- Milestone: `domain/<world>/book1/spine/<name>-arc#<track-id>/<milestone-id>`

Ids do not change when titles or order change.

## Plan rows and tags

Act scene entries may carry a stable book-local `plan_id`, independent of act, order, title, or later `scene_id`. A planned row needs no dummy scene id. Optional lightweight `summary`, `literary_intent`, `reader_learning`, `reader_wonder`, and `reader_withhold` may sit on the plan row. A linked full scene card is authoritative for those literary fields.

`journey_tags` on the act plan row are the canonical scene association. Do not copy editable tags onto `scene.yaml` or `beats.yaml`.

A tag uses exactly one of `milestone_ref` or `track_ref`. Role is `delta`, `reinforce`, or `texture`. A delta requires `milestone_ref`. Reinforce and texture may use either ref; they do not claim another state change. Optional `note`, `status` (`proposed` or `accepted`), `alignment` (`existing` or `planned` on written scenes), and `beat_id` are allowed. `accepted` means author-accepted planning intent only.

`alternative_to` names another `plan_id` in the same work. The alternative row is excluded from the primary sequence. It is not a second authored scene.

## Optional beat refinement

A tag without `beat_id` stays scene-level. A `beat_id` is allowed only after the plan row has a real `scene_id`. The id is resolved in that scene's current beats file, by beat id, not by order or label. A beat from another scene, an imaginary beat, or a stale historical beat is diagnosed. The target is never silently remapped.

## Binding a plan row to a real scene

When a lightweight slot later receives a full scene card:

1. Keep the same `plan_id` and `journey_tags`.
2. Add the real `scene_id`. Do not rename the scene folder or scene id to match the plan id.
3. Optionally add `beat_id` once the realizing beat exists.
4. Leave unmapped milestones and untagged scenes as they are.

Read book order from act lists, not from arc order, filenames, or scene numbers. Flashbacks and delayed reader revelations stay valid.

## Projection

`ndl.journeys.project_journeys(work_id)` returns a read-only JSON-compatible view: primary plan rows, alternatives, tracks, milestones, tags, optional beat targets, unmapped milestones, untagged scenes, and diagnostics. Proposed or accepted tags are not observations and not approved facts.

## Overlay

Build a self-contained HTML report from that projection:

```text
python -m ndl journey-overlay --work domain/anvernish/book1/work --out journey-overlay.html
```

Open the HTML file in a browser. Omit `--out` to print HTML to stdout. Add `--json` to emit the overlay model instead. `--gap-threshold` sets the plain scene-interval count used to flag possible long gaps.

The report is derivative. Change placements by editing canonical act `journey_tags` and `plan_id` rows, then rebuild. There is no drag-and-drop write-back. Generated overlay files are not canon.
