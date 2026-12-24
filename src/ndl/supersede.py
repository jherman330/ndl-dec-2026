"""Preview and apply scene supersession without regenerating downstream prose."""

from __future__ import annotations

from pathlib import Path

import yaml

from ndl.approve import observation_approval_id, prose_approval_id
from ndl.contributions import accepted_contributions, iter_enrichment_items, orphaned_identities
from ndl.history import archive_approval, snapshot_scene_revision
from ndl.observe import current_observation_path, derive_worldstate, worldstate_path
from ndl.repo import load_document, posix_rel, repo_root
from ndl.resolve import canonical_prose_path, is_scene_directory, read_prose, read_scene
from ndl.selection import load_current_selection
from ndl.worldstate import resolve_state


class SupersedeError(Exception):
    """A scene revision could not be previewed or superseded."""


def preview_supersede(
    *,
    scene: str | None = None,
    start: str | None = None,
    end: str | None = None,
    root: Path | None = None,
) -> dict:
    root = root or repo_root()
    scene_ids = _scene_group(scene=scene, start=start, end=end, root=root)
    return _preview(scene_ids, root=root)


def apply_supersede(
    *,
    scene: str | None = None,
    start: str | None = None,
    end: str | None = None,
    reviewer: str,
    root: Path | None = None,
) -> dict:
    root = root or repo_root()
    if not isinstance(reviewer, str) or not reviewer.strip():
        raise SupersedeError("supersession requires an explicit reviewer")
    scene_ids = _scene_group(scene=scene, start=start, end=end, root=root)
    preview = _preview(scene_ids, root=root)
    snapshots = []
    try:
        for scene_id in scene_ids:
            snapshots.append(
                snapshot_scene_revision(
                    scene_id,
                    root=root,
                    notes=f"Superseded by {reviewer.strip()}. Historical revision only.",
                )
            )
        for scene_id in scene_ids:
            _mark_superseded(scene_id, root=root)
    except Exception:
        _restore_snapshots(snapshots, scene_ids[: len(snapshots)], root=root)
        raise
    preview["applied"] = True
    preview["reviewer"] = reviewer.strip()
    preview["snapshots"] = snapshots
    preview["orphaned_identities"] = orphaned_identities(_book_dir(scene_ids[0], root), root=root)
    return preview


