"""Accept or reject scene-derived enrichment without rewriting foundational canon."""

from __future__ import annotations

from pathlib import Path

import yaml

from ndl.contributions import contribution_id, iter_enrichment_items
from ndl.entities import slugify
from ndl.observe import current_observation_path, derive_worldstate, observation_id, worldstate_path
from ndl.repo import load_document, posix_rel, repo_root
from ndl.resolve import read_scene


class EnrichmentError(Exception):
    """An enrichment item could not be accepted or rejected."""


def decide_enrichment(
    scene_id: str,
    *,
    accept: list[str] | None = None,
    reject: list[str] | None = None,
    reviewer: str,
    root: Path | None = None,
) -> dict:
    root = root or repo_root()
    if not isinstance(reviewer, str) or not reviewer.strip():
        raise EnrichmentError("enrichment decisions require an explicit reviewer")
    path = current_observation_path(scene_id, root=root)
    if not path.is_file():
        raise EnrichmentError(f"{scene_id} has no current observation")
    observation = load_document(path)
    if not isinstance(observation, dict):
        raise EnrichmentError(f"{scene_id}: observation is not a mapping")
    if observation.get("status") in {"rejected", "superseded"}:
        raise EnrichmentError(f"{scene_id}: observation status is {observation.get('status')}")
    wanted_accept = [item for item in accept or [] if item]
    wanted_reject = [item for item in reject or [] if item]
    if not wanted_accept and not wanted_reject:
        raise EnrichmentError("name at least one enrichment item to accept or reject")
    found = {str(item.get("id")): (category, item) for category, item in iter_enrichment_items(observation)}
    missing = [item_id for item_id in wanted_accept + wanted_reject if item_id not in found]
    if missing:
        raise EnrichmentError("unknown enrichment items: " + ", ".join(missing))
    created = []
    for item_id in wanted_accept:
        _category, item = found[item_id]
        item["status"] = "accepted"
        item.setdefault("support", "establish")
        if not item.get("true_in"):
            scene, _path = read_scene(scene_id, root=root)
            item["true_in"] = str(scene.get("temporal_scope") or scene_id)
        if _category == "new_named" or item.get("name"):
            stub = _ensure_identity_stub(scene_id, observation, item, root=root)
            if stub:
                created.append(stub)
                item["identity_id"] = stub["id"]
                item["subject"] = stub["id"]
    for item_id in wanted_reject:
        _category, item = found[item_id]
        item["status"] = "rejected"
    if observation.get("status") == "approved":
        observation["status"] = "draft"
    path.write_text(yaml.safe_dump(observation, sort_keys=False, allow_unicode=True, width=10000), encoding="utf-8")
    derived = derive_worldstate(observation, scene_id, root=root)
    worldstate_path(scene_id, root=root).write_text(
        yaml.safe_dump(derived, sort_keys=False, allow_unicode=True, width=10000),
        encoding="utf-8",
    )
    return {
        "scene_id": scene_id,
        "observation_id": observation_id(scene_id),
        "accepted": wanted_accept,
        "rejected": wanted_reject,
        "created_identities": created,
        "status": observation.get("status"),
        "reviewer": reviewer.strip(),
        "path": posix_rel(path, root),
    }


def _ensure_identity_stub(scene_id: str, observation: dict, item: dict, *, root: Path) -> dict | None:
    name = str(item.get("name") or "").strip()
    if not name:
        return None
    scene, _path = read_scene(scene_id, root=root)
    work = str(scene.get("work") or "")
    world = work.split("/")[1] if work.startswith("domain/") else None
    if not world:
        return None
    slug = slugify(name)
    destination = root / "domain" / world / "world" / "bios" / f"{slug}.md"
    identity = f"domain/{world}/world/bios/{slug}"
    if destination.is_file():
        return {"id": identity, "path": posix_rel(destination, root), "created": False}
    destination.parent.mkdir(parents=True, exist_ok=True)
    body = (
        "---\n"
        f"id: {identity}\n"
        "type: bio\n"
        f"work: {work}\n"
        f"name: {name}\n"
        "kind: character\n"
        "status: draft\n"
        "scene_derived: true\n"
        f"origin_scene: {scene_id}\n"
        f"origin_observation: {observation_id(scene_id)}\n"
        f"origin_contribution: {contribution_id(observation, str(item.get('id')))}\n"
        "---\n\n"
        f"{name} is a scene-derived identity. Persistent facts about this person remain "
        "observation contributions until independently authored.\n"
    )
    destination.write_text(body, encoding="utf-8")
    return {"id": identity, "path": posix_rel(destination, root), "created": True}
