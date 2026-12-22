"""Store, validate, and freshness-check derived context selection records.

A selection record is derived information, not an authoritative narrative
artifact. Brief assembly uses only a current record whose input hash still
matches the inventory.
"""

from __future__ import annotations

from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

from ndl.inventory import build_inventory, section_lookup
from ndl.repo import load_document, load_yaml, posix_rel, repo_root
from ndl.resolve import read_scene, resolve


class SelectionError(Exception):
    """A selection record is missing, invalid, or stale."""


def current_selection_path(scene_id: str, *, root: Path) -> Path:
    scene_path = resolve(scene_id, root=root)
    if scene_path.name != "scene.yaml":
        raise SelectionError("Context selection currently uses scene directories.")
    return scene_path.parent / "context" / "selection.yaml"


def history_dir(scene_id: str, *, root: Path) -> Path:
    return current_selection_path(scene_id, root=root).parent / "history"


def stored_inventory_includes(scene_id: str, *, root: Path) -> list[str]:
    path = current_selection_path(scene_id, root=root)
    if not path.is_file():
        return []
    loaded = load_document(path)
    if not isinstance(loaded, dict):
        return []
    includes = loaded.get("inventory_includes") or []
    if not isinstance(includes, list):
        return []
    return [str(item) for item in includes if str(item).strip()]


def load_current_selection(scene_id: str, *, root: Path | None = None) -> dict:
    root = root or repo_root()
    path = current_selection_path(scene_id, root=root)
    includes = stored_inventory_includes(scene_id, root=root) if path.is_file() else []
    inventory = build_inventory(scene_id, root=root, include=includes)
    if not path.is_file():
        inventory = build_inventory(scene_id, root=root)
        return {
            "status": "missing",
            "fresh": False,
            "complete": False,
            "record": None,
            "path": None,
            "input_hash": inventory["input_hash"],
            "inventory": inventory,
            "inventory_includes": [],
            "limitations": ["No current context selection record was found."],
        }
    loaded = load_document(path)
    if not isinstance(loaded, dict):
        return {
            "status": "invalid",
            "fresh": False,
            "complete": False,
            "record": None,
            "path": posix_rel(path, root),
            "input_hash": inventory["input_hash"],
            "inventory": inventory,
            "inventory_includes": includes,
            "limitations": ["The current context selection record is not a mapping."],
        }
    errors = validate_selection_record(loaded, inventory, root=root)
    recorded_hash = loaded.get("input_hash")
    requested = [str(item) for item in loaded.get("requested_sources") or [] if str(item).strip()]
    complete = not requested
    fresh = recorded_hash == inventory["input_hash"] and not errors and complete
    limitations = []
    if recorded_hash != inventory["input_hash"]:
        limitations.append(
            "The stored context selection is stale because relevant inputs changed. It was not reused."
        )
    if requested:
        limitations.append(
            "The stored context selection still has unresolved source requests and is not final: "
            + ", ".join(requested)
        )
    limitations.extend(errors)
    status = "current" if fresh else ("incomplete" if requested and recorded_hash == inventory["input_hash"] and not errors else "stale")
    return {
        "status": status,
        "fresh": fresh,
        "complete": complete and not errors,
        "record": loaded if fresh else None,
        "historical_record": None if fresh else loaded,
        "path": posix_rel(path, root),
        "input_hash": inventory["input_hash"],
        "recorded_hash": recorded_hash,
        "inventory": inventory,
        "inventory_includes": includes,
        "requested_sources": requested,
        "limitations": limitations,
        "errors": errors,
    }


def store_selection(scene_id: str, selection: dict, *, root: Path | None = None) -> dict:
    root = root or repo_root()
    includes = [str(item) for item in selection.get("inventory_includes") or [] if str(item).strip()]
    inventory = build_inventory(scene_id, root=root, include=includes)
    scene, _path = read_scene(scene_id, root=root)
    record = dict(selection)
    record["scene_id"] = scene_id
    record["work"] = scene.get("work")
    record["type"] = "context-selection"
    record["status"] = "draft"
    record["freshness"] = "current"
    record["inventory_includes"] = includes
    record.setdefault("requested_sources", [])
    record.setdefault("input_hash", inventory["input_hash"])
    destination = current_selection_path(scene_id, root=root)
    record["id"] = _selection_id(destination, root)
    errors = validate_selection_record(record, inventory, root=root, require_current_hash=True)
    if record.get("requested_sources"):
        errors.append(
            "requested_sources remain unresolved; expand the inventory and repeat selection before storing a final record"
        )
    if errors:
        raise SelectionError("; ".join(errors))
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.is_file():
        _archive_current(scene_id, destination, root=root)
    destination.write_text(
        yaml.safe_dump(record, sort_keys=False, allow_unicode=True, width=10000),
        encoding="utf-8",
    )
    return {
        "path": posix_rel(destination, root),
        "input_hash": record["input_hash"],
        "freshness": "current",
        "inventory_includes": record.get("inventory_includes") or [],
    }


