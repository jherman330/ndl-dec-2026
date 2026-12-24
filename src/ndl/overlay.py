"""Read-only book-wide journey overlay generated from the NDL-001 projection."""

from __future__ import annotations

import html
import json
from pathlib import Path

from ndl.journeys import project_journeys

DEFAULT_GAP_THRESHOLD = 8
KIND_ORDER = ("external", "capability", "internal", "relational", "discovery", "threat")


def overlay_model(
    work_id: str,
    *,
    root: Path | None = None,
    gap_threshold: int = DEFAULT_GAP_THRESHOLD,
) -> dict:
    """Build a JSON-compatible overlay model from `project_journeys` only."""
    projection = project_journeys(work_id, root=root)
    plan = list(projection.get("plan") or [])
    alternatives = list(projection.get("alternatives") or [])
    tracks = list(projection.get("tracks") or [])
    columns = [_column(row, index) for index, row in enumerate(plan)]
    lanes = [_lane(track) for track in tracks]
    nodes = _nodes(plan, tracks)
    diagnostics = _overlay_diagnostics(projection, columns, nodes, gap_threshold)
    return {
        "work": projection.get("work") or work_id,
        "gap_threshold": gap_threshold,
        "plan": plan,
        "alternatives": alternatives,
        "tracks": tracks,
        "unmapped_milestones": list(projection.get("unmapped_milestones") or []),
        "untagged_scenes": list(projection.get("untagged_scenes") or []),
        "projection_diagnostics": list(projection.get("diagnostics") or []),
        "columns": columns,
        "lanes": lanes,
        "nodes": nodes,
        "diagnostics": diagnostics,
        "counts": {
            "primary_plan_rows": len(plan),
            "alternatives": len(alternatives),
            "tracks": len(tracks),
            "unmapped_milestones": len(projection.get("unmapped_milestones") or []),
            "untagged_scenes": len(projection.get("untagged_scenes") or []),
            "tagged_scenes": sum(1 for row in plan if row.get("journey_tags")),
        },
    }


def render_overlay_html(model: dict) -> str:
    """Return a self-contained HTML report. Author text is escaped."""
    payload = json.dumps(model, ensure_ascii=False, default=str).replace("<", "\\u003c")
    work = _text(model.get("work"))
    counts = model.get("counts") or {}
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Journey overlay — {work}</title>
<style>
{_CSS}
</style>
</head>
<body>
<header class="page-header">
  <h1>Book-wide journey overlay</h1>
  <p class="lede">Read-only planning view generated from the journey projection. Change placements by editing canonical act <code>journey_tags</code> and <code>plan_id</code> rows, then rebuild. This page does not write back.</p>
  <p class="meta">Work: <span id="work-id">{work}</span>
    · primary scenes: {int(counts.get("primary_plan_rows") or 0)}
    · alternatives: {int(counts.get("alternatives") or 0)}
    · tracks: {int(counts.get("tracks") or 0)}
    · unplaced milestones: {int(counts.get("unmapped_milestones") or 0)}</p>
</header>
<section class="legend" aria-label="Marker and status legend">
  <h2>Legend</h2>
  <ul>
    <li><span class="marker delta proposed" aria-hidden="true"></span> Filled square: delta / milestone</li>
    <li><span class="marker reinforce proposed" aria-hidden="true"></span> Hollow circle: reinforce</li>
    <li><span class="marker texture proposed" aria-hidden="true"></span> Diamond hatch: texture</li>
    <li><span class="swatch proposed"></span> Proposed planning status (dashed outline)</li>
    <li><span class="swatch accepted"></span> Accepted planning status (solid outline)</li>
    <li><span class="align existing">existing</span> Alignment already supported by written prose</li>
    <li><span class="align planned">planned</span> Planned enrichment</li>
    <li><span class="kind-chip kind-capability">capability</span> Color marks track kind; the kind name is also shown in text</li>
  </ul>
  <p class="note">Presentation order is book order. It is not inferred fictional chronology. Reader disclosure notes stay separate from world-state deltas. Gaps between nodes are possible, not automatic plot failures.</p>
