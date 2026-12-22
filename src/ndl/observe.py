"""Narrative Observer brief assembly, validation, and persistence.

The observer model interprets prose. This module supplies deterministic inputs,
checks evidence and identities, and stores draft observation artifacts.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

from ndl.entities import resolve_scene_cast, resolve_scene_dependencies
from ndl.inventory import LATER_MARKERS, build_inventory
from ndl.repo import load_document, load_yaml, posix_rel, repo_root
from ndl.resolve import prose_hash, prose_path, read_prose, read_scene, resolve
from ndl.worldstate import canonical_subject, resolve_state, scene_prose_hash

APPROVED = "approved"
ACTIVE_DRAFT = {"proposed", "draft", "reviewed"}


class ObservationError(Exception):
    """An observation record is missing, invalid, or stale."""


def observation_id(scene_id: str) -> str:
    return scene_id.replace("/scenes/", "/observations/")


def current_observation_path(scene_id: str, *, root: Path) -> Path:
    scene_path = resolve(scene_id, root=root)
    if scene_path.name != "scene.yaml":
        raise ObservationError("Narrative observation currently uses scene directories.")
    return scene_path.parent / "observation.yaml"


def history_dir(scene_id: str, *, root: Path) -> Path:
    return current_observation_path(scene_id, root=root).parent / "observations" / "history"


def worldstate_path(scene_id: str, *, root: Path) -> Path:
    return current_observation_path(scene_id, root=root).parent / "worldstate.yaml"


def assemble_observe_brief(
    scene_id: str,
    *,
    root: Path | None = None,
    include_draft: bool = False,
) -> dict:
    root = root or repo_root()
    scene, _path = read_scene(scene_id, root=root)
    prose = read_prose(scene_id, root=root)
    if not prose:
        raise ObservationError(f"{scene_id} has no prose to observe")
    current_hash = prose_hash(prose)
    work = str(scene.get("work") or "")
    scope = scene.get("temporal_scope") if isinstance(scene.get("temporal_scope"), str) else None
    prior = resolve_state(
        scene_id,
        when="before",
        root=root,
        authoritative_only=not include_draft,
    )
    inventory = build_inventory(scene_id, root=root)
    dependencies = resolve_scene_dependencies(scene_id, scene, root=root)
    cast = resolve_scene_cast(scene_id, scene, root=root)
    knowledge = _observer_knowledge(inventory)
    brief = {
        "role": "narrative-observer",
        "scene_id": scene_id,
        "work": work,
        "temporal_scope": scope,
        "prose_ref": posix_rel(prose_path(scene_id, root=root), root),
        "prose_hash": current_hash,
        "prose": prose,
        "prior_state": {
            "authoritative": bool(prior.get("authoritative")),
            "initial_baseline": prior.get("initial_baseline"),
            "complete": bool(prior.get("complete")),
            "include_draft": include_draft,
            "as_of": prior.get("as_of"),
            "entries": prior.get("entries") or [],
            "ended": prior.get("ended") or [],
            "gaps": prior.get("gaps") or [],
            "conflicts": prior.get("conflicts") or [],
            "limitations": prior.get("limitations") or [],
        },
        "state_identities": _state_identity_keys(prior),
        "entities": _entity_identities(dependencies),
        "cast": {
            "declared": cast.get("declared"),
            "resolved": cast.get("resolved"),
            "note": (
                "The declared cast is an expectation of who appears or materially affects the scene. "
                "It is not an allowlist. Compare the page with this expectation and propose enrichment; "
                "do not treat an undeclared incidental person as an error."
            ),
        },
        "knowledge": knowledge,
        "uncertainties": _initial_uncertainties(scene_id, root),
        "specifications": {
            "literary_intent": scene.get("literary_intent"),
            "reader_withhold": scene.get("reader_withhold") or scene.get("withhold") or [],
            "note": (
                "Specifications may help recognize conflicts or withheld truths. "
                "They are not evidence. Do not translate prescribed beats into observations."
            ),
        },
        "limitations": [
            "Actual prose is the primary evidence for observations.",
            "Draft prior state is not authoritative continuity.",
            "Do not expose or rely on unrelated future narrative developments.",
            "Do not treat two objects as distinct unless the prose distinguishes them.",
            "An unidentified person does not make an established relationship uncertain.",
            "An action by an unnamed person is an event, not knowledge of that person's identity.",
            "Local familiarity belongs to the speakers on the page and is not a general standing rule.",
            "Evidence existence does not prove that a semantic interpretation is correct.",
        ],
    }
    if include_draft:
        brief["limitations"].append(
            "Draft-state inspection was explicitly requested. Do not treat draft prior state as authoritative."
        )
    if not prior.get("authoritative"):
        brief["limitations"].append(
            "Prior resolved state is not authoritative. Label observations accordingly."
        )
    return brief


def render_observe_brief(brief: dict) -> str:
    return yaml.safe_dump(brief, sort_keys=False, allow_unicode=True, width=10000)


def store_observation(
    scene_id: str,
    observation: dict,
    *,
    root: Path | None = None,
    include_draft: bool = False,
) -> dict:
    root = root or repo_root()
    brief = assemble_observe_brief(scene_id, root=root, include_draft=include_draft)
    record = dict(observation)
    scene, _path = read_scene(scene_id, root=root)
    record["scene_id"] = scene_id
    record["work"] = scene.get("work")
    record["type"] = "narrative-observation"
    record["status"] = "draft"
    record["freshness"] = "current"
    record["scope"] = brief.get("temporal_scope")
    record["prose_ref"] = brief.get("prose_ref")
    record["prose_hash"] = brief.get("prose_hash")
    record["prior_state"] = {
        "authoritative": brief["prior_state"]["authoritative"],
        "initial_baseline": brief["prior_state"]["initial_baseline"],
        "complete": brief["prior_state"]["complete"],
        "include_draft": include_draft,
        "as_of": brief["prior_state"]["as_of"],
    }
    destination = current_observation_path(scene_id, root=root)
    record["id"] = observation_id(scene_id)
    history = history_dir(scene_id, root=root)
    prior_revision = 0
    if destination.is_file():
        try:
            current = load_document(destination)
        except (OSError, ValueError):
            current = None
        if isinstance(current, dict) and isinstance(current.get("revision"), int):
            prior_revision = int(current["revision"])
    archived = len(list(history.glob("*-observation.yaml"))) if history.is_dir() else 0
    record["revision"] = max(prior_revision, archived) + 1
    errors = validate_observation(record, scene_id, root=root, include_draft=include_draft)
    if errors:
        raise ObservationError("; ".join(errors))
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.is_file():
        _archive_current(scene_id, destination, root=root)
    destination.write_text(
        yaml.safe_dump(record, sort_keys=False, allow_unicode=True, width=10000),
        encoding="utf-8",
    )
    derived = derive_worldstate(record, scene_id, root=root)
    worldstate_destination = worldstate_path(scene_id, root=root)
    worldstate_destination.write_text(
        yaml.safe_dump(derived, sort_keys=False, allow_unicode=True, width=10000),
        encoding="utf-8",
    )
    return {
        "path": posix_rel(destination, root),
        "worldstate_path": posix_rel(worldstate_destination, root),
        "prose_hash": record["prose_hash"],
        "status": record["status"],
    }


def validate_observation(
    record: dict,
    scene_id: str,
    *,
    root: Path,
    include_draft: bool = False,
    require_current_hash: bool = True,
    allow_approved: bool = False,
) -> list[str]:
    errors: list[str] = []
    schema = _schema(root)
    for error in sorted(Draft202012Validator(schema).iter_errors(record), key=lambda item: list(item.path)):
        location = "/".join(str(part) for part in error.path) or "(root)"
        errors.append(f"{location}: {error.message}")
    scene, _path = read_scene(scene_id, root=root)
    prose = read_prose(scene_id, root=root)
    current_hash = prose_hash(prose) if prose else None
    if record.get("scene_id") != scene_id:
        errors.append(f"scene_id {record.get('scene_id')} does not match {scene_id}")
    if record.get("work") and scene.get("work") and record.get("work") != scene.get("work"):
        errors.append("observation work does not match scene work")
    scope = scene.get("temporal_scope")
    if isinstance(scope, str) and record.get("scope") and record.get("scope") != scope:
        errors.append(f"observation scope {record.get('scope')} does not match scene temporal_scope {scope}")
    if require_current_hash and current_hash and record.get("prose_hash") != current_hash:
        errors.append("observation prose_hash does not match the current prose")
    if record.get("status") == APPROVED and not allow_approved:
        errors.append("observation store does not approve observations")
    work = str(scene.get("work") or "")
    prior = resolve_state(
        scene_id,
        when="before",
        root=root,
        authoritative_only=not include_draft,
    )
    prior_identities = {
        (item.get("subject"), item.get("dimension"), item.get("key"))
        for item in (prior.get("entries") or []) + (prior.get("ended") or [])
    }
    seen_changes: set[tuple[str, str, str]] = set()
    seen_ids: set[str] = set()
    for index, change in enumerate(record.get("worldstate_changes") or []):
        if not isinstance(change, dict):
            continue
        change_id = str(change.get("id") or "")
        if change_id in seen_ids:
            errors.append(f"worldstate_changes/{index}: duplicate change id {change_id}")
        seen_ids.add(change_id)
        subject = str(change.get("subject") or "")
        canonical, error = canonical_subject(subject, work=work, root=root)
        if error:
            errors.append(f"worldstate_changes/{index}: {error}")
            canonical = subject
        identity = (canonical, str(change.get("dimension") or ""), str(change.get("key") or ""))
        if identity in seen_changes:
            errors.append(f"worldstate_changes/{index}: duplicate state identity {identity}")
        seen_changes.add(identity)
        if change.get("stance") != "fact" and change.get("effect") in {"establish", "change", "end"}:
            # Representable, but factual resolution will exclude non-facts.
            pass
        before = change.get("before")
        if isinstance(before, str) and identity in prior_identities:
            prior_fact = _prior_fact(prior, identity)
            if prior_fact and before.strip() != prior_fact.strip():
                errors.append(
                    f"worldstate_changes/{index}: before does not match resolved prior state for {identity}"
                )
        if identity in prior_identities and change.get("reused_identity") is False:
            errors.append(
                f"worldstate_changes/{index}: existing identity {identity} should be reused"
            )
        if isinstance(before, str):
            matching = _identity_for_before(prior, canonical, str(change.get("dimension") or ""), before)
            if matching and matching != identity:
                errors.append(
                    f"worldstate_changes/{index}: reuse existing identity {matching} instead of inventing {identity}"
                )
        errors.extend(_evidence_errors(change.get("evidence"), prose, f"worldstate_changes/{index}"))
        support = change.get("support")
        if support is not None and support not in {"establish", "confirm", "repeat"}:
            errors.append(f"worldstate_changes/{index}: support must be establish, confirm, or repeat")
        if support == "confirm" and not (change.get("depends_on") or change.get("claim_id")):
            errors.append(
                f"worldstate_changes/{index}: confirm requires claim_id or depends_on for independent support"
            )
        if support == "repeat" and not change.get("depends_on"):
            errors.append(f"worldstate_changes/{index}: repeat requires depends_on")
    for category in (
        "events",
        "immediate_continuity",
        "new_facts",
        "character_knowledge",
        "reader_revelations",
        "unresolved",
        "conflicts",
    ):
        for index, item in enumerate(record.get(category) or []):
            if isinstance(item, dict):
                errors.extend(_evidence_errors(item.get("evidence"), prose, f"{category}/{index}"))
                character = item.get("character")
                if isinstance(character, str):
                    _canonical, error = canonical_subject(character, work=work, root=root)
                    if error:
                        errors.append(f"{category}/{index}: {error}")
    enrichment = record.get("enrichment")
    if isinstance(enrichment, dict):
        seen_enrichment: set[str] = set()
        for category in (
            "undeclared_established",
            "new_named",
            "new_unnamed_candidates",
            "character_information",
            "proposed_canon",
        ):
            for index, item in enumerate(enrichment.get(category) or []):
                if not isinstance(item, dict):
                    continue
                item_id = str(item.get("id") or "")
                if item_id in seen_enrichment:
                    errors.append(f"enrichment/{category}/{index}: duplicate contribution id {item_id}")
                seen_enrichment.add(item_id)
                errors.extend(_evidence_errors(item.get("evidence"), prose, f"enrichment/{category}/{index}"))
                support = item.get("support")
                if support == "confirm" and not (item.get("depends_on") or item.get("claim_id")):
                    errors.append(
                        f"enrichment/{category}/{index}: confirm requires claim_id or depends_on"
                    )
                if support == "repeat" and not item.get("depends_on"):
                    errors.append(f"enrichment/{category}/{index}: repeat requires depends_on")
    for index, item in enumerate(record.get("reconciliations") or []):
        if not isinstance(item, dict):
            continue
        subject = str(item.get("subject") or "")
        canonical, error = canonical_subject(subject, work=work, root=root)
        if error:
            errors.append(f"reconciliations/{index}: {error}")
            canonical = subject
        identity = (canonical, str(item.get("dimension") or ""), str(item.get("key") or ""))
        if identity not in prior_identities:
            errors.append(
                f"reconciliations/{index}: {identity} is not an existing prior-state identity"
            )
    return errors


def derive_worldstate(record: dict, scene_id: str, *, root: Path) -> dict:
    scene, _path = read_scene(scene_id, root=root)
    slug = scene_id.rsplit("/", 1)[-1]
    book_id = scene_id.rsplit("/scenes/", 1)[0]
    changes = []
    for change in record.get("worldstate_changes") or []:
        if not isinstance(change, dict):
            continue
        derived = {
            key: change[key]
            for key in (
                "id",
                "subject",
                "dimension",
                "key",
                "before",
                "fact",
                "presence",
                "effect",
                "duration",
                "event",
                "status",
                "confidence",
                "stance",
                "sources",
                "support",
                "depends_on",
                "claim_id",
                "true_in",
            )
            if key in change
        }
        change_status = change.get("status")
        if change_status in {"rejected", "superseded"}:
            derived["status"] = change_status
        else:
            derived["status"] = record.get("status") or change_status or "draft"
        changes.append(derived)
    observation_status = record.get("status") if record.get("status") in {
        "proposed",
        "draft",
        "reviewed",
        "approved",
        "rejected",
        "superseded",
    } else "draft"
    return {
        "id": f"{book_id}/worldstate/{slug}",
        "type": "world-state",
        "work": scene.get("work"),
        "kind": "scene",
        "after": scene_id,
        "scope": record.get("scope"),
        "prose_hash": record.get("prose_hash"),
        "status": observation_status,
        "notes": (
            "Derived from the current narrative observation. "
            "Do not edit this file independently of that observation."
        ),
        "changes": changes,
    }


def observation_status(scene_id: str, *, root: Path | None = None) -> dict:
    root = root or repo_root()
    path = current_observation_path(scene_id, root=root)
    current_hash = scene_prose_hash(scene_id, root=root)
    if not path.is_file():
        return {
            "status": "missing",
            "fresh": False,
            "path": None,
            "prose_hash": current_hash,
            "limitations": ["No current narrative observation was found."],
        }
    loaded = load_document(path)
    if not isinstance(loaded, dict):
        return {
            "status": "invalid",
            "fresh": False,
            "path": posix_rel(path, root),
            "prose_hash": current_hash,
            "limitations": ["The current observation record is not a mapping."],
        }
    stale = bool(current_hash and loaded.get("prose_hash") != current_hash)
    return {
        "status": "stale" if stale else loaded.get("status"),
        "fresh": not stale,
        "path": posix_rel(path, root),
        "prose_hash": current_hash,
        "recorded_hash": loaded.get("prose_hash"),
        "limitations": (
            ["The stored observation is stale because the prose hash changed."] if stale else []
        ),
    }


def excerpt_exists(excerpt: str, prose: str) -> bool:
    needle = excerpt.replace("\r\n", "\n").replace("\r", "\n").strip()
    haystack = prose.replace("\r\n", "\n").replace("\r", "\n")
    return bool(needle) and needle in haystack


def _observer_knowledge(inventory: dict) -> list[dict]:
    required = set(inventory.get("required_sources") or [])
    matched_sections = _matched_dependency_sections(inventory)
    found: list[dict] = []
    for section in inventory.get("sections") or []:
        source_id = str(section.get("source_id") or "")
        section_id = str(section.get("section_id") or "")
        kind = section.get("kind")
        if kind in {"spine", "preceding"}:
            continue
        text = str(section.get("text") or "")
        blob = text.lower()
        if any(marker in blob for marker in LATER_MARKERS) and "beginning of book one" not in blob:
            continue
        if section.get("temporal") == "mixed":
            continue
        include = False
        if kind == "question":
            include = True
        elif kind in {"continuity", "condition"}:
            include = True
        elif source_id in required and kind == "character":
            include = True
        elif (source_id, section_id) in matched_sections:
            include = True
        elif source_id in required and _title_matches_dependency(str(section.get("title") or ""), inventory):
            include = True
        if include:
            found.append(
                {
                    "source_id": source_id,
                    "section_id": section.get("section_id"),
                    "kind": kind,
                    "title": section.get("title"),
                    "text": text,
                }
            )
    return found


def _title_matches_dependency(title: str, inventory: dict) -> bool:
    blob = title.lower()
    resolved = (inventory.get("dependencies") or {}).get("resolved") or {}
    names: list[str] = []
    for kind in ("characters", "locations", "factions", "entities"):
        for item in resolved.get(kind) or []:
            for key in ("name", "identifier"):
                value = item.get(key)
                if isinstance(value, str) and len(value.strip()) >= 4:
                    names.append(value.strip().lower().replace("-", " "))
    return any(re.search(rf"\b{re.escape(name)}\b", blob) for name in names)


def _matched_dependency_sections(inventory: dict) -> set[tuple[str, str]]:
    matched: set[tuple[str, str]] = set()
    resolved = (inventory.get("dependencies") or {}).get("resolved") or {}
    for kind in ("locations", "factions", "entities", "artifacts"):
        for item in resolved.get(kind) or []:
            source_id = item.get("source_id")
            section_id = item.get("section_id")
            if source_id and section_id:
                matched.add((str(source_id), str(section_id)))
    return matched


def _state_identity_keys(prior: dict) -> list[dict]:
    identities = []
    for item in (prior.get("entries") or []) + (prior.get("ended") or []):
        identities.append(
            {
                "subject": item.get("subject"),
                "dimension": item.get("dimension"),
                "key": item.get("key"),
            }
        )
    return identities


def _entity_identities(dependencies: dict) -> list[dict]:
    found = []
    resolved = dependencies.get("resolved") or {}
    for kind, items in resolved.items():
        for item in items or []:
            found.append(
                {
                    "kind": kind,
                    "identifier": item.get("identifier"),
                    "status": item.get("status"),
                    "target": item.get("target"),
                    "name": item.get("name"),
                }
            )
    return found


def _initial_uncertainties(scene_id: str, root: Path) -> list[str]:
    parts = scene_id.split("/")
    if len(parts) < 4:
        return []
    path = root / parts[0] / parts[1] / parts[2] / "worldstate" / "initial.yaml"
    if not path.is_file():
        return []
    loaded = load_document(path)
    if isinstance(loaded, dict):
        return [str(item) for item in loaded.get("uncertainties") or []]
    return []


def _identity_for_before(
    prior: dict,
    subject: str | None,
    dimension: str,
    before: str,
) -> tuple[str | None, str, str] | None:
    for item in (prior.get("entries") or []) + (prior.get("ended") or []):
        if (
            item.get("subject") == subject
            and item.get("dimension") == dimension
            and str(item.get("fact") or "").strip() == before.strip()
        ):
            return (item.get("subject"), str(item.get("dimension")), str(item.get("key")))
    return None


def _prior_fact(prior: dict, identity: tuple[str | None, str, str]) -> str | None:
    for item in (prior.get("entries") or []) + (prior.get("ended") or []):
        if (
            item.get("subject") == identity[0]
            and item.get("dimension") == identity[1]
            and item.get("key") == identity[2]
        ):
            fact = item.get("fact")
            return str(fact) if fact is not None else None
    return None


def _evidence_errors(evidence: object, prose: str, label: str) -> list[str]:
    errors = []
    if not isinstance(evidence, list) or not evidence:
        errors.append(f"{label}: evidence is required")
        return errors
    for index, item in enumerate(evidence):
        if not isinstance(item, dict):
            continue
        excerpt = item.get("excerpt")
        if not isinstance(excerpt, str) or not excerpt_exists(excerpt, prose):
            errors.append(f"{label}/evidence/{index}: excerpt was not found in the current prose")
    return errors


def _archive_current(scene_id: str, current: Path, *, root: Path) -> None:
    loaded = load_yaml(current)
    if not isinstance(loaded, dict):
        loaded = {"raw": current.read_text(encoding="utf-8")}
    folder = history_dir(scene_id, root=root)
    folder.mkdir(parents=True, exist_ok=True)
    existing = sorted(folder.glob("*-observation.yaml"))
    number = len(existing) + 1
    destination = folder / f"{number:03d}-observation.yaml"
    loaded["freshness"] = "historical"
    loaded["status"] = "superseded"
    book_id = scene_id.rsplit("/scenes/", 1)[0]
    loaded["id"] = f"{book_id}/observations/history/{scene_id.rsplit('/', 1)[-1]}-{number:03d}"
    destination.write_text(
        yaml.safe_dump(loaded, sort_keys=False, allow_unicode=True, width=10000),
        encoding="utf-8",
    )


def _schema(root: Path) -> dict:
    candidates = [
        root / "schemas" / "narrative-observation.schema.json",
        Path(__file__).resolve().parents[2] / "schemas" / "narrative-observation.schema.json",
    ]
    for path in candidates:
        if path.is_file():
            return json.loads(path.read_text(encoding="utf-8"))
    raise ObservationError("narrative-observation schema was not found")
