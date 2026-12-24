# NDL-002 — Book-wide journey overlay

Status: completed  
Authorization: 2026-12-24. The author asked to get latest, then move on to the next work order, same process: plan, check the plan, etc. NDL-001 is completed. That instruction authorizes NDL-002.  
Depends on: NDL-001 passing acceptance  
Requested: 2026-12-23

## Objective

Generate an author-facing view of the entire proposed novel: the main book-order sequence across the top, and parallel journey tracks below it with scene tags marking deltas, reinforcement, or texture (and optional beat targets). This is a navigation/planning and review tool, not a reader experience, automatically authored prose, or a new copy of the narrative source of truth.

The view answers "where does this journey move?", "what does this scene accomplish?", "what has no placement yet?", and "do we have long gaps, overloaded scenes or implausible pacing?" The author should be able to vary the placement by editing the canonical plan, independently of the fictional progression.

## Requested implementation

- Use the tested read-only projection from NDL-001. Add a documented CLI (suggested `python -m ndl journey-overlay --work domain/anvernish/book1/work --out <path>.html`) consistent with current Python CLI conventions. Generate a self-contained local HTML report with vanilla CSS/JS (or static HTML/SVG plus modest progressive enhancement), no hosted app, server, database, new npm stack or external network/CDN. Emit only to explicit output or stdout; generated view is derivative, not a canon source or manually maintained chart. A JSON option is useful if cheap; do not require it.
- Main horizontal axis: every active act plan entry in presentation order, grouped by act. Written, proposed, maybe and missing/unlinked states distinguishable. Use stable IDs, not display order, for card detail and navigation. Optional alternate placement is not a second occurrence by default (e.g. Act 1 rift vs Act 3 alternate); mark alternatives explicitly, let author choose, avoid double counting.
- Parallel lanes: character/subject and track title with kind. Color by kind and provide text/shape legend, not color alone. Keep long books horizontally scrollable with row labels visible. Render sparse nodes at tagged scenes. Use a filled marker for a planned milestone/delta, hollow marker for reinforcement/demonstration, and a distinguishable texture marker. Show proposed/accepted planning status separately, and distinguish already expressed prose alignment from proposed enrichment when recorded. Multiple tags within one scene/track should remain inspectable. A tag with a specific beat ID remains at the scene column with its precise beat accessible; do not make up a beat. Links across nodes should indicate progression, not invented intensity curves. Gaps between nodes are intentional possibilities, not automatic plot failures.
- Select a node or scene to see its title, status, short plan/card summary, narrative intent, learning/wonder/withhold (author view), linked milestones or track-only tags, intended delta, role, review status, optional realization note and actual beat reference/action where linked. A vertical slice should expose all milestones in the selected scene; a row should reveal the whole track in its own order, including unplaced milestones. Show which plan rows are linked to full cards, and their repo-relative paths where available.
- Provide basic filter by character/track kind and written/planned status, a list of unplaced milestones, and clearly marked diagnostics: unresolved refs, scenes without placements (not inherently wrong), possible long gaps (configurable heuristic or plain interval count), scenes with numerous advancements (count only, not an automated quality score). Do not infer emotional scores, mastery values or new canon. Distinguish reader disclosure timing from fictional chronology.
- Use actual current Anvernish plan and the limited pilot data from NDL-001; never hard-code mock scenes, labels or placements to make the report look populated. Most substantive tracks may not yet exist. Empty/partial tracks and unmapped milestones are normal; the completed engineering overlay must not require the author to design all journeys before it runs. NDL-002.5 supplies that content afterward. All columns shown, including unwritten scenes. If some have only a title/note, show them as lightweight plan slots, not errors. HTML-escape user/author content and do not turn stored text into executable JS. No analytics or remote calls.

## Acceptance criteria

