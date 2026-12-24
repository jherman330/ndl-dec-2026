"""Read-only journey tracks, milestone refs, and act-plan projection."""

from __future__ import annotations

import re
from pathlib import Path

from ndl.repo import load_document, repo_root
from ndl.resolve import is_archive

TRACK_KINDS = ("external", "capability", "internal", "relational", "discovery", "threat")
TAG_ROLES = ("delta", "reinforce", "texture")
TAG_STATUSES = ("proposed", "accepted")
LOCAL_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")
ROOTS = ("references", "domain", "patterns")


def parse_track_ref(ref: str) -> tuple[str, str] | None:
    """Return (arc_id, track_id) for `<arc-id>#<track-id>`."""
    if not isinstance(ref, str) or ref.count("#") != 1:
        return None
    arc_id, rest = ref.split("#", 1)
    if not arc_id or not rest or "/" in rest or not LOCAL_ID.match(rest):
        return None
    return arc_id, rest


def parse_milestone_ref(ref: str) -> tuple[str, str, str] | None:
    """Return (arc_id, track_id, milestone_id) for `<arc-id>#<track-id>/<milestone-id>`."""
    if not isinstance(ref, str) or ref.count("#") != 1:
        return None
    arc_id, rest = ref.split("#", 1)
    if not arc_id or rest.count("/") != 1:
        return None
    track_id, milestone_id = rest.split("/", 1)
    if not LOCAL_ID.match(track_id) or not LOCAL_ID.match(milestone_id):
        return None
    return arc_id, track_id, milestone_id


def load_documents(root: Path | None = None) -> dict[str, dict]:
    """Load current narrative artifacts, excluding archive and generated prose."""
    root = root or repo_root()
    documents: dict[str, dict] = {}
    for path in _artifact_paths(root):
        try:
            loaded = load_document(path)
        except (OSError, ValueError):
            continue
        if not isinstance(loaded, dict) or "id" not in loaded:
            continue
        identifier = str(loaded["id"])
        if identifier not in documents:
            documents[identifier] = loaded
    return documents


def journey_errors(documents: dict[str, dict], root: Path | None = None) -> list[str]:
    """Validate tracks, plan ids, tags, and beat targets. Legacy records stay valid."""
    root = root or repo_root()
    errors: list[str] = []
    catalog = _track_catalog(documents, errors)
    plan_index = _plan_index(documents, errors)
    for identifier, doc in documents.items():
        if doc.get("status") == "superseded":
            continue
        if doc.get("type") == "arc":
            errors.extend(_arc_track_errors(identifier, doc, documents, catalog))
        if doc.get("type") == "act":
            errors.extend(_act_journey_errors(identifier, doc, documents, catalog, plan_index, root))
    return errors