def _preview(scene_ids: list[str], *, root: Path) -> dict:
    book_dir = _book_dir(scene_ids[0], root)
    contributions = []
    planned_events = []
    for scene_id in scene_ids:
        scene, scene_path = read_scene(scene_id, root=root)
        observation = _load_optional(current_observation_path(scene_id, root=root))
        worldstate = _load_optional(worldstate_path(scene_id, root=root))
        contributions.append(
            {
                "scene_id": scene_id,
                "scene_status": scene.get("status"),
                "prose_present": bool(read_prose(scene_id, root=root)),
                "observation_id": None if observation is None else observation.get("id"),
                "observation_status": None if observation is None else observation.get("status"),
                "observation_revision": None if observation is None else observation.get("revision") or 1,
                "worldstate_status": None if worldstate is None else worldstate.get("status"),
                "worldstate_changes": []
                if worldstate is None
                else [item.get("id") for item in worldstate.get("changes") or [] if isinstance(item, dict)],
                "accepted_enrichment": []
                if observation is None
                else [
                    item.get("id")
                    for _category, item in iter_enrichment_items(observation)
                    if item.get("status") == "accepted"
                ],
            }
        )
        beats_path = scene_path.parent / "beats.yaml"
        beats = _load_optional(beats_path)
        if isinstance(beats, dict):
            for beat in beats.get("beats") or []:
                if isinstance(beat, dict) and beat.get("action"):
                    planned_events.append({"scene_id": scene_id, "action": beat.get("action")})
    later = _later_scenes(scene_ids, root=root)
    before_state = {}
    after_preview_gaps = []
    for later_id in later:
        before_state[later_id] = [
            {
                "subject": item.get("subject"),
                "dimension": item.get("dimension"),
                "key": item.get("key"),
                "fact": item.get("fact"),
            }
            for item in resolve_state(later_id, when="before", root=root).get("entries") or []
        ]
    # Preview does not mutate, so condition changes are inferred from contributions
    # that later scenes currently receive from the targeted scenes.
    changing_conditions = []
    changing_facts = []
    for later_id in later:
        for item in accepted_contributions(later_id, root=root):
            if item.get("scene_id") in scene_ids:
                changing_facts.append(
                    {
                        "scene_id": later_id,
                        "contribution_id": item.get("id"),
                        "summary": item.get("summary"),
                    }
                )
        resolved = resolve_state(later_id, when="before", root=root)
        for applied in resolved.get("applied") or []:
            if applied.get("scene_id") in scene_ids:
                changing_conditions.append(
                    {
                        "scene_id": later_id,
                        "origin": applied.get("scene_id"),
                        "identity": applied.get("identity"),
                    }
                )
    stale_selections = []
    affected_prose = []
    unsupported_observations = []
    affected_cards = []
    targeted_subjects = set()
    targeted_refs = set()
    for scene_id in scene_ids:
        observation = _load_optional(current_observation_path(scene_id, root=root))
        if observation:
            for _category, item in iter_enrichment_items(observation):
                if item.get("id"):
                    targeted_refs.add(str(item["id"]))
                    targeted_refs.add(f"{observation.get('id')}@{observation.get('revision') or 1}#{item['id']}")
                if item.get("claim_id"):
                    targeted_refs.add(str(item["claim_id"]))
                if item.get("identity_id"):
                    targeted_subjects.add(str(item["identity_id"]))
                if item.get("subject"):
                    targeted_subjects.add(str(item["subject"]))
            for change in observation.get("worldstate_changes") or []:
                if isinstance(change, dict) and change.get("id"):
                    targeted_refs.add(str(change["id"]))
                    if change.get("claim_id"):
                        targeted_refs.add(str(change["claim_id"]))
    for later_id in later:
        selection = load_current_selection(later_id, root=root)
        if selection.get("fresh"):
            stale_selections.append(later_id)
        if read_prose(later_id, root=root):
            affected_prose.append(later_id)
        later_observation = _load_optional(current_observation_path(later_id, root=root))
        if later_observation:
            for change in later_observation.get("worldstate_changes") or []:
                if not isinstance(change, dict):
                    continue
                depends = [str(item) for item in change.get("depends_on") or []]
                if depends and any(item in targeted_refs for item in depends):
                    unsupported_observations.append(
                        {
                            "scene_id": later_id,
                            "change_id": change.get("id"),
                            "support": change.get("support"),
                            "depends_on": depends,
                        }
                    )
            for _category, item in iter_enrichment_items(later_observation):
                depends = [str(value) for value in item.get("depends_on") or []]
                if depends and any(value in targeted_refs for value in depends):
                    unsupported_observations.append(
                        {
                            "scene_id": later_id,
                            "item_id": item.get("id"),
                            "support": item.get("support"),
                            "depends_on": depends,
                        }
                    )
            applied_from_target = {
                tuple(applied.get("identity") or [])
                for applied in resolve_state(later_id, when="before", root=root).get("applied") or []
                if applied.get("scene_id") in scene_ids
            }
            for reconciliation in later_observation.get("reconciliations") or []:
                if not isinstance(reconciliation, dict):
                    continue
                identity = (
                    reconciliation.get("subject"),
                    reconciliation.get("dimension"),
                    reconciliation.get("key"),
                )
                if identity in applied_from_target:
                    unsupported_observations.append(
                        {
                            "scene_id": later_id,
                            "reconciliation": list(identity),
                            "reason": "downstream reconciliation depends on a targeted scene contribution",
                        }
                    )
        later_scene, _path = read_scene(later_id, root=root)
        declared = []
        for kind in ("appearing", "impacting"):
            for item in (later_scene.get("cast") or {}).get(kind) or []:
                if isinstance(item, dict) and item.get("id") in targeted_subjects:
                    declared.append(item.get("id"))
        deps = later_scene.get("dependencies") or {}
        for kind in ("characters", "entities"):
            for item in deps.get(kind) or []:
                if item in targeted_subjects:
                    declared.append(item)
        if declared:
            affected_cards.append({"scene_id": later_id, "identities": sorted(set(declared))})
    return {
        "applied": False,
        "scenes": contributions,
        "contributions_ceasing": contributions,
        "changing_conditions": changing_conditions,
        "changing_facts": changing_facts,
        "planned_events": planned_events,
        "orphaned_identities": orphaned_identities(book_dir, root=root, ignore_scenes=set(scene_ids)),
        "unsupported_downstream_observations": unsupported_observations,
        "affected_downstream_prose": affected_prose,
        "stale_context_selections": stale_selections,
        "affected_scene_cards": affected_cards,
        "later_state_before": before_state,
        "notes": [
            "Preview does not mutate files.",
            "Planned beats are intentions, not established conditions.",
            "Downstream prose is not regenerated.",
        ],
    }


def _mark_superseded(scene_id: str, *, root: Path) -> None:
    observation_path = current_observation_path(scene_id, root=root)
    if observation_path.is_file():
        observation = load_document(observation_path)
        if isinstance(observation, dict):
            observation["status"] = "superseded"
            observation_path.write_text(
                yaml.safe_dump(observation, sort_keys=False, allow_unicode=True, width=10000),
                encoding="utf-8",
            )
            derived = derive_worldstate(observation, scene_id, root=root)
            worldstate_path(scene_id, root=root).write_text(
                yaml.safe_dump(derived, sort_keys=False, allow_unicode=True, width=10000),
                encoding="utf-8",
            )
    scene, scene_path = read_scene(scene_id, root=root)
    scene["status"] = "superseded"
    scene_path.write_text(yaml.safe_dump(scene, sort_keys=False, allow_unicode=True, width=10000), encoding="utf-8")
    book_id = scene_id.rsplit("/scenes/", 1)[0]
    slug = scene_id.rsplit("/", 1)[-1]
    archive_approval(prose_approval_id(scene_id), root=root)
    archive_approval(observation_approval_id(scene_id), root=root)
    for approval_id in (prose_approval_id(scene_id), observation_approval_id(scene_id)):
        path = root / f"{approval_id}.yaml"
        if path.is_file():
            loaded = load_document(path)
            if isinstance(loaded, dict):
                loaded["notes"] = (
                    str(loaded.get("notes") or "")
                    + " Superseded; historical approval preserved separately."
                ).strip()
                path.write_text(
                    yaml.safe_dump(loaded, sort_keys=False, allow_unicode=True, width=10000),
                    encoding="utf-8",
                )