</section>
<section class="filters" aria-label="Filters">
  <h2>Filters</h2>
  <label>Subject <select id="filter-subject"><option value="">All subjects</option></select></label>
  <label>Track kind <select id="filter-kind"><option value="">All kinds</option></select></label>
  <label>Scene status
    <select id="filter-status">
      <option value="">All scenes</option>
      <option value="written">Written</option>
      <option value="proposed">Proposed</option>
      <option value="maybe">Maybe</option>
      <option value="unlinked">Unlinked / no full card</option>
    </select>
  </label>
</section>
<section class="board-wrap" aria-label="Journey board">
  <h2>Spine and tracks</h2>
  <div class="board-scroll" id="board-scroll">
    <table class="board" id="board">
      <thead id="board-head"></thead>
      <tbody id="board-body"></tbody>
    </table>
  </div>
</section>
<section class="panels">
  <article class="panel" id="detail-panel">
    <h2>Selection</h2>
    <div id="detail-body"><p class="muted">Select a scene column or a journey node.</p></div>
  </article>
  <article class="panel" id="slice-panel">
    <h2>Scene slice</h2>
    <div id="slice-body"><p class="muted">Select a scene to see every tag in that column.</p></div>
  </article>
  <article class="panel" id="track-panel">
    <h2>Track row</h2>
    <div id="track-body"><p class="muted">Select a track label to see that track in milestone order, including unplaced milestones.</p></div>
  </article>
</section>
<section class="lists">
  <article>
    <h2>Unplaced milestones</h2>
    <div id="unplaced-list"></div>
  </article>
  <article>
    <h2>Alternative placements</h2>
    <p class="note">Alternatives are listed separately and are not counted as a second primary occurrence.</p>
    <div id="alt-list"></div>
  </article>
  <article>
    <h2>Diagnostics</h2>
    <p class="note">Unresolved refs are review items. Scenes without placements are normal. Long-gap reports use a plain interval count. Advancement reports are counts only.</p>
    <div id="diag-list"></div>
  </article>