def project_journeys(work_id: str, *, root: Path | None = None) -> dict:
    """Return a JSON-compatible journey projection for one work.

    Book order comes from act `order` and each act's scene list. Arc order,
    filenames, and scene numbers are not used as chronology.
    """
    root = root or repo_root()
    documents = load_documents(root)
    diagnostics = journey_errors(documents, root)
    work = documents.get(work_id)
    if not isinstance(work, dict) or work.get("type") != "book":
        diagnostics.append(f"{work_id}: work does not resolve to a book")
        return {
            "work": work_id,
            "plan": [],
            "alternatives": [],
            "tracks": [],
            "unmapped_milestones": [],
            "untagged_scenes": [],
            "diagnostics": diagnostics,
        }

    catalog = _track_catalog(documents, [])
    acts = [
        (identifier, doc)
        for identifier, doc in documents.items()
        if doc.get("type") == "act"
        and doc.get("work") == work_id
        and doc.get("status") != "superseded"
    ]
    acts.sort(key=lambda item: (int(item[1].get("order") or 0), item[0]))

    plan: list[dict] = []
    alternatives: list[dict] = []
    tagged_milestones: set[str] = set()
    tagged_tracks: set[str] = set()

    for act_id, act in acts:
        scenes = [row for row in (act.get("scenes") or []) if isinstance(row, dict)]
        scenes.sort(key=lambda row: int(row.get("order") or 0))
        for row in scenes:
            projected = _project_plan_row(act_id, act, row, documents, catalog, root)
            for tag in projected.get("journey_tags") or []:
                if tag.get("milestone_ref"):
                    tagged_milestones.add(str(tag["milestone_ref"]))
                if tag.get("track_ref"):
                    tagged_tracks.add(str(tag["track_ref"]))
                if tag.get("resolved_track_ref"):
                    tagged_tracks.add(str(tag["resolved_track_ref"]))
            if row.get("alternative_to"):
                alternatives.append(projected)
            else:
                plan.append(projected)

    tracks = []
    unmapped: list[dict] = []
    for arc_id, arc in sorted(documents.items()):
        if arc.get("type") != "arc" or arc.get("work") != work_id or arc.get("status") == "superseded":
            continue
        for track in arc.get("tracks") or []:
            if not isinstance(track, dict) or not isinstance(track.get("id"), str):
                continue
            track_ref = f"{arc_id}#{track['id']}"
            milestones = []
            for milestone in track.get("milestones") or []:
                if not isinstance(milestone, dict) or not isinstance(milestone.get("id"), str):
                    continue
                milestone_ref = f"{track_ref}/{milestone['id']}"
                placed = milestone_ref in tagged_milestones
                item = {
                    "id": milestone["id"],
                    "ref": milestone_ref,
                    "title": milestone.get("title"),
                    "delta": milestone.get("delta"),
                    "before": milestone.get("before"),
                    "after": milestone.get("after"),
                    "disclosure": milestone.get("disclosure"),
                    "placed": placed,
                }
                milestones.append(item)
                if not placed:
                    unmapped.append(
                        {
                            "ref": milestone_ref,
                            "arc_id": arc_id,
                            "track_id": track["id"],
                            "milestone_id": milestone["id"],
                            "title": milestone.get("title"),
                            "delta": milestone.get("delta"),
                        }
                    )
            tracks.append(
                {
                    "arc_id": arc_id,
                    "id": track["id"],
                    "ref": track_ref,
                    "title": track.get("title"),
                    "kind": track.get("kind"),
                    "participants": list(track.get("participants") or []),
                    "milestones": milestones,
                    "tagged": track_ref in tagged_tracks,
                }
            )

    untagged = [
        {
            "plan_id": row.get("plan_id"),
            "act_id": row.get("act_id"),
            "order": row.get("order"),
            "title": row.get("title"),
            "scene_id": row.get("scene_id"),
        }
        for row in plan
        if not row.get("journey_tags")
    ]
    return {
        "work": work_id,
        "plan": plan,
        "alternatives": alternatives,
        "tracks": tracks,
        "unmapped_milestones": unmapped,
        "untagged_scenes": untagged,
        "diagnostics": diagnostics,
    }


