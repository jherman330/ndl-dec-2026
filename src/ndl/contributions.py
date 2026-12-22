"""Project accepted scene-derived contributions from observations.

Observations are the journal. Foundational biographies and world files remain
independently authored. Derived projections are rebuilt from active sources.
"""

from __future__ import annotations

from pathlib import Path

from ndl.approve import observation_approval_id, observation_is_approved, prose_is_approved
from ndl.repo import load_document, posix_rel
from ndl.resolve import is_scene_directory, read_scene, resolve_optional
from ndl.temporal import claim_applicability, scene_documents

ENRICHMENT_LISTS = (
    "undeclared_established",
    "new_named",
    "new_unnamed_candidates",
    "character_information",
    "proposed_canon",
)
ACTIVE_SUPPORT = {"establish", "confirm"}


def observation_id(scene_id: str) -> str:
    return scene_id.replace("/scenes/", "/observations/")


def current_observation_path(scene_id: str, *, root: Path) -> Path:
    _scene, scene_path = read_scene(scene_id, root=root)
    return scene_path.parent / "observation.yaml"


def contribution_id(observation: dict, item_id: str) -> str:
    revision = observation.get("revision") or 1
    return f"{observation.get('id')}@{revision}#{item_id}"


def iter_enrichment_items(observation: dict) -> list[tuple[str, dict]]:
    enrichment = observation.get("enrichment")
    if not isinstance(enrichment, dict):
        return []
    found: list[tuple[str, dict]] = []
    for category in ENRICHMENT_LISTS:
        for item in enrichment.get(category) or []:
            if isinstance(item, dict) and item.get("id"):
                found.append((category, item))
    return found


def active_observations(book_dir: Path, *, root: Path) -> list[tuple[str, dict]]:
    scenes = book_dir / "scenes"
    found: list[tuple[str, dict]] = []
    if not scenes.is_dir():
        return found
    book_id = book_dir.relative_to(root).as_posix()
    for scene_dir in sorted(scenes.iterdir()):
        if not is_scene_directory(scene_dir):
            continue
        scene_id = f"{book_id}/scenes/{scene_dir.name}"
        if not prose_is_approved(scene_id, root=root) or not observation_is_approved(scene_id, root=root):
            continue
        path = current_observation_path(scene_id, root=root)
        if not path.is_file():
            continue
        loaded = load_document(path)
        if isinstance(loaded, dict) and loaded.get("status") == "approved":
            found.append((scene_id, loaded))
    return found


def accepted_contributions(scene_id: str, *, root: Path) -> list[dict]:
    scene, scene_path = read_scene(scene_id, root=root)
    book_dir = scene_path.parent.parent.parent
    scenes = scene_documents(root, str(scene.get("work") or ""))
    current = dict(scene)
    current.setdefault("id", scene_id)
    found: list[dict] = []
    current_order = current.get("order") if isinstance(current.get("order"), int) else None
    for source_scene, observation in active_observations(book_dir, root=root):
        if source_scene == scene_id:
            continue
        source_doc = scenes.get(source_scene) or {}
        source_order = source_doc.get("order") if isinstance(source_doc.get("order"), int) else None
        if current_order is not None and source_order is not None and source_order > current_order:
            continue
        approval = _approval_provenance(source_scene, root=root)
        for category, item in iter_enrichment_items(observation):
            if item.get("status") != "accepted":
                continue
            support = item.get("support") or "establish"
            if support not in ACTIVE_SUPPORT:
                continue
            claim = {
                "statement": item.get("summary"),
                "true_in": item.get("true_in") or source_doc.get("temporal_scope") or source_scene,
            }
            applicability = claim_applicability(claim, current, scenes)
            found.append(
                {
                    "id": contribution_id(observation, str(item["id"])),
                    "item_id": item.get("id"),
                    "category": category,
                    "scene_id": source_scene,
                    "observation_id": observation_id(source_scene),
                    "observation_revision": observation.get("revision") or 1,
                    "prose_hash": observation.get("prose_hash"),
                    "approval": approval,
                    "subject": item.get("subject") or item.get("identity_id"),
                    "summary": item.get("summary"),
                    "support": support,
                    "depends_on": list(item.get("depends_on") or []),
                    "claim_id": item.get("claim_id") or item.get("id"),
                    "true_in": claim["true_in"],
                    "temporal": applicability,
                    "identity_id": item.get("identity_id"),
                    "evidence": item.get("evidence") or [],
                }
            )
    return _supported(found)


def _approval_provenance(scene_id: str, *, root: Path) -> dict | None:
    path = resolve_optional(observation_approval_id(scene_id), root=root)
    if path is None or not path.is_file():
        return None
    try:
        loaded = load_document(path)
    except (OSError, ValueError):
        return None
    if not isinstance(loaded, dict):
        return None
    return {
        "id": loaded.get("id"),
        "reviewer": loaded.get("reviewer"),
        "decided_at": loaded.get("decided_at"),
        "decision": loaded.get("decision"),
        "hashes": loaded.get("hashes") or {},
    }


def contribution_sections(scene_id: str, *, root: Path) -> list[dict]:
    sections = []
    for item in accepted_contributions(scene_id, root=root):
        if item.get("temporal") != "opening":
            continue
        sections.append(
            {
                "source_id": item["observation_id"],
                "section_id": f"contribution-{item['item_id']}",
                "kind": "contribution",
                "title": str(item.get("summary") or item["item_id"]),
                "text": str(item.get("summary") or ""),
                "path": posix_rel(current_observation_path(item["scene_id"], root=root), root),
                "temporal": "opening",
                "true_in": item.get("true_in"),
                "support": item.get("support"),
                "contribution_id": item.get("id"),
            }
        )
    return sections


def orphaned_identities(
    book_dir: Path,
    *,
    root: Path,
    ignore_scenes: set[str] | None = None,
) -> list[dict]:
    world_name = book_dir.parent.name
    bios = root / "domain" / world_name / "world" / "bios"
    if not bios.exists():
        return []
    ignored = ignore_scenes or set()
    active_ids = set()
    active_subjects = set()
    for scene_id, observation in active_observations(book_dir, root=root):
        if scene_id in ignored:
            continue
        for _category, item in iter_enrichment_items(observation):
            if item.get("status") != "accepted":
                continue
            if (item.get("support") or "establish") not in ACTIVE_SUPPORT:
                continue
            active_ids.add(contribution_id(observation, str(item["id"])))
            if item.get("identity_id"):
                active_subjects.add(str(item["identity_id"]))
            if item.get("subject"):
                active_subjects.add(str(item["subject"]))
    found = []
    for path in sorted(bios.rglob("*")):
        if path.suffix.lower() not in {".md", ".yaml", ".yml"} or not path.is_file():
            continue
        try:
            loaded = load_document(path)
        except (OSError, ValueError):
            continue
        if not isinstance(loaded, dict) or not loaded.get("scene_derived"):
            continue
        identity = str(loaded.get("id") or "")
        origin = str(loaded.get("origin_contribution") or "")
        if identity in active_subjects or origin in active_ids:
            continue
        found.append(
            {
                "id": identity,
                "path": posix_rel(path, root),
                "origin_scene": loaded.get("origin_scene"),
                "origin_observation": loaded.get("origin_observation"),
                "origin_contribution": origin,
                "status": "potentially_orphaned",
            }
        )
    return found


def _supported(items: list[dict]) -> list[dict]:
    # Establish and confirm are independent support. Repeat is excluded earlier.
    # Confirmation does not require the originating contribution to remain active.
    return [item for item in items if item.get("support") in ACTIVE_SUPPORT]