</section>
<script type="application/json" id="overlay-data">{payload}</script>
<script>
{_JS}
</script>
</body>
</html>
"""


def write_overlay(
    work_id: str,
    *,
    out: Path | None = None,
    json_output: bool = False,
    root: Path | None = None,
    gap_threshold: int = DEFAULT_GAP_THRESHOLD,
) -> str:
    """Render the overlay. Writes only the explicit output path, if given."""
    model = overlay_model(work_id, root=root, gap_threshold=gap_threshold)
    text = (
        json.dumps(model, ensure_ascii=False, indent=2, default=str) + "\n"
        if json_output
        else render_overlay_html(model)
    )
    if out is not None:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    return text


def _column(row: dict, index: int) -> dict:
    scene_id = row.get("scene_id")
    linked = row.get("literary_source") == "scene" and bool(scene_id)
    status = str(row.get("status") or "")
    placement = "written" if status == "written" else status or "unspecified"
    if not linked:
        placement_detail = "unlinked"
    else:
        placement_detail = "linked"
    return {
        "index": index,
        "plan_id": row.get("plan_id"),
        "act_id": row.get("act_id"),
        "act_order": row.get("act_order"),
        "act_label": row.get("act_label"),
        "order": row.get("order"),
        "title": row.get("title"),
        "status": status,
        "placement": placement,
        "linked": linked,
        "unlinked": not linked,
        "placement_detail": placement_detail,
        "scene_id": scene_id,
        "scene_path": row.get("scene_path"),
        "tag_count": len(row.get("journey_tags") or []),
        "delta_count": sum(1 for tag in row.get("journey_tags") or [] if tag.get("role") == "delta"),
    }


def _lane(track: dict) -> dict:
    arc_id = str(track.get("arc_id") or "")
    subject = _subject_name(arc_id)
    return {
        "ref": track.get("ref"),
        "arc_id": arc_id,
        "id": track.get("id"),
        "title": track.get("title"),
        "kind": track.get("kind"),
        "subject": subject,
        "participants": list(track.get("participants") or []),
        "milestone_count": len(track.get("milestones") or []),
        "unplaced_count": sum(1 for item in track.get("milestones") or [] if not item.get("placed")),
    }


def _nodes(plan: list[dict], tracks: list[dict]) -> list[dict]:
    track_by_ref = {str(track.get("ref")): track for track in tracks if track.get("ref")}
    nodes: list[dict] = []
    for column_index, row in enumerate(plan):
        tags = list(row.get("journey_tags") or [])
        for tag_index, tag in enumerate(tags):
            track_ref = tag.get("resolved_track_ref") or tag.get("track_ref")
            track = track_by_ref.get(str(track_ref) if track_ref else "")
            milestone = tag.get("milestone") if isinstance(tag.get("milestone"), dict) else None
            beat = tag.get("beat") if isinstance(tag.get("beat"), dict) else None
            nodes.append(
                {
                    "id": f"{row.get('plan_id') or column_index}:{tag_index}",
                    "plan_id": row.get("plan_id"),
                    "column_index": column_index,
                    "tag_index": tag_index,
                    "track_ref": track_ref,
                    "milestone_ref": tag.get("milestone_ref"),
                    "role": tag.get("role"),
                    "status": tag.get("status"),
                    "alignment": tag.get("alignment"),
                    "note": tag.get("note"),
                    "beat_id": tag.get("beat_id"),
                    "beat_action": None if not beat or beat.get("missing") else beat.get("action"),
                    "beat_missing": bool(beat and beat.get("missing")),
                    "scene_level": not tag.get("beat_id"),
                    "milestone_title": None if milestone is None else milestone.get("title"),
                    "delta": None if milestone is None else milestone.get("delta"),
                    "disclosure": None if milestone is None else milestone.get("disclosure"),
                    "track_title": None if track is None else track.get("title"),
                    "kind": None if track is None else track.get("kind"),
                    "subject": _subject_name(str((track or {}).get("arc_id") or "")),
                }
            )
    return nodes


def _overlay_diagnostics(
    projection: dict,
    columns: list[dict],
    nodes: list[dict],
    gap_threshold: int,
) -> dict:
    unresolved = list(projection.get("diagnostics") or [])
    untagged = list(projection.get("untagged_scenes") or [])
    long_gaps = []
    nodes_by_track: dict[str, list[dict]] = {}
    for node in nodes:
        ref = str(node.get("track_ref") or "")
        if ref:
            nodes_by_track.setdefault(ref, []).append(node)
    for track in projection.get("tracks") or []:
        ref = str(track.get("ref") or "")
        placed = sorted({int(node["column_index"]) for node in nodes_by_track.get(ref, [])})
        if len(placed) < 2:
            if len(placed) == 1 and len(columns) - 1 >= gap_threshold:
                long_gaps.append(
                    {
                        "track_ref": ref,
                        "title": track.get("title"),
                        "from_plan_id": columns[placed[0]].get("plan_id"),
                        "to_plan_id": None,
                        "interval": len(columns) - 1 - placed[0],
                        "note": "Trailing interval after the last tagged scene on this track.",
                    }
                )
            continue
        for left, right in zip(placed, placed[1:]):
            interval = right - left - 1
            if interval >= gap_threshold:
                long_gaps.append(
                    {
                        "track_ref": ref,
                        "title": track.get("title"),
                        "from_plan_id": columns[left].get("plan_id"),
                        "to_plan_id": columns[right].get("plan_id"),
                        "interval": interval,
                        "note": "Plain count of primary scenes between tagged placements.",
                    }
                )
    numerous = [
        {
            "plan_id": column.get("plan_id"),
            "title": column.get("title"),
            "delta_count": column.get("delta_count"),
            "tag_count": column.get("tag_count"),
        }
        for column in columns
        if int(column.get("delta_count") or 0) >= 2
    ]
    return {
        "unresolved_refs": unresolved,
        "scenes_without_placements": untagged,
        "long_gaps": long_gaps,
        "numerous_advancements": numerous,
        "gap_threshold": gap_threshold,
    }


def _subject_name(arc_id: str) -> str:
    slug = arc_id.rsplit("/", 1)[-1]
    if slug.endswith("-arc"):
        slug = slug[: -len("-arc")]
    return slug or arc_id


def _text(value: object) -> str:
    if value is None:
        return ""
    return html.escape(str(value), quote=True)


_CSS = """
:root {
  --bg: #f6f3ee;
  --ink: #1d1a16;
  --muted: #5c564e;
  --line: #d7d0c6;
  --panel: #fffdf9;
  --capability: #2f6f8f;
  --internal: #7a4ea3;
  --relational: #b5526a;
  --external: #3f7a4a;
  --discovery: #b07a1a;
  --threat: #8f2f2f;
  --written: #dce8d8;
  --proposed: #efe6d4;
  --maybe: #e4e0f0;
  --unlinked: #f3ddd8;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  font: 15px/1.45 "Segoe UI", sans-serif;
  color: var(--ink);
  background: var(--bg);
}
h1, h2 { font-weight: 650; margin: 0 0 0.4rem; }
h1 { font-size: 1.5rem; }
h2 { font-size: 1.05rem; }
.page-header, .legend, .filters, .board-wrap, .panels, .lists {
  padding: 1rem 1.25rem;
}
.lede, .note, .muted, .meta { color: var(--muted); }
.legend ul { display: flex; flex-wrap: wrap; gap: 0.6rem 1.2rem; padding: 0; margin: 0.4rem 0; list-style: none; }
.filters { display: flex; flex-wrap: wrap; gap: 0.8rem 1.2rem; align-items: end; }
.filters label { display: flex; flex-direction: column; gap: 0.2rem; font-size: 0.9rem; }
.board-scroll {
  overflow: auto;
  max-height: 70vh;
  border: 1px solid var(--line);
  background: var(--panel);
}
table.board { border-collapse: separate; border-spacing: 0; min-width: 100%; }
.board th, .board td {
  border-right: 1px solid var(--line);
  border-bottom: 1px solid var(--line);
  padding: 0.25rem;
  vertical-align: top;
}
.board th.scene {
  min-width: 7.6rem;
  max-width: 8.6rem;
  font-size: 0.78rem;
  font-weight: 600;
  cursor: pointer;
}
.board th.act {
  text-align: left;
  background: #ece6dc;
  position: sticky;
  top: 0;
  z-index: 3;
}
.board th.act .act-name {
  position: sticky;
  left: 16.2rem;
  display: inline-block;
  padding-right: 0.4rem;
}
.board th.scene { position: sticky; top: 1.7rem; z-index: 2; background: #faf7f2; }
.board th.row-label, .board td.row-label {
  position: sticky;
  left: 0;
  z-index: 4;
  min-width: 16rem;
  max-width: 18rem;
  background: #faf7f2;
  text-align: left;
  cursor: pointer;
}
.board th.row-label { z-index: 5; top: 0; }
.scene.written { background: var(--written); }
.scene.proposed { background: var(--proposed); }
.scene.maybe { background: var(--maybe); }
.scene.unlinked { box-shadow: inset 0 -3px 0 #b5526a; }
.scene.selected, .node.selected, .row-label.selected { outline: 2px solid #1d1a16; }
.cell { min-width: 7.6rem; height: 2.4rem; }
.nodes { display: flex; flex-wrap: wrap; gap: 0.2rem; }
.marker, .node {
  width: 0.95rem;
  height: 0.95rem;
  display: inline-block;
  border: 2px solid #333;
  cursor: pointer;
}
.marker.delta, .node.delta { background: currentColor; border-radius: 2px; }
.marker.reinforce, .node.reinforce { background: transparent; border-radius: 50%; }
.marker.texture, .node.texture {
  background: repeating-linear-gradient(45deg, currentColor, currentColor 2px, transparent 2px, transparent 4px);
  transform: rotate(45deg);
  border-radius: 1px;
}
.marker.proposed, .node.proposed { border-style: dashed; }
.marker.accepted, .node.accepted { border-style: solid; }
.node.kind-capability, .kind-capability { color: var(--capability); }
.node.kind-internal, .kind-internal { color: var(--internal); }
.node.kind-relational, .kind-relational { color: var(--relational); }
.node.kind-external, .kind-external { color: var(--external); }
.node.kind-discovery, .kind-discovery { color: var(--discovery); }
.node.kind-threat, .kind-threat { color: var(--threat); }
.kind-chip, .align, .swatch {
  display: inline-block;
  padding: 0 0.35rem;
  border: 1px solid currentColor;
  border-radius: 0.3rem;
  font-size: 0.8rem;
}
.swatch.proposed { border-style: dashed; }
.align.existing { background: #dce8d8; }
.align.planned { background: #efe6d4; }
.panels, .lists { display: grid; grid-template-columns: repeat(auto-fit, minmax(18rem, 1fr)); gap: 1rem; }
.panel, .lists article {
  background: var(--panel);
  border: 1px solid var(--line);
  padding: 0.8rem;
}
.detail-list { margin: 0; padding-left: 1.1rem; }
.hidden { display: none !important; }
button.linkish {
  background: none;
  border: 0;
  color: inherit;
  text-align: left;
  cursor: pointer;
  padding: 0;
  font: inherit;
}
"""

_JS = r"""
(function () {
  const data = JSON.parse(document.getElementById("overlay-data").textContent);
  const columns = data.columns || [];
  const lanes = data.lanes || [];
  const nodes = data.nodes || [];
  const planById = {};
  (data.plan || []).forEach(function (row) { planById[row.plan_id] = row; });
  const trackByRef = {};
  (data.tracks || []).forEach(function (track) { trackByRef[track.ref] = track; });

  function el(tag, attrs, text) {
    const node = document.createElement(tag);
    Object.keys(attrs || {}).forEach(function (key) {
      if (key === "className") node.className = attrs[key];
      else if (key.slice(0, 5) === "data-") node.setAttribute(key, attrs[key]);
      else node.setAttribute(key, attrs[key]);
    });
    if (text != null) node.textContent = text;
    return node;
  }

  function fillSelect(select, values) {
    values.forEach(function (value) {
      if (!value) return;
      const option = document.createElement("option");
      option.value = value;
      option.textContent = value;
      select.appendChild(option);
    });
  }

  const subjects = Array.from(new Set(lanes.map(function (lane) { return lane.subject; }))).sort();
  const kinds = Array.from(new Set(lanes.map(function (lane) { return lane.kind; }))).sort();
  fillSelect(document.getElementById("filter-subject"), subjects);
  fillSelect(document.getElementById("filter-kind"), kinds);

  function sceneClass(column) {
    const classes = ["scene", column.placement || "proposed"];
    if (column.unlinked) classes.push("unlinked");
    return classes.join(" ");
  }

  function renderBoard() {
    const head = document.getElementById("board-head");
    const body = document.getElementById("board-body");
    head.replaceChildren();
    body.replaceChildren();

    const actRow = document.createElement("tr");
    actRow.appendChild(el("th", { className: "row-label", scope: "col" }, "Act"));
    let currentAct = null;
    let spanStart = null;
    columns.forEach(function (column, index) {
      if (column.act_id !== currentAct) {
        if (spanStart != null) {
          actRow.lastChild.colSpan = index - spanStart;
        }
        currentAct = column.act_id;
        spanStart = index;
        const label = "Act " + (column.act_order || "") + (column.act_label ? " — " + column.act_label : "");
        const th = el("th", { className: "act", "data-act-id": column.act_id || "" });
        th.appendChild(el("span", { className: "act-name" }, label));
        actRow.appendChild(th);
      }
    });
    if (actRow.lastChild && spanStart != null) {
      actRow.lastChild.colSpan = columns.length - spanStart;
    }
    head.appendChild(actRow);

    const sceneRow = document.createElement("tr");
    sceneRow.appendChild(el("th", { className: "row-label", scope: "col" }, "Scene"));
    columns.forEach(function (column) {
      const th = el("th", {
        className: sceneClass(column),
        "data-plan-id": column.plan_id || "",
        "data-status": column.status || "",
        "data-unlinked": column.unlinked ? "1" : "0",
        title: column.plan_id || ""
      });
      th.appendChild(el("div", {}, column.title || column.plan_id || ""));
      th.appendChild(el("div", { className: "muted" }, (column.status || "") + (column.unlinked ? " · unlinked" : " · linked")));
      th.addEventListener("click", function () { selectScene(column.plan_id); });
      sceneRow.appendChild(th);
    });
    head.appendChild(sceneRow);

    lanes.forEach(function (lane) {
      const tr = document.createElement("tr");
      tr.setAttribute("data-track-ref", lane.ref || "");
      tr.setAttribute("data-subject", lane.subject || "");
      tr.setAttribute("data-kind", lane.kind || "");
      const label = el("th", { className: "row-label", scope: "row" });
      label.appendChild(el("div", {}, (lane.subject || "") + " · " + (lane.title || lane.id || "")));
      label.appendChild(el("div", { className: "kind-chip kind-" + (lane.kind || "") }, lane.kind || "unspecified"));
      label.addEventListener("click", function () { selectTrack(lane.ref); });
      tr.appendChild(label);
      columns.forEach(function (column) {
        const td = el("td", {
          className: "cell",
          "data-plan-id": column.plan_id || "",
          "data-status": column.status || "",
          "data-unlinked": column.unlinked ? "1" : "0"
        });
        const group = el("div", { className: "nodes" });
        nodes.filter(function (node) {
          return node.plan_id === column.plan_id && node.track_ref === lane.ref;
        }).forEach(function (node) {
          const marker = el("button", {
            className: ["node", node.role || "texture", node.status || "proposed", "kind-" + (node.kind || "")].join(" "),
            type: "button",
            "data-node-id": node.id,
            title: (node.role || "") + " · " + (node.status || "") + (node.scene_level ? " · scene-level" : " · beat")
          });
          marker.setAttribute("aria-label", (node.role || "tag") + " " + (node.milestone_title || node.track_title || ""));
          marker.addEventListener("click", function (event) {
            event.stopPropagation();
            selectNode(node.id);
          });
          group.appendChild(marker);
        });
        td.appendChild(group);
        td.addEventListener("click", function () { selectScene(column.plan_id); });
        tr.appendChild(td);
      });
      body.appendChild(tr);
    });
  }

  function displayValue(entry) {
    if (entry == null) return "";
    if (typeof entry === "string" || typeof entry === "number" || typeof entry === "boolean") return String(entry);
    if (typeof entry === "object") {
      if (entry.text) return String(entry.text);
      if (entry.statement) return String(entry.statement);
      if (entry.title) return String(entry.title);
    }
    return JSON.stringify(entry);
  }

  function addItem(list, label, value) {
    if (value == null || value === "") return;
    const item = document.createElement("li");
    const strong = document.createElement("strong");
    strong.textContent = label + ": ";
    item.appendChild(strong);
    if (Array.isArray(value)) {
      const nested = document.createElement("ul");
      value.forEach(function (entry) {
        const child = document.createElement("li");
        child.textContent = displayValue(entry);
        nested.appendChild(child);
      });
      item.appendChild(nested);
    } else {
      item.appendChild(document.createTextNode(displayValue(value)));
    }
    list.appendChild(item);
  }

  function renderSceneDetails(planId, node) {
    const row = planById[planId] || {};
    const body = document.getElementById("detail-body");
    body.replaceChildren();
    const list = document.createElement("ul");
    list.className = "detail-list";
    addItem(list, "Title", row.title);
    addItem(list, "Plan id", row.plan_id);
    addItem(list, "Status", row.status);
    addItem(list, "Linked card", row.literary_source === "scene" ? "full scene card" : "lightweight plan slot");
    addItem(list, "Card path", row.scene_path);
    addItem(list, "Scene id", row.scene_id);
    addItem(list, "Summary", row.summary);
    addItem(list, "Note", row.note);
    addItem(list, "Literary intent", row.literary_intent);
    addItem(list, "Reader learning", row.reader_learning);
    addItem(list, "Reader wonder", row.reader_wonder);
    addItem(list, "Reader withhold", row.reader_withhold);
    addItem(list, "Literary source", row.literary_source);
    if (node) {
      addItem(list, "Tag role", node.role);
      addItem(list, "Review status", node.status);
      addItem(list, "Alignment", node.alignment);
      addItem(list, "Track", node.track_title || node.track_ref);
      addItem(list, "Milestone", node.milestone_title || node.milestone_ref);
      addItem(list, "Intended delta", node.delta);
      addItem(list, "Disclosure note", node.disclosure);
      addItem(list, "Tag note", node.note);
      addItem(list, "Beat id", node.beat_id);
      addItem(list, "Beat action", node.beat_action);
      if (node.beat_missing) addItem(list, "Beat", "linked beat id is missing; no replacement beat was invented");
      if (node.scene_level) addItem(list, "Beat", "scene-level tag; no beat written");
    }
    body.appendChild(list);
  }

  function renderSlice(planId) {
    const body = document.getElementById("slice-body");
    body.replaceChildren();
    const sceneNodes = nodes.filter(function (node) { return node.plan_id === planId; });
    if (!sceneNodes.length) {
      body.appendChild(el("p", { className: "muted" }, "This scene has no journey tags."));
      return;
    }
    const list = document.createElement("ul");
    sceneNodes.forEach(function (node) {
      const item = document.createElement("li");
      const button = el("button", { className: "linkish", type: "button" },
        (node.role || "") + " · " + (node.subject || "") + " · " + (node.milestone_title || node.track_title || node.track_ref || ""));
      button.addEventListener("click", function () { selectNode(node.id); });
      item.appendChild(button);
      list.appendChild(item);
    });
    body.appendChild(list);
  }

  function renderTrack(trackRef) {
    const body = document.getElementById("track-body");
    body.replaceChildren();
    const track = trackByRef[trackRef];
    if (!track) {
      body.appendChild(el("p", { className: "muted" }, "Track not found."));
      return;
    }
    body.appendChild(el("p", {}, (track.title || track.id) + " · " + (track.kind || "")));
    const list = document.createElement("ol");
    (track.milestones || []).forEach(function (milestone) {
      const item = document.createElement("li");
      item.textContent = (milestone.title || milestone.id) + (milestone.placed ? " · placed" : " · unplaced") +
        (milestone.delta ? " — " + milestone.delta : "");
      list.appendChild(item);
    });
    body.appendChild(list);
    const placements = nodes.filter(function (node) { return node.track_ref === trackRef; });
    if (placements.length) {
      body.appendChild(el("p", {}, "Placements in book order:"));
      const placed = document.createElement("ul");
      placements.forEach(function (node) {
        const row = planById[node.plan_id] || {};
        const item = document.createElement("li");
        item.textContent = (row.title || node.plan_id) + " · " + (node.role || "") +
          (node.scene_level ? " · scene-level" : " · beat " + (node.beat_id || ""));
        placed.appendChild(item);
      });
      body.appendChild(placed);
    }
  }

  function clearSelected() {
    document.querySelectorAll(".selected").forEach(function (node) { node.classList.remove("selected"); });
  }

  function selectScene(planId) {
    clearSelected();
    document.querySelectorAll('[data-plan-id="' + CSS.escape(planId) + '"]').forEach(function (node) {
      node.classList.add("selected");
    });
    renderSceneDetails(planId, null);
    renderSlice(planId);
  }

  function selectNode(nodeId) {
    const node = nodes.find(function (item) { return item.id === nodeId; });
    if (!node) return;
    selectScene(node.plan_id);
    const marker = document.querySelector('[data-node-id="' + CSS.escape(nodeId) + '"]');
    if (marker) marker.classList.add("selected");
    renderSceneDetails(node.plan_id, node);
    if (node.track_ref) renderTrack(node.track_ref);
  }

  function selectTrack(trackRef) {
    clearSelected();
    const row = document.querySelector('[data-track-ref="' + CSS.escape(trackRef) + '"]');
    if (row) row.querySelector(".row-label").classList.add("selected");
    renderTrack(trackRef);
  }

  function applyFilters() {
    const subject = document.getElementById("filter-subject").value;
    const kind = document.getElementById("filter-kind").value;
    const status = document.getElementById("filter-status").value;
    document.querySelectorAll("#board-body tr").forEach(function (tr) {
      const subjectOk = !subject || tr.getAttribute("data-subject") === subject;
      const kindOk = !kind || tr.getAttribute("data-kind") === kind;
      tr.classList.toggle("hidden", !(subjectOk && kindOk));
    });
    columns.forEach(function (column) {
      let show = true;
      if (status === "written" || status === "proposed" || status === "maybe") show = column.status === status;
      if (status === "unlinked") show = !!column.unlinked;
      document.querySelectorAll('[data-plan-id="' + CSS.escape(column.plan_id || "") + '"]').forEach(function (node) {
        node.classList.toggle("hidden", !show);
      });
    });
  }

  function renderLists() {
    const unplaced = document.getElementById("unplaced-list");
    unplaced.replaceChildren();
    const unmapped = data.unmapped_milestones || [];
    if (!unmapped.length) unplaced.appendChild(el("p", { className: "muted" }, "No unplaced milestones."));
    else {
      const list = document.createElement("ul");
      unmapped.forEach(function (item) {
        const li = document.createElement("li");
        li.textContent = (item.title || item.milestone_id) + " · " + (item.ref || "") +
          (item.delta ? " — " + item.delta : "");
        list.appendChild(li);
      });
      unplaced.appendChild(list);
    }

    const alts = document.getElementById("alt-list");
    alts.replaceChildren();
    const alternatives = data.alternatives || [];
    if (!alternatives.length) alts.appendChild(el("p", { className: "muted" }, "No alternative placements."));
    else {
      const list = document.createElement("ul");
      alternatives.forEach(function (row) {
        const li = document.createElement("li");
        li.textContent = (row.title || row.plan_id) + " · " + (row.plan_id || "") +
          " · alternative to " + (row.alternative_to || "") + " · " + (row.status || "");
        list.appendChild(li);
      });
      alts.appendChild(list);
    }

    const diag = document.getElementById("diag-list");
    diag.replaceChildren();
    const diagnostics = data.diagnostics || {};
    function section(title, items, empty, format) {
      diag.appendChild(el("h3", {}, title));
      if (!items.length) {
        diag.appendChild(el("p", { className: "muted" }, empty));
        return;
      }
      const list = document.createElement("ul");
      items.forEach(function (item) {
        const li = document.createElement("li");
        li.textContent = format(item);
        list.appendChild(li);
      });
      diag.appendChild(list);
    }
    section("Unresolved refs", diagnostics.unresolved_refs || [], "None.", function (item) { return String(item); });
    section("Scenes without placements", diagnostics.scenes_without_placements || [], "None.", function (item) {
      return (item.title || item.plan_id) + " · " + (item.plan_id || "") + " (not an error)";
    });
    section("Possible long gaps", diagnostics.long_gaps || [], "None at the current interval threshold.", function (item) {
      return (item.title || item.track_ref) + " · interval " + item.interval +
        " between " + (item.from_plan_id || "?") + " and " + (item.to_plan_id || "end");
    });
    section("Scenes with numerous advancements", diagnostics.numerous_advancements || [], "None.", function (item) {
      return (item.title || item.plan_id) + " · delta count " + item.delta_count;
    });
  }

  renderBoard();
  renderLists();
  document.getElementById("filter-subject").addEventListener("change", applyFilters);
  document.getElementById("filter-kind").addEventListener("change", applyFilters);
  document.getElementById("filter-status").addEventListener("change", applyFilters);
})();
"""