def _project_plan_row(
    act_id: str,
    act: dict,
    row: dict,
    documents: dict[str, dict],
    catalog: dict,
    root: Path,
) -> dict:
    scene_id = row.get("scene_id") if isinstance(row.get("scene_id"), str) else None
    scene = documents.get(scene_id) if scene_id else None
    linked = isinstance(scene, dict) and scene.get("type") == "scene"
    literary = {
        "summary": row.get("summary"),
        "literary_intent": row.get("literary_intent"),
        "reader_learning": row.get("reader_learning"),
        "reader_wonder": row.get("reader_wonder"),
        "reader_withhold": row.get("reader_withhold"),
        "literary_source": "plan",
    }
    scene_path = None
    if linked:
        literary = {
            "summary": scene.get("summary") or row.get("summary"),
            "literary_intent": scene.get("literary_intent") or row.get("literary_intent"),
            "reader_learning": scene.get("reader_learning") or row.get("reader_learning"),
            "reader_wonder": scene.get("reader_wonder") or row.get("reader_wonder"),
            "reader_withhold": scene.get("reader_withhold") or row.get("reader_withhold"),
            "literary_source": "scene",
        }
        try:
            scene_path = logical_path(scene_id, root)
        except Exception:
            scene_path = None
    tags = []
    for tag in row.get("journey_tags") or []:
        if isinstance(tag, dict):
            tags.append(_project_tag(tag, scene_id, documents, catalog, root))
    return {
        "plan_id": row.get("plan_id"),
        "act_id": act_id,
        "act_order": act.get("order"),
        "act_label": act.get("label"),
        "order": row.get("order"),
        "title": row.get("title"),
        "status": row.get("status"),
        "scene_id": scene_id,
        "scene_path": scene_path,
        "note": row.get("note"),
        "alternative_to": row.get("alternative_to"),
        "journey_tags": tags,
        **literary,
    }


def logical_path(identifier: str, root: Path) -> str | None:
    from ndl.resolve import ResolveError, resolve

    try:
        return resolve(identifier, root=root).relative_to(root).as_posix()
    except (ResolveError, ValueError):
        return None


def _project_tag(tag: dict, scene_id: str | None, documents: dict[str, dict], catalog: dict, root: Path) -> dict:
    projected = {
        "role": tag.get("role"),
        "status": tag.get("status"),
        "alignment": tag.get("alignment"),
        "note": tag.get("note"),
        "milestone_ref": tag.get("milestone_ref"),
        "track_ref": tag.get("track_ref"),
        "beat_id": tag.get("beat_id"),
        "resolved_track_ref": None,
        "beat": None,
        "is_delta": tag.get("role") == "delta",
    }
    milestone_ref = tag.get("milestone_ref")
    track_ref = tag.get("track_ref")
    if isinstance(milestone_ref, str):
        parsed = parse_milestone_ref(milestone_ref)
        if parsed:
            projected["resolved_track_ref"] = f"{parsed[0]}#{parsed[1]}"
            projected["milestone"] = catalog["milestones"].get(milestone_ref)
    elif isinstance(track_ref, str):
        projected["resolved_track_ref"] = track_ref
        projected["track"] = catalog["tracks"].get(track_ref)
    beat_id = tag.get("beat_id")
    if isinstance(beat_id, str) and scene_id:
        beat = _find_scene_beat(scene_id, beat_id, documents)
        if beat is not None:
            projected["beat"] = {
                "id": beat.get("id"),
                "order": beat.get("order"),
                "action": beat.get("action"),
            }
        else:
            projected["beat"] = {"id": beat_id, "missing": True}
    return projected


def _arc_track_errors(identifier: str, doc: dict, documents: dict[str, dict], catalog: dict) -> list[str]:
    errors: list[str] = []
    tracks = doc.get("tracks")
    if tracks is None:
        return errors
    if not isinstance(tracks, list):
        return [f"{identifier}: tracks must be a list"]
    seen_tracks: set[str] = set()
    work = doc.get("work")
    world = _world_prefix(str(work) if isinstance(work, str) else "")
    for index, track in enumerate(tracks):
        if not isinstance(track, dict):
            continue
        track_id = track.get("id")
        if not isinstance(track_id, str) or not LOCAL_ID.match(track_id):
            errors.append(f"{identifier}: tracks/{index}: malformed track id {track_id!r}")
            continue
        if track_id in seen_tracks:
            errors.append(f"{identifier}: duplicate track id {track_id}")
        seen_tracks.add(track_id)
        seen_milestones: set[str] = set()
        for milestone_index, milestone in enumerate(track.get("milestones") or []):
            if not isinstance(milestone, dict):
                continue
            milestone_id = milestone.get("id")
            if not isinstance(milestone_id, str) or not LOCAL_ID.match(milestone_id):
                errors.append(
                    f"{identifier}: tracks/{index}/milestones/{milestone_index}: malformed milestone id {milestone_id!r}"
                )
                continue
            if milestone_id in seen_milestones:
                errors.append(f"{identifier}: track {track_id} duplicate milestone id {milestone_id}")
            seen_milestones.add(milestone_id)
        for participant_index, participant in enumerate(track.get("participants") or []):
            if not isinstance(participant, str):
                continue
            if not _looks_like_bio_id(participant):
                continue
            target = documents.get(participant)
            if target is None:
                errors.append(
                    f"{identifier}: tracks/{index}/participants/{participant_index} {participant} does not resolve"
                )
            elif target.get("type") != "bio":
                errors.append(
                    f"{identifier}: tracks/{index}/participants/{participant_index} {participant} is not a bio"
                )
            elif world and not participant.startswith(world):
                errors.append(
                    f"{identifier}: tracks/{index}/participants/{participant_index} {participant} is outside this world"
                )
    return errors