def _restore_snapshots(snapshots: list[dict], scene_ids: list[str], *, root: Path) -> None:
    for snapshot, scene_id in zip(snapshots, scene_ids):
        revision_dir = root / snapshot["path"]
        scene_dir = read_scene(scene_id, root=root)[1].parent
        mapping = {
            "scene.yaml": scene_dir / "scene.yaml",
            "beats.yaml": scene_dir / "beats.yaml",
            "heatmap.yaml": scene_dir / "heatmap.yaml",
            "prose.md": canonical_prose_path(scene_dir),
            "observation.yaml": scene_dir / "observation.yaml",
            "worldstate.yaml": scene_dir / "worldstate.yaml",
            "selection.yaml": scene_dir / "context" / "selection.yaml",
        }
        book_id = scene_id.rsplit("/scenes/", 1)[0]
        slug = scene_id.rsplit("/", 1)[-1]
        mapping[f"{slug}-prose.yaml"] = root / book_id / "approvals" / f"{slug}-prose.yaml"
        mapping[f"{slug}-observation.yaml"] = root / book_id / "approvals" / f"{slug}-observation.yaml"
        for name, destination in mapping.items():
            source = revision_dir / name
            if source.is_file():
                destination.parent.mkdir(parents=True, exist_ok=True)
                destination.write_text(source.read_text(encoding="utf-8"), encoding="utf-8")


def _scene_group(
    *,
    scene: str | None,
    start: str | None,
    end: str | None,
    root: Path,
) -> list[str]:
    if scene and (start or end):
        raise SupersedeError("name either one scene or a from/to group")
    if scene:
        read_scene(scene, root=root)
        return [scene]
    if not start or not end:
        raise SupersedeError("group supersession requires --from and --to")
    start_scene, start_path = read_scene(start, root=root)
    end_scene, end_path = read_scene(end, root=root)
    if start_scene.get("work") != end_scene.get("work"):
        raise SupersedeError("group scenes must belong to the same book")
    scenes_dir = start_path.parent.parent
    ordered = []
    for scene_dir in scenes_dir.iterdir():
        if not is_scene_directory(scene_dir):
            continue
        scene_id = f"{start.rsplit('/', 1)[0]}/{scene_dir.name}"
        loaded, _path = read_scene(scene_id, root=root)
        order = loaded.get("order")
        if not isinstance(order, int):
            digits = "".join(char for char in scene_dir.name if char.isdigit())
            order = int(digits) if digits else None
        ordered.append((order if isinstance(order, int) else 10**9, scene_id))
    ordered.sort()
    ids = [item[1] for item in ordered]
    if start not in ids or end not in ids:
        raise SupersedeError("group endpoints were not found")
    left = ids.index(start)
    right = ids.index(end)
    if left > right:
        raise SupersedeError("group --from must not follow --to")
    return ids[left : right + 1]


def _later_scenes(scene_ids: list[str], *, root: Path) -> list[str]:
    last = scene_ids[-1]
    _scene, scene_path = read_scene(last, root=root)
    scenes_dir = scene_path.parent.parent
    book_prefix = last.rsplit("/", 1)[0]
    targeted = set(scene_ids)
    found = []
    last_order = _order(last, root)
    for scene_dir in scenes_dir.iterdir():
        if not is_scene_directory(scene_dir):
            continue
        scene_id = f"{book_prefix}/{scene_dir.name}"
        if scene_id in targeted:
            continue
        if _order(scene_id, root) > last_order:
            found.append(scene_id)
    return sorted(found, key=lambda item: _order(item, root))


def _order(scene_id: str, root: Path) -> int:
    scene, _path = read_scene(scene_id, root=root)
    if isinstance(scene.get("order"), int):
        return int(scene["order"])
    digits = "".join(char for char in scene_id.rsplit("/", 1)[-1] if char.isdigit())
    return int(digits) if digits else 10**9


def _book_dir(scene_id: str, root: Path) -> Path:
    return read_scene(scene_id, root=root)[1].parent.parent.parent


def _load_optional(path: Path) -> dict | None:
    if not path.is_file():
        return None
    try:
        loaded = load_document(path)
    except (OSError, ValueError):
        return None
    return loaded if isinstance(loaded, dict) else None
