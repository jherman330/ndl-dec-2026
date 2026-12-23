# NDL-002 — Book-wide journey overlay

Status: proposed  
Depends on: NDL-001 passing acceptance  
Requested: 2026-12-23

## Objective

Generate an author-facing view of the entire proposed novel: the main book-order sequence across the top, and parallel journey tracks below it with marked movements at the scenes that realize them. This is a navigation/planning and review tool, not a reader experience, automatically authored prose, or a new copy of the narrative source of truth.

The view answers "where does this journey move?", "what does this scene accomplish?", "what has no placement yet?", and "do we have long gaps, overloaded scenes or implausible pacing?" The author should be able to vary the placement by editing the canonical plan, independently of the fictional progression.

## Requested implementation

- Use the tested read-only projection from NDL-001. Add a documented CLI (suggested `python -m ndl journey-overlay --work domain/anvernish/book1/work --out <path>.html`) consistent with current Python CLI conventions. Generate a self-contained local HTML report with vanilla CSS/JS (or static HTML/SVG plus modest progressive enhancement), no hosted app, server, database, new npm stack or external network/CDN. Emit only to explicit output or stdout; generated view is derivative, not a canon source or manually maintained chart. A JSON option is useful if cheap; do not require it.
- Main horizontal axis: every active act plan entry in presentation order, grouped by act. Written, proposed, maybe and missing/unlinked states distinguishable. Use stable IDs, not display order, for card detail and navigation. Optional alternate placement is not a second occurrence by default (e.g. Act 1 rift vs Act 3 alternate); mark alternatives explicitly, let author choose, avoid double counting.
- Parallel lanes: character/subject and track title with kind. Color by kind and provide text/shape legend, not color alone. Keep long books horizontally scrollable with row labels visible. Render sparse nodes at assigned scenes; show different roles/status (advance, reinforce, proposed, accepted) with legible shapes or labels. Links across nodes should indicate progression, not invented intensity curves. Gaps between nodes are intentional possibilities, not automatic plot failures.
- Select a node or scene to see its title, status, short plan/card summary, narrative intent, learning/wonder/withhold (author view), linked movements, intended change and optional realization note. A vertical slice should expose all movements in the selected scene; a row should reveal the whole track in its own order, including unplaced movements. Show which plan rows are linked to full cards, and their repo-relative paths where available.
- Provide basic filter by character/track kind and written/planned status, a list of unplaced movements, and clearly marked diagnostics: unresolved refs, scenes without placements (not inherently wrong), possible long gaps (configurable heuristic or plain interval count), scenes with numerous advancements (count only, not an automated quality score). Do not infer emotional scores, mastery values or new canon. Distinguish reader disclosure timing from fictional chronology.
- Use actual current Anvernish plan and pilot data; never hard-code mock scenes, labels or placements to make the report look populated. All columns shown, including unwritten scenes. If some have only a title/note, show them as lightweight plan slots, not errors. HTML-escape user/author content and do not turn stored text into executable JS. No analytics or remote calls.

## Acceptance criteria

- [ ] One documented CLI command opens a valid self-contained HTML file in a browser with the complete Book One scene plan and tracks. Generated output can be rebuilt from repository data.
- [ ] Main spine rows align across lanes; a single scene shows multiple nodes and a single track shows multiple scenes. A node or scene exposes linked details; filter behavior is correct; unplaced movement list is visible.
- [ ] Reordering a scene in an act updates the generated report without changing the journey identity or its intended movement order. An unlinked planned scene works, a linked full card displays its authoritative fields.
- [ ] No duplicate counting of alternate rift placement or archived/replaced cards. Written vs proposed distinction survives.
- [ ] Read-only generation does not write back to source artifacts. No new source data is invented by rendering.
- [ ] Add fixture tests for ordering, projections, filters/data, safe escaping, non-ASCII characters, and unplaced movements. Run existing tests and validation. Visually inspect final output for all four acts, horizontal scrolling and readable labels; report browser/manual checks and screenshots or path if practical.
- [ ] Provide the author with the launch/build command and a short note about how to change placements using the canonical source data. No requirement for visual drag/drop write-back in this work order.

## Definition of done

Commit the implementation and report the generated report location, test evidence, and any residual UI limitations. Record the SHA here. Do not implement NDL-003 until the overlay is usable for author review.