def _act_journey_errors(
    identifier: str,
    doc: dict,
    documents: dict[str, dict],
    catalog: dict,
    plan_index: dict[str, dict[str, str]],
    root: Path,
) -> list[str]:
    errors: list[str] = []
    work = str(doc.get("work") or "")
    work_plans = plan_index.get(work) or {}
    for index, row in enumerate(doc.get("scenes") or []):
        if not isinstance(row, dict):
            continue
        plan_id = row.get("plan_id")
        alternative_to = row.get("alternative_to")
        if isinstance(alternative_to, str):
            if not isinstance(plan_id, str):
                errors.append(f"{identifier}: scenes/{index}: alternative_to requires plan_id")
            elif alternative_to == plan_id:
                errors.append(f"{identifier}: scenes/{index}: alternative_to cannot name itself")
            elif alternative_to not in work_plans:
                errors.append(
                    f"{identifier}: scenes/{index}: alternative_to {alternative_to} does not resolve in this work"
                )
            elif work_plans[alternative_to] == identifier and alternative_to == plan_id:
                errors.append(f"{identifier}: scenes/{index}: alternative_to cannot name itself")
        scene_id = row.get("scene_id") if isinstance(row.get("scene_id"), str) else None
        for tag_index, tag in enumerate(row.get("journey_tags") or []):
            if not isinstance(tag, dict):
                continue
            errors.extend(
                _tag_errors(
                    identifier,
                    index,
                    tag_index,
                    tag,
                    work,
                    scene_id,
                    documents,
                    catalog,
                    root,
                )
            )
    return errors


def _tag_errors(
    identifier: str,
    scene_index: int,
    tag_index: int,
    tag: dict,
    work: str,
    scene_id: str | None,
    documents: dict[str, dict],
    catalog: dict,
    root: Path,
) -> list[str]:
    errors: list[str] = []
    label = f"{identifier}: scenes/{scene_index}/journey_tags/{tag_index}"
    role = tag.get("role")
    milestone_ref = tag.get("milestone_ref")
    track_ref = tag.get("track_ref")
    has_milestone = isinstance(milestone_ref, str)
    has_track = isinstance(track_ref, str)
    if has_milestone == has_track:
        errors.append(f"{label}: tag needs exactly one of milestone_ref or track_ref")
        return errors
    if role == "delta" and not has_milestone:
        errors.append(f"{label}: delta requires milestone_ref")
    if has_milestone:
        parsed = parse_milestone_ref(milestone_ref)
        if parsed is None:
            errors.append(f"{label}: malformed milestone_ref {milestone_ref}")
        else:
            arc_id, track_id, milestone_id = parsed
            errors.extend(_ref_target_errors(label, arc_id, work, documents, "milestone"))
            if milestone_ref not in catalog["milestones"] and arc_id in documents:
                if f"{arc_id}#{track_id}" not in catalog["tracks"]:
                    errors.append(f"{label}: unknown track {track_id} in {arc_id}")
                else:
                    errors.append(f"{label}: unknown milestone {milestone_id} in {arc_id}#{track_id}")
    if has_track:
        parsed_track = parse_track_ref(track_ref)
        if parsed_track is None:
            errors.append(f"{label}: malformed track_ref {track_ref}")
        else:
            arc_id, track_id = parsed_track
            errors.extend(_ref_target_errors(label, arc_id, work, documents, "track"))
            if track_ref not in catalog["tracks"] and arc_id in documents:
                errors.append(f"{label}: unknown track {track_id} in {arc_id}")
    beat_id = tag.get("beat_id")
    if isinstance(beat_id, str):
        errors.extend(_beat_target_errors(label, beat_id, scene_id, documents, root))
    return errors


