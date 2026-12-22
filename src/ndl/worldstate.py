"""Narrow worldstate resolution interface.

This refactor does not implement the worldstate lifecycle. It reports whether
worldstate and relationship artifacts exist and what they can currently say
about a scene.
"""

from __future__ import annotations

from pathlib import Path

from ndl.repo import load_document, posix_rel
from ndl.resolve import is_archive


def resolve_worldstate(scene_id: str, *, root: Path) -> dict:
    world = _world_name(scene_id)
    result = {
        "available": False,
        "as_of": None,
        "entries": [],
        "relationships": [],
        "limitations": [],
    }
    if not world:
        result["limitations"].append("Worldstate resolution applies to original-fiction scenes.")
        return result

    worldstate_paths = _worldstate_paths(root, world)
    relationship_paths = _relationship_paths(root, world)
    if not worldstate_paths:
        result["limitations"].append(
            "No worldstate artifacts were found, so current character and world conditions cannot be resolved from worldstate."
        )
        result["limitations"].append(
            "Temporal status of later biography developments cannot be confirmed without worldstate."
        )
    else:
        result["available"] = True
        preceding = _preceding_scene_ids(scene_id, root)
        chosen = None
        for path in worldstate_paths:
            try:
                loaded = load_document(path)
            except (OSError, ValueError):
                continue
            if not isinstance(loaded, dict) or loaded.get("type") != "world-state":
                continue
            after = loaded.get("after")
            if after == scene_id or after in preceding:
                chosen = loaded
                result["as_of"] = after
                for change in loaded.get("changes") or []:
                    if isinstance(change, dict):
                        result["entries"].append(
                            {
                                "source": posix_rel(path, root),
                                "subject": change.get("subject"),
                                "fact": change.get("fact"),
                                "before": change.get("before"),
                                "stance": change.get("stance"),
                            }
                        )
        if chosen is None:
            result["limitations"].append(
                "Worldstate artifacts exist, but none record a state at or before this scene."
            )

    if not relationship_paths:
        result["limitations"].append(
            "No relationship artifacts were found. Interpersonal knowledge currently lives in biographies and world files."
        )
    else:
        for path in relationship_paths:
            try:
                loaded = load_document(path)
            except (OSError, ValueError):
                continue
            if isinstance(loaded, dict) and loaded.get("type") == "relationship":
                result["relationships"].append(
                    {
                        "id": loaded.get("id"),
                        "endpoints": loaded.get("endpoints"),
                        "claim": loaded.get("claim"),
                        "stance": loaded.get("stance"),
                        "source": posix_rel(path, root),
                    }
                )
    return result


def _worldstate_paths(root: Path, world: str) -> list[Path]:
    found: list[Path] = []
    for folder in (
        root / "domain" / world / "worldstate",
        root / "domain" / world / "world" / "worldstate",
        root / "domain" / world / "book1" / "worldstate",
        root / "domain" / world / "book1" / "knowledge" / "journals",
    ):
        if not folder.exists():
            continue
        for path in folder.rglob("*"):
            if path.suffix.lower() in {".yaml", ".yml", ".md"} and path.is_file() and not is_archive(path):
                found.append(path)
    return sorted(found)


def _relationship_paths(root: Path, world: str) -> list[Path]:
    found: list[Path] = []
    for folder in (
        root / "domain" / world / "world" / "relationships",
        root / "domain" / world / "book1" / "knowledge" / "relationships",
        root / "domain" / world / "knowledge" / "relationships",
    ):
        if not folder.exists():
            continue
        for path in folder.rglob("*"):
            if path.suffix.lower() in {".yaml", ".yml", ".md"} and path.is_file() and not is_archive(path):
                found.append(path)
    return sorted(found)


def _preceding_scene_ids(scene_id: str, root: Path) -> set[str]:
    from ndl.resolve import is_scene_directory, resolve

    try:
        scene_path = resolve(scene_id, root=root)
    except Exception:
        return set()
    if scene_path.name != "scene.yaml":
        return set()
    scenes_dir = scene_path.parent.parent
    current_order = _slug_order(scene_path.parent.name)
    if current_order is None:
        return set()
    found: set[str] = set()
    for scene_dir in scenes_dir.iterdir():
        if not is_scene_directory(scene_dir):
            continue
        order = _slug_order(scene_dir.name)
        if order is None or order >= current_order:
            continue
        found.add(f"{scene_id.rsplit('/', 1)[0]}/{scene_dir.name}")
    return found


def _slug_order(slug: str) -> int | None:
    digits = []
    for char in slug:
        if char.isdigit():
            digits.append(char)
        else:
            break
    return int("".join(digits)) if digits else None


def _world_name(scene_id: str) -> str | None:
    parts = scene_id.split("/")
    if len(parts) >= 2 and parts[0] == "domain":
        return parts[1]
    return None
