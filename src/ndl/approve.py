"""Explicit author approval for prose, observations, and initial worldstate.

Approving prose does not approve extracted consequences. Derived scene
worldstate follows its source observation and cannot be approved independently.
"""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import yaml

from ndl.history import archive_approval
from ndl.repo import load_document, posix_rel, repo_root
from ndl.resolve import prose_hash, read_prose, read_scene, resolve, resolve_optional
from ndl.worldstate import scene_prose_hash

APPROVED = "approved"
REJECTED = "rejected"
ACTIVE_DRAFT = {"proposed", "draft", "reviewed"}


class ApprovalError(Exception):
    """An approval or rejection could not be recorded."""


def approve(
    identifier: str,
    *,
    reviewer: str,
    notes: str | None = None,
    root: Path | None = None,
) -> dict:
    return _decide(identifier, decision=APPROVED, reviewer=reviewer, notes=notes, root=root)


def reject(
    identifier: str,
    *,
    reviewer: str,
    notes: str | None = None,
    root: Path | None = None,
) -> dict:
    return _decide(identifier, decision=REJECTED, reviewer=reviewer, notes=notes, root=root)


def prose_approval_id(scene_id: str) -> str:
    book_id = scene_id.rsplit("/scenes/", 1)[0]
    slug = scene_id.rsplit("/", 1)[-1]
    return f"{book_id}/approvals/{slug}-prose"


def observation_approval_id(scene_id: str) -> str:
    book_id = scene_id.rsplit("/scenes/", 1)[0]
    slug = scene_id.rsplit("/", 1)[-1]
    return f"{book_id}/approvals/{slug}-observation"


def initial_approval_id(book_id: str) -> str:
    return f"{book_id}/approvals/initial-worldstate"


def prose_is_approved(scene_id: str, *, root: Path) -> bool:
    current = scene_prose_hash(scene_id, root=root)
    record = _load_approval(prose_approval_id(scene_id), root=root)
    if not current or not record or record.get("decision") != APPROVED:
        return False
    return (record.get("hashes") or {}).get("prose") == current


def observation_is_approved(scene_id: str, *, root: Path) -> bool:
    observation = _load_observation(scene_id, root=root)
    if not observation or observation.get("status") != APPROVED:
        return False
    current = scene_prose_hash(scene_id, root=root)
    if not current or observation.get("prose_hash") != current:
        return False
    if not prose_is_approved(scene_id, root=root):
        return False
    record = _load_approval(observation_approval_id(scene_id), root=root)
    if not record or record.get("decision") != APPROVED:
        return False
    hashes = record.get("hashes") or {}
    return hashes.get("prose") == current and hashes.get("observation") == observation_content_hash(observation)


def initial_is_approved(book_id: str, *, root: Path) -> bool:
    path = root / book_id / "worldstate" / "initial.yaml"
    if not path.is_file():
        return False
    loaded = load_document(path)
    if not isinstance(loaded, dict) or loaded.get("status") != APPROVED:
        return False
    record = _load_approval(initial_approval_id(book_id), root=root)
    if not record or record.get("decision") != APPROVED:
        return False
    return (record.get("hashes") or {}).get("worldstate") == file_content_hash(path)