def _ref_target_errors(
    label: str,
    arc_id: str,
    work: str,
    documents: dict[str, dict],
    kind: str,
) -> list[str]:
    target = documents.get(arc_id)
    if target is None:
        return [f"{label}: {kind} arc {arc_id} does not resolve"]
    if target.get("type") != "arc":
        return [f"{label}: {arc_id} is not an arc"]
    if target.get("status") == "superseded":
        return [f"{label}: arc {arc_id} is superseded"]
    target_work = target.get("work")
    if isinstance(target_work, str) and work and target_work != work:
        return [f"{label}: cross-work link to {arc_id}"]
    return []


def _beat_target_errors(
    label: str,
    beat_id: str,
    scene_id: str | None,
    documents: dict[str, dict],
    root: Path,
) -> list[str]:
    if not scene_id:
        return [f"{label}: beat_id requires a linked scene_id"]
    scene = documents.get(scene_id)
    if not isinstance(scene, dict) or scene.get("type") != "scene":
        return [f"{label}: scene_id {scene_id} does not resolve"]
    if scene.get("status") == "superseded":
        return [f"{label}: scene {scene_id} is superseded; beat target is stale"]
    beats = _scene_beats_doc(scene_id, scene, documents)
    if beats is None:
        if _historical_beat(scene_id, beat_id, root):
            return [f"{label}: beat_id {beat_id} is a stale historical target"]
        return [f"{label}: scene {scene_id} has no current beats file"]
    if beats.get("status") == "superseded":
        return [f"{label}: beats for {scene_id} are superseded; beat target is stale"]
    current_ids = {
        str(beat.get("id"))
        for beat in beats.get("beats") or []
        if isinstance(beat, dict) and beat.get("id")
    }
    if beat_id in current_ids:
        owner_scene = beats.get("scene_id")
        if isinstance(owner_scene, str) and owner_scene != scene_id:
            return [f"{label}: beat_id {beat_id} belongs to {owner_scene}"]
        return []
    other = _beat_owner_scene(beat_id, documents)
    if other and other != scene_id:
        return [f"{label}: beat_id {beat_id} belongs to {other}"]
    if _historical_beat(scene_id, beat_id, root):
        return [f"{label}: beat_id {beat_id} is a stale historical target"]
    return [f"{label}: beat_id {beat_id} does not resolve in {scene_id}"]


def _track_catalog(documents: dict[str, dict], errors: list[str]) -> dict:
    tracks: dict[str, dict] = {}
    milestones: dict[str, dict] = {}
    for identifier, doc in documents.items():
        if doc.get("type") != "arc" or doc.get("status") == "superseded":
            continue
        for track in doc.get("tracks") or []:
            if not isinstance(track, dict) or not isinstance(track.get("id"), str):
                continue
            track_ref = f"{identifier}#{track['id']}"
            tracks[track_ref] = track
            for milestone in track.get("milestones") or []:
                if not isinstance(milestone, dict) or not isinstance(milestone.get("id"), str):
                    continue
                milestones[f"{track_ref}/{milestone['id']}"] = milestone
    return {"tracks": tracks, "milestones": milestones}