def validate_selection_record(
    record: dict,
    inventory: dict,
    *,
    root: Path,
    require_current_hash: bool = False,
) -> list[str]:
    errors: list[str] = []
    schema = _schema(root)
    for error in sorted(Draft202012Validator(schema).iter_errors(record), key=lambda item: list(item.path)):
        location = "/".join(str(part) for part in error.path) or "(root)"
        errors.append(f"{location}: {error.message}")
    lookup = section_lookup(inventory)
    for index, item in enumerate(record.get("selected") or []):
        if not isinstance(item, dict):
            continue
        key = (str(item.get("source_id")), str(item.get("section_id")))
        if key not in lookup:
            errors.append(f"selected/{index}: {key[0]}#{key[1]} is not in the current inventory")
    for index, item in enumerate(record.get("projection") or []):
        if not isinstance(item, dict):
            continue
        sources = item.get("sources") or []
        if not sources:
            errors.append(f"projection/{index}: projected entries need provenance references")
        for source_index, source in enumerate(sources):
            if not isinstance(source, dict):
                continue
            key = (str(source.get("source_id")), str(source.get("section_id")))
            if key not in lookup:
                errors.append(
                    f"projection/{index}/sources/{source_index}: {key[0]}#{key[1]} is not in the current inventory"
                )
    catalog_ids = {
        str(item.get("source_id"))
        for item in inventory.get("source_catalog") or []
        if isinstance(item, dict) and item.get("source_id")
    }
    inventory_ids = {
        str(section.get("source_id"))
        for section in inventory.get("sections") or []
        if isinstance(section, dict) and section.get("source_id")
    }
    for index, source_id in enumerate(record.get("requested_sources") or []):
        value = str(source_id)
        if value not in catalog_ids and value not in inventory_ids:
            errors.append(f"requested_sources/{index}: {value} is not in the current source catalog")
    required = set(inventory.get("required_sources") or [])
    selected_sources = {
        str(item.get("source_id"))
        for item in record.get("selected") or []
        if isinstance(item, dict)
    }
    missing_required = sorted(required - selected_sources)
    if missing_required:
        errors.append(
            "required dependency sources were not selected: " + ", ".join(missing_required)
        )
    if require_current_hash and record.get("input_hash") != inventory.get("input_hash"):
        errors.append("selection input_hash does not match the current inventory")
    return errors


def render_projection(record: dict) -> list[dict]:
    entries = []
    for item in record.get("projection") or []:
        if not isinstance(item, dict):
            continue
        text = str(item.get("text") or "").strip()
        if not text:
            continue
        entries.append(
            {
                "kind": item.get("kind") or "context",
                "text": text,
                "sources": item.get("sources") or [],
            }
        )
    return entries


def _archive_current(scene_id: str, current: Path, *, root: Path) -> None:
    loaded = load_yaml(current)
    if not isinstance(loaded, dict):
        loaded = {"raw": current.read_text(encoding="utf-8")}
    folder = history_dir(scene_id, root=root)
    folder.mkdir(parents=True, exist_ok=True)
    existing = sorted(folder.glob("*-selection.yaml"))
    number = len(existing) + 1
    destination = folder / f"{number:03d}-selection.yaml"
    loaded["freshness"] = "historical"
    loaded["status"] = "superseded"
    loaded["id"] = _selection_id(destination, root)
    destination.write_text(
        yaml.safe_dump(loaded, sort_keys=False, allow_unicode=True, width=10000),
        encoding="utf-8",
    )


def _selection_id(path: Path, root: Path) -> str:
    return path.resolve().relative_to(root).with_suffix("").as_posix()


def _schema(root: Path) -> dict:
    import json

    candidates = [
        root / "schemas" / "context-selection.schema.json",
        Path(__file__).resolve().parents[2] / "schemas" / "context-selection.schema.json",
    ]
    for path in candidates:
        if path.is_file():
            return json.loads(path.read_text(encoding="utf-8"))
    raise SelectionError("context-selection schema was not found")