def observation_content_hash(record: dict) -> str:
    payload = {
        key: value
        for key, value in record.items()
        if key not in {"status", "freshness"}
    }
    encoded = json.dumps(payload, sort_keys=True, ensure_ascii=False, default=str)
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def file_content_hash(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _decide(
    identifier: str,
    *,
    decision: str,
    reviewer: str,
    notes: str | None,
    root: Path | None,
) -> dict:
    root = root or repo_root()
    if not isinstance(reviewer, str) or not reviewer.strip():
        raise ApprovalError("approval requires an explicit reviewer")
    kind, target = _classify(identifier, root=root)
    if kind == "derived-worldstate":
        raise ApprovalError(
            "derived scene worldstate cannot be approved or rejected independently of its source observation"
        )
    if kind == "prose":
        return _decide_prose(target, decision=decision, reviewer=reviewer, notes=notes, root=root)
    if kind == "observation":
        return _decide_observation(target, decision=decision, reviewer=reviewer, notes=notes, root=root)
    if kind == "initial":
        return _decide_initial(target, decision=decision, reviewer=reviewer, notes=notes, root=root)
    raise ApprovalError(f"{identifier} is not an approvable continuity artifact")


def _classify(identifier: str, *, root: Path) -> tuple[str, str]:
    path = resolve_optional(identifier, root=root)
    if path is None:
        try:
            scene, scene_path = read_scene(identifier, root=root)
        except Exception as exc:
            raise ApprovalError(f"{identifier} does not resolve") from exc
        if scene_path.name == "scene.yaml":
            return "prose", identifier
        raise ApprovalError(f"{identifier} does not resolve")
    loaded = None
    if path.suffix.lower() in {".yaml", ".yml", ".md"}:
        try:
            loaded = load_document(path)
        except (OSError, ValueError):
            loaded = None
    if isinstance(loaded, dict):
        if loaded.get("type") == "narrative-observation":
            scene_id = loaded.get("scene_id")
            if not isinstance(scene_id, str):
                raise ApprovalError(f"{identifier}: observation has no scene_id")
            return "observation", scene_id
        if loaded.get("type") == "world-state" and loaded.get("kind") == "initial":
            return "initial", str(loaded.get("id") or identifier)
        if loaded.get("type") == "world-state" and loaded.get("kind") == "scene":
            return "derived-worldstate", identifier
        if loaded.get("type") == "scene":
            return "prose", str(loaded.get("id") or identifier)
    if path.name == "scene.yaml":
        return "prose", identifier
    raise ApprovalError(f"{identifier} is not an approvable continuity artifact")


def _decide_prose(
    scene_id: str,
    *,
    decision: str,
    reviewer: str,
    notes: str | None,
    root: Path,
) -> dict:
    scene, _path = read_scene(scene_id, root=root)
    prose = read_prose(scene_id, root=root)
    if not prose:
        raise ApprovalError(f"{scene_id} has no prose to approve")
    current_hash = prose_hash(prose)
    work = str(scene.get("work") or "")
    approval_id = prose_approval_id(scene_id)
    _write_approval(
        approval_id,
        work=work,
        reviewer=reviewer,
        decision=decision,
        artifact_ids=[scene_id],
        hashes={"prose": current_hash},
        notes=notes or f"Prose {decision} for {scene_id}. Scene-card status is unchanged.",
        root=root,
    )
    return {
        "id": approval_id,
        "kind": "prose",
        "decision": decision,
        "scene_id": scene_id,
        "prose_hash": current_hash,
        "path": posix_rel(root / f"{approval_id}.yaml", root),
    }


def _decide_observation(
    scene_id: str,
    *,
    decision: str,
    reviewer: str,
    notes: str | None,
    root: Path,
) -> dict:
    from ndl.observe import current_observation_path, derive_worldstate, observation_id, worldstate_path

    observation_path = current_observation_path(scene_id, root=root)
    if not observation_path.is_file():
        raise ApprovalError(f"{scene_id} has no current observation")
    observation = load_document(observation_path)
    if not isinstance(observation, dict):
        raise ApprovalError(f"{scene_id}: observation is not a mapping")
    current_hash = scene_prose_hash(scene_id, root=root)
    if not current_hash or observation.get("prose_hash") != current_hash:
        raise ApprovalError(f"{scene_id}: observation is stale relative to the current prose")
    if decision == APPROVED and not prose_is_approved(scene_id, root=root):
        raise ApprovalError(
            f"{scene_id}: approve the current prose before approving its extracted consequences"
        )
    observation["status"] = decision
    observation["freshness"] = "current"
    observation_path.write_text(
        yaml.safe_dump(observation, sort_keys=False, allow_unicode=True, width=10000),
        encoding="utf-8",
    )
    derived = derive_worldstate(observation, scene_id, root=root)
    worldstate_destination = worldstate_path(scene_id, root=root)
    worldstate_destination.write_text(
        yaml.safe_dump(derived, sort_keys=False, allow_unicode=True, width=10000),
        encoding="utf-8",
    )
    work = str(observation.get("work") or "")
    approval_id = observation_approval_id(scene_id)
    _write_approval(
        approval_id,
        work=work,
        reviewer=reviewer,
        decision=decision,
        artifact_ids=[observation_id(scene_id), derived["id"]],
        hashes={
            "prose": current_hash,
            "observation": observation_content_hash(observation),
        },
        notes=notes
        or (
            f"Observation {decision} for {scene_id}. "
            "Derived worldstate follows this observation and was not approved independently."
        ),
        root=root,
    )
    return {
        "id": approval_id,
        "kind": "observation",
        "decision": decision,
        "scene_id": scene_id,
        "observation_id": observation_id(scene_id),
        "worldstate_id": derived["id"],
        "prose_hash": current_hash,
        "path": posix_rel(root / f"{approval_id}.yaml", root),
        "worldstate_path": posix_rel(worldstate_destination, root),
    }


def _decide_initial(
    identifier: str,
    *,
    decision: str,
    reviewer: str,
    notes: str | None,
    root: Path,
) -> dict:
    path = resolve(identifier, root=root)
    loaded = load_document(path)
    if not isinstance(loaded, dict) or loaded.get("kind") != "initial":
        raise ApprovalError(f"{identifier} is not initial worldstate")
    loaded["status"] = decision
    path.write_text(
        yaml.safe_dump(loaded, sort_keys=False, allow_unicode=True, width=10000),
        encoding="utf-8",
    )
    book_id = identifier.rsplit("/worldstate/", 1)[0]
    work = str(loaded.get("work") or "")
    approval_id = initial_approval_id(book_id)
    _write_approval(
        approval_id,
        work=work,
        reviewer=reviewer,
        decision=decision,
        artifact_ids=[identifier],
        hashes={"worldstate": file_content_hash(path)},
        notes=notes or f"Initial worldstate {decision}.",
        root=root,
    )
    return {
        "id": approval_id,
        "kind": "initial",
        "decision": decision,
        "worldstate_id": identifier,
        "path": posix_rel(root / f"{approval_id}.yaml", root),
    }


def _write_approval(
    approval_id: str,
    *,
    work: str,
    reviewer: str,
    decision: str,
    artifact_ids: list[str],
    hashes: dict[str, str],
    notes: str,
    root: Path,
) -> None:
    destination = root / f"{approval_id}.yaml"
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.is_file():
        archive_approval(approval_id, root=root)
    record = {
        "id": approval_id,
        "type": "approval",
        "work": work,
        "reviewer": reviewer.strip(),
        "decided_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
        "decision": decision,
        "artifact_ids": artifact_ids,
        "hashes": hashes,
        "notes": notes,
    }
    destination.write_text(
        yaml.safe_dump(record, sort_keys=False, allow_unicode=True, width=10000),
        encoding="utf-8",
    )


def _load_approval(approval_id: str, *, root: Path) -> dict | None:
    path = resolve_optional(approval_id, root=root)
    if path is None:
        candidate = root / f"{approval_id}.yaml"
        path = candidate if candidate.is_file() else None
    if path is None:
        return None
    try:
        loaded = load_document(path)
    except (OSError, ValueError):
        return None
    return loaded if isinstance(loaded, dict) and loaded.get("type") == "approval" else None


def _load_observation(scene_id: str, *, root: Path) -> dict | None:
    from ndl.observe import current_observation_path

    try:
        path = current_observation_path(scene_id, root=root)
    except Exception:
        return None
    if not path.is_file():
        return None
    try:
        loaded = load_document(path)
    except (OSError, ValueError):
        return None
    return loaded if isinstance(loaded, dict) else None