def _plan_index(documents: dict[str, dict], errors: list[str]) -> dict[str, dict[str, str]]:
    index: dict[str, dict[str, str]] = {}
    for identifier, doc in documents.items():
        if doc.get("type") != "act" or doc.get("status") == "superseded":
            continue
        work = str(doc.get("work") or "")
        seen = index.setdefault(work, {})
        for row_index, row in enumerate(doc.get("scenes") or []):
            if not isinstance(row, dict):
                continue
            plan_id = row.get("plan_id")
            if not isinstance(plan_id, str):
                continue
            if not LOCAL_ID.match(plan_id):
                errors.append(f"{identifier}: scenes/{row_index}: malformed plan_id {plan_id!r}")
                continue
            if plan_id in seen:
                errors.append(
                    f"{work}: duplicate plan_id {plan_id} in {seen[plan_id]} and {identifier}"
                )
            else:
                seen[plan_id] = identifier
    return index


def _scene_beats_doc(scene_id: str, scene: dict, documents: dict[str, dict]) -> dict | None:
    beats_id = scene.get("beats_id")
    if isinstance(beats_id, str) and isinstance(documents.get(beats_id), dict):
        return documents[beats_id]
    fallback = scene_id.replace("/scenes/", "/beats/")
    loaded = documents.get(fallback)
    return loaded if isinstance(loaded, dict) else None


def _find_scene_beat(scene_id: str, beat_id: str, documents: dict[str, dict]) -> dict | None:
    scene = documents.get(scene_id)
    if not isinstance(scene, dict):
        return None
    beats = _scene_beats_doc(scene_id, scene, documents)
    if not isinstance(beats, dict):
        return None
    for beat in beats.get("beats") or []:
        if isinstance(beat, dict) and beat.get("id") == beat_id:
            return beat
    return None


def _beat_owner_scene(beat_id: str, documents: dict[str, dict]) -> str | None:
    for doc in documents.values():
        if doc.get("type") != "beats" or doc.get("status") == "superseded":
            continue
        for beat in doc.get("beats") or []:
            if isinstance(beat, dict) and beat.get("id") == beat_id:
                scene_id = doc.get("scene_id")
                return str(scene_id) if isinstance(scene_id, str) else None
    return None


def _historical_beat(scene_id: str, beat_id: str, root: Path) -> bool:
    slug = scene_id.rsplit("/", 1)[-1]
    book = scene_id.rsplit("/scenes/", 1)[0]
    revisions = root.joinpath(*book.split("/")) / "scenes" / slug / "revisions"
    if not revisions.is_dir():
        return False
    for path in revisions.glob("*/beats.yaml"):
        try:
            loaded = load_document(path)
        except (OSError, ValueError):
            continue
        if not isinstance(loaded, dict):
            continue
        for beat in loaded.get("beats") or []:
            if isinstance(beat, dict) and beat.get("id") == beat_id:
                return True
    return False


def _looks_like_bio_id(value: str) -> bool:
    return "/" in value


def _world_prefix(work: str) -> str:
    parts = work.split("/")
    if len(parts) >= 2 and parts[0] == "domain":
        return f"domain/{parts[1]}/"
    if len(parts) >= 2 and parts[0] == "references":
        return f"references/{parts[1]}/"
    return ""


def _artifact_paths(root: Path) -> list[Path]:
    found: list[Path] = []
    for name in ROOTS:
        base = root / name
        if not base.exists():
            continue
        for path in base.rglob("*"):
            if path.suffix.lower() in {".yaml", ".yml", ".md"} and path.is_file():
                if path.name == ".gitkeep" or is_archive(path):
                    continue
                if path.name == "prose.md":
                    continue
                if path.parent.name == "history" and path.parent.parent.name == "prose":
                    continue
                if path.parent.name == "revisions" and path.parent.parent.name == "prose":
                    continue
                if "revisions" in path.parts and path.name != "manifest.yaml":
                    continue
                found.append(path)
    return sorted(found)