- [x] One documented CLI command opens a valid self-contained HTML file in a browser with the complete Book One scene plan and currently defined tracks. Generated output can be rebuilt from repository data.
- [x] Main spine rows align across lanes; a single scene shows multiple nodes and a single track shows multiple scenes. A node or scene exposes linked details; filter behavior is correct; unplaced milestone list is visible.
- [x] Distinguishable milestone/delta, reinforcement and texture markers; beat link details when available, no fictional beat targets. A scene-level tag remains visible when no beat has been written.
- [x] Reordering a scene in an act updates the generated report without changing the journey identity or its intended milestone order. An unlinked planned scene works, a linked full card displays its authoritative fields.
- [x] No duplicate counting of alternate rift placement or archived/replaced cards. Written vs proposed distinction survives.
- [x] Read-only generation does not write back to source artifacts. No new source data is invented by rendering.
- [x] Add fixture tests for ordering, projections, filters/data, safe escaping, non-ASCII characters, and unplaced milestones. Run existing tests and validation. Visually inspect final output for all four acts, horizontal scrolling and readable labels; report browser/manual checks and screenshots or path if practical.
- [x] Provide the author with the launch/build command and a short note about how to change placements using the canonical source data. No requirement for visual drag/drop write-back in this work order.

## Implementation record

Completed: 2026-12-24

References:
- `src/ndl/overlay.py`, `src/ndl/cli.py`, `src/ndl/journeys.py`
- `tests/architecture/test_overlay.py`, `tests/architecture/test_journeys.py`
- `docs/journeys.md`, `AGENTS.md`
- Generated live report (not committed): `journey-overlay.html`

Launch:
```text
python -m ndl journey-overlay --work domain/anvernish/book1/work --out journey-overlay.html
```
Change placements by editing canonical act `journey_tags` and `plan_id` rows, then rebuild. No drag-and-drop write-back.

Checks:
- `python -m ndl validate`: 2 errors, unchanged from baseline (`prose-v1.md` unexpected path; missing YAML front matter). Left in place.
- `python -m pytest -q tests/architecture/test_journeys.py tests/architecture/test_overlay.py`: 21 passed.
- `python -m pytest -q`: 10 failed, 103 passed after refreshing live context-selection hashes. Remaining failures are the 8 `validate_repo(ROOT) == []` leftovers from `prose-v1.md` and the 2 observation status `approved` vs expected `draft` checks. The earlier extra failure in `tests/architecture/test_temporal_projection.py` was a stale live selection, not an overlay or context-selection regression. Restoring the pre-lock `magic-system.md` text reproduced the previously recorded hashes for childhood, tavern, and ordinary life. Author arc-track edits are not inventory inputs. The freshness assertion was kept. Stored selections for the nine written scenes were restamped to the current inventory hashes; selected sections and projections were left unchanged.
- Childhood prose hash remains `495a042f160af5fad940fec66287d88b11123c639fa003fbfb769b9ea640e6e2`.
- Live overlay: 39 primary scenes, 1 alternative, 15 tracks, 90 unplaced milestones, 3 tagged scenes. No mock placements were added.

Visual inspection:
- Served `journey-overlay.html` locally and opened it in a browser.
- All four acts, 39 scene columns, sticky row labels, horizontal scroll, readable scene titles, filters, unplaced list, alternative rift, and diagnostics were present.
- Selected the panther delta node: scene-level tag, planned alignment, unplaced vitality milestones.
- Selected the mine-fight reinforce node: linked card path, existing alignment, real beat action.
- Selected Childhood: authoritative linked literary fields.
- Subject filter `kimmi` left 3 lanes; written-status filter hid proposed columns.

Deviations:
- Optional `--json` and `--gap-threshold` were added.
- Projection rows now include `act_label` so the overlay can group acts without a second source.
- Live Book One still has only the three NDL-001 pilot tags. Fixture tests cover multi-tag scenes and multi-scene tracks.
- Did not map author milestones, author journeys, or start NDL-002.5 or NDL-003.
- Did not alter prose, approvals, worldstate, or the Homeland corpus.

SHA: `83141a0c47e4bd0fad04d2dd328a4a9c17930568`

Selection refresh: `6433bb3bd85477aaba1f0d5e0d0c6ea4dec858d6`

## Definition of done

Commit the implementation and report the generated report location, test evidence, and any residual UI limitations. Record the SHA here. Stop after delivering the usable overlay. NDL-002.5 (creative journey design) is a separate author-led gate, and NDL-003 must not proceed until the author accepts that design and explicitly authorizes composition. Do not populate the complete Anvernish journeys as part of NDL-002.
