"""Deterministic worldstate resolution.

Persistent fictional knowledge describes the world. Worldstate describes its
condition at a narrative position. Draft Homeland journals are not treated as
approved authoritative continuity.
"""

from __future__ import annotations

from pathlib import Path

import yaml

from ndl.entities import DependencyError, build_entity_index, resolve_dependency
from ndl.repo import load_document, posix_rel
from ndl.resolve import (
    is_archive,
    is_scene_directory,
    prose_hash,
    read_prose,
    read_scene,
    resolve,
)

APPROVED = "approved"
EXCLUDED_FILE_STATUSES = {"rejected", "superseded"}
EXCLUDED_CHANGE_STATUSES = {"rejected", "superseded"}
FACTUAL_STANCE = "fact"
ACTIVE_DRAFT_STATUSES = {"proposed", "draft", "reviewed"}


def resolve_worldstate(scene_id: str, *, root: Path) -> dict:
    """Context-resolver interface. Draft state is not authoritative."""
    world = _world_name(scene_id)
    result = {
        "available": False,
        "as_of": None,
        "scope": None,
        "complete": False,
        "initial_baseline": None,
        "authoritative_conditions": False,
        "knowledge_complete": False,
        "entries": [],
        "relationships": [],
        "limitations": [],
        "gaps": [],
        "conflicts": [],
    }
    if not world:
        result["limitations"].append("Worldstate resolution applies to original-fiction scenes.")
        return result

    resolved = resolve_state(scene_id, when="before", root=root, authoritative_only=True)
    result["scope"] = resolved.get("scope")
    result["complete"] = bool(resolved.get("complete"))
    result["initial_baseline"] = resolved.get("initial_baseline")
    result["authoritative_conditions"] = bool(resolved.get("authoritative_conditions"))
    result["knowledge_complete"] = False
    result["gaps"] = list(resolved.get("gaps") or [])
    result["conflicts"] = list(resolved.get("conflicts") or [])
    if resolved.get("authoritative"):
        result["available"] = True
        result["as_of"] = resolved.get("as_of")
        result["entries"] = list(resolved.get("entries") or [])
        result["limitations"].append(
            "Resolved worldstate is available for inspection and for context selection. The novelist receives a literary projection, not this record."
        )
        if not resolved.get("complete"):
            result["limitations"].append(
                "Resolved worldstate is incomplete. Last known authoritative values are preserved where available."
            )
    elif resolved.get("draft_present"):
        result["limitations"].append(
            "Draft worldstate exists, but it is not approved authoritative continuity."
        )
        result["limitations"].append(
            "Temporal status of later biography developments cannot be confirmed without approved worldstate."
        )
    else:
        result["limitations"].append(
            "No worldstate artifacts were found, so current character and world conditions cannot be resolved from worldstate."
        )
        result["limitations"].append(
            "Temporal status of later biography developments cannot be confirmed without worldstate."
        )
    result["limitations"].append(
        "Resolution completeness is distinct from completeness of fictional knowledge."
    )

    relationship_paths = _relationship_paths(root, world)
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


def resolve_state(
    scene_id: str,
    *,
    when: str = "before",
    entity: str | None = None,
    root: Path,
    authoritative_only: bool = True,
) -> dict:
    if when not in {"before", "after"}:
        raise ValueError("when must be 'before' or 'after'")

    scene, scene_path = read_scene(scene_id, root=root)
    book_dir = scene_path.parent.parent.parent if scene_path.name == "scene.yaml" else scene_path.parent.parent
    work = str(scene.get("work") or "")
    scope = scene.get("temporal_scope") if isinstance(scene.get("temporal_scope"), str) else None
    entity_filter = None
    if entity:
        entity_filter, entity_error = canonical_subject(entity, work=work, root=root)
        if entity_error:
            entity_filter = entity
    result = {
        "scene_id": scene_id,
        "when": when,
        "scope": scope,
        "entity": entity,
        "authoritative": False,
        "authoritative_conditions": False,
        "complete": False,
        "knowledge_complete": False,
        "initial_baseline": "missing",
        "as_of": None,
        "entries": [],
        "ended": [],
        "excluded": [],
        "gaps": [],
        "conflicts": [],
        "limitations": [
            "Presentation order within a temporal scope is not necessarily fictional chronological order.",
            "An omitted change preserves the last recorded value. It does not prove the fictional condition remained unchanged.",
            "An empty initial scope means no initial conditions have been recorded.",
            "Resolution completeness is distinct from completeness of fictional knowledge.",
        ],
        "initial_present": False,
        "draft_present": False,
        "include_draft": not authoritative_only,
        "applied": [],
    }

    initial_path = _initial_path(book_dir)
    initial = _load_worldstate(initial_path) if initial_path else None
    if initial:
        result["initial_present"] = True
        result["initial_baseline"] = _baseline_status(initial.get("status"))
        if initial.get("status") in ACTIVE_DRAFT_STATUSES:
            result["draft_present"] = True

    if not scope:
        result["limitations"].append(
            "This scene has no temporal_scope, so applicable initial state and preceding changes cannot be determined."
        )
        result["gaps"].append("Scene temporal scope is missing.")
        return result

    current: dict[tuple[str, str, str], dict] = {}
    initial_approved = _initial_is_authoritative(initial, initial_path, book_dir, root)
    if initial and initial.get("status") in EXCLUDED_FILE_STATUSES:
        result["gaps"].append(f"Initial worldstate status is {initial.get('status')}.")
        result["limitations"].append("Rejected or superseded initial worldstate is not active draft state.")
    elif initial and (initial_approved or not authoritative_only):
        if initial.get("work") and work and initial.get("work") != work:
            result["conflicts"].append(
                f"Initial worldstate work {initial.get('work')} does not match scene work {work}."
            )
        scope_doc, scope_error = _scope_doc(initial, scope)
        if scope_error:
            result["conflicts"].append(scope_error)
        if scope_doc is None:
            result["gaps"].append(f"Initial worldstate has no scope {scope}.")
        else:
            if not (scope_doc.get("entries") or []):
                result["limitations"].append(
                    f"Initial scope {scope} records no conditions. That does not mean nothing exists in the scope."
                )
            seen_initial: set[tuple[str, str, str]] = set()
            for entry in scope_doc.get("entries") or []:
                if not isinstance(entry, dict):
                    continue
                identity = _keyed_identity(entry, work=work, root=root, result=result, label="initial")
                if identity is None:
                    continue
                if identity in seen_initial:
                    result["conflicts"].append(f"Initial worldstate has duplicate identity {identity}.")
                    continue
                seen_initial.add(identity)
                current[identity] = _resolved_entry(
                    entry,
                    source=posix_rel(initial_path, root) if initial_path else None,
                    origin="initial",
                    subject=identity[0],
                )
            result["as_of"] = "initial"
    elif initial and not initial_approved:
        result["limitations"].append("Initial worldstate is not approved, so it is not authoritative continuity.")
        result["gaps"].append("Approved initial baseline is missing.")
    elif not initial:
        result["limitations"].append(
            "No worldstate artifacts were found, so current character and world conditions cannot be resolved from worldstate."
        )
        result["limitations"].append(
            "Temporal status of later biography developments cannot be confirmed without worldstate."
        )
        result["gaps"].append("Approved initial baseline is missing.")

    if initial and not initial_approved and authoritative_only:
        if "Approved initial baseline is missing." not in result["gaps"]:
            result["gaps"].append("Approved initial baseline is missing.")

    scenes, order_issues = _ordered_scenes(book_dir, root)
    result["conflicts"].extend(order_issues)
    current_order = _scene_order(scene_id, scenes)
    if current_order is None:
        result["gaps"].append(f"{scene_id}: presentation order is missing.")
    for other_id, other_scope, other_order in scenes:
        if other_scope != scope:
            continue
        if current_order is None or other_order is None:
            if other_order is None:
                result["gaps"].append(f"{other_id}: presentation order is missing.")
            continue
        if when == "before" and other_order >= current_order:
            continue
        if when == "after" and other_order > current_order:
            continue
        sidecar = _scene_worldstate_path(other_id, root)
        record = _load_worldstate(sidecar) if sidecar else None
        if record is None:
            result["gaps"].append(
                f"No approved worldstate observation exists for preceding scene {other_id}."
                if other_id != scene_id
                else f"No approved worldstate observation exists for {other_id}."
            )
            continue
        record_error = _scene_record_error(record, other_id, scope, work, root)
        if record_error:
            result["conflicts"].append(record_error)
            continue
        stale_reason = _stale_reason(record, other_id, root)
        if stale_reason:
            result["gaps"].append(f"{other_id}: {stale_reason}")
            continue
        file_status = record.get("status")
        if file_status in EXCLUDED_FILE_STATUSES:
            result["gaps"].append(f"{other_id}: worldstate status is {file_status}.")
            continue
        authority_gap = _scene_authority_gap(
            other_id,
            record,
            root=root,
            authoritative_only=authoritative_only,
        )
        if authority_gap:
            result["gaps"].append(authority_gap)
            if file_status in ACTIVE_DRAFT_STATUSES:
                result["draft_present"] = True
            continue
        if not authoritative_only and file_status not in ACTIVE_DRAFT_STATUSES | {APPROVED}:
            continue
        _apply_changes(current, record, other_id, sidecar, root, result, authoritative_only, work)
        result["as_of"] = other_id

    entries = []
    ended = []
    for identity, entry in sorted(current.items()):
        if entity_filter and entry.get("subject") != entity_filter:
            continue
        if entry.get("presence") == "ended":
            ended.append(entry)
        else:
            entries.append(entry)
    result["entries"] = entries
    result["ended"] = ended
    result["authoritative_conditions"] = bool(initial_approved and (entries or ended))
    result["authoritative"] = bool(initial_approved)
    result["complete"] = bool(
        initial_approved
        and result["authoritative"]
        and not result["gaps"]
        and not result["conflicts"]
    )
    if result["gaps"] or result["conflicts"] or not result["authoritative"] or not initial_approved:
        result["limitations"].append(
            "Resolved worldstate is incomplete. Last known authoritative values are preserved where available."
        )
    return result


def render_worldstate(resolved: dict) -> str:
    return yaml.safe_dump(resolved, sort_keys=False, allow_unicode=True, width=10000)


def scene_prose_hash(scene_id: str, *, root: Path) -> str | None:
    try:
        body = read_prose(scene_id, root=root)
    except Exception:
        return None
    if not body:
        return None
    return prose_hash(body)


def canonical_subject(subject: str, *, work: str, root: Path) -> tuple[str | None, str | None]:
    subject = subject.strip()
    if not subject:
        return None, "subject is empty"
    world = _world_from_work(work, root)
    if world is None:
        return subject, None
    world_dir = root / "domain" / world / "world"
    if "/" in subject:
        try:
            path = resolve(subject, root=root)
        except Exception:
            if not world_dir.exists():
                return subject, None
            return None, f"subject {subject!r} does not resolve"
        loaded = None
        try:
            loaded = load_document(path)
        except (OSError, ValueError):
            loaded = None
        if isinstance(loaded, dict) and isinstance(loaded.get("id"), str):
            return str(loaded["id"]), None
        return subject, None
    if not world_dir.exists():
        return subject, None
    index = build_entity_index(root, world)
    matches: list[dict] = []
    for kind in ("characters", "locations", "factions", "entities"):
        try:
            matches.append(resolve_dependency(kind, subject, index=index, root=root))
        except DependencyError:
            continue
    unique = {item.get("target"): item for item in matches if item.get("target")}
    if not unique:
        return None, f"subject {subject!r} does not resolve"
    if len(unique) > 1:
        listed = ", ".join(sorted(str(item) for item in unique))
        return None, f"subject {subject!r} is ambiguous: {listed}"
    return str(next(iter(unique))), None


def _apply_changes(
    current: dict[tuple[str, str, str], dict],
    record: dict,
    scene_id: str,
    path: Path | None,
    root: Path,
    result: dict,
    authoritative_only: bool,
    work: str,
) -> None:
    source = posix_rel(path, root) if path else None
    for index, change in enumerate(record.get("changes") or []):
        if not isinstance(change, dict):
            continue
        change_status = change.get("status")
        if change_status in EXCLUDED_CHANGE_STATUSES:
            result["excluded"].append(
                {"scene_id": scene_id, "index": index, "reason": f"change status is {change_status}"}
            )
            continue
        if authoritative_only and change_status not in {None, APPROVED}:
            result["excluded"].append(
                {"scene_id": scene_id, "index": index, "reason": f"change status is {change_status}"}
            )
            continue
        stance = change.get("stance")
        if stance != FACTUAL_STANCE:
            result["excluded"].append(
                {
                    "scene_id": scene_id,
                    "index": index,
                    "reason": f"stance {stance!r} is not a world fact",
                    "stance": stance,
                    "subject": change.get("subject"),
                    "fact": change.get("fact"),
                }
            )
            continue
        identity = _keyed_identity(
            change,
            work=work,
            root=root,
            result=result,
            label=f"{scene_id}: changes/{index}",
        )
        if identity is None:
            continue
        if change.get("support") == "repeat" and identity not in current:
            result["excluded"].append(
                {
                    "scene_id": scene_id,
                    "index": index,
                    "reason": "repeat does not independently establish a condition",
                }
            )
            continue
        prior = current.get(identity)
        before = change.get("before")
        if isinstance(before, str) and prior and prior.get("fact") and before.strip() != str(prior.get("fact")).strip():
            result["conflicts"].append(
                f"{scene_id}: changes/{index}: recorded before does not match resolved prior state for {identity}."
            )
            continue
        effect = change.get("effect")
        if not effect:
            result["excluded"].append(
                {"scene_id": scene_id, "index": index, "reason": "change effect is missing"}
            )
            continue
        if effect == "establish" and prior and prior.get("presence") not in {None, "unknown", "ended"}:
            if str(prior.get("fact") or "").strip() != str(change.get("fact") or "").strip():
                result["conflicts"].append(
                    f"{scene_id}: changes/{index}: establish conflicts with an existing value for {identity}."
                )
                continue
        resolved = _resolved_entry(change, source=source, origin=scene_id, subject=identity[0])
        resolved["observation_id"] = scene_id.replace("/scenes/", "/observations/")
        resolved["prose_hash"] = record.get("prose_hash")
        observation_path = None
        try:
            from ndl.observe import current_observation_path

            observation_path = current_observation_path(scene_id, root=root)
        except Exception:
            observation_path = None
        if observation_path and observation_path.is_file():
            try:
                observed = load_document(observation_path)
            except (OSError, ValueError):
                observed = None
            if isinstance(observed, dict) and isinstance(observed.get("revision"), int):
                resolved["observation_revision"] = observed["revision"]
        if effect == "end":
            resolved["presence"] = "ended"
            resolved["fact"] = change.get("fact") or (prior.get("fact") if prior else "")
        elif effect == "unknown":
            resolved["presence"] = "unknown"
        current[identity] = resolved
        result["applied"].append(
            {
                "scene_id": scene_id,
                "identity": list(identity),
                "effect": effect,
                "source": source,
            }
        )


def _keyed_identity(
    entry: dict,
    *,
    work: str,
    root: Path,
    result: dict,
    label: str,
) -> tuple[str, str, str] | None:
    subject = entry.get("subject")
    dimension = entry.get("dimension")
    key = entry.get("key")
    if not isinstance(subject, str) or not subject.strip():
        result["excluded"].append({"label": label, "reason": "subject is missing"})
        return None
    if not isinstance(dimension, str) or not dimension.strip() or not isinstance(key, str) or not key.strip():
        result["excluded"].append(
            {"label": label, "reason": "original-fiction state needs dimension and key"}
        )
        result["limitations"].append(f"{label} has no independently addressable identity and was not applied.")
        return None
    canonical, error = canonical_subject(subject, work=work, root=root)
    if error or not canonical:
        result["excluded"].append({"label": label, "reason": error or "subject does not resolve"})
        result["limitations"].append(f"{label}: {error or 'subject does not resolve'}")
        return None
    return (canonical, dimension.strip(), key.strip())


def _resolved_entry(entry: dict, *, source: str | None, origin: str, subject: str) -> dict:
    presence = entry.get("presence") or "known"
    resolved = {
        "subject": subject,
        "dimension": entry.get("dimension"),
        "key": entry.get("key"),
        "fact": entry.get("fact"),
        "presence": presence,
        "duration": entry.get("duration") or "unknown",
        "before": entry.get("before"),
        "event": entry.get("event"),
        "stance": entry.get("stance") or FACTUAL_STANCE,
        "sources": list(entry.get("sources") or []),
        "source": source,
        "origin": origin,
    }
    if entry.get("support"):
        resolved["support"] = entry.get("support")
    if entry.get("depends_on"):
        resolved["depends_on"] = list(entry.get("depends_on") or [])
    if entry.get("claim_id"):
        resolved["claim_id"] = entry.get("claim_id")
    if entry.get("id"):
        resolved["change_id"] = entry.get("id")
    return resolved


def _scene_record_error(record: dict, scene_id: str, scope: str, work: str, root: Path) -> str | None:
    if record.get("after") != scene_id:
        return f"{scene_id}: worldstate after {record.get('after')} does not match the scene."
    if not record.get("work"):
        return f"{scene_id}: worldstate does not identify work."
    if work and record.get("work") != work:
        return f"{scene_id}: worldstate work {record.get('work')} does not match scene work {work}."
    declared_scope = record.get("scope")
    if not isinstance(declared_scope, str) or not declared_scope:
        return f"{scene_id}: worldstate does not identify temporal scope."
    if declared_scope != scope:
        return f"{scene_id}: worldstate scope {declared_scope} conflicts with scene temporal_scope {scope}."
    return None


def _initial_is_authoritative(
    initial: dict | None,
    initial_path: Path | None,
    book_dir: Path,
    root: Path,
) -> bool:
    if not initial or initial.get("status") != APPROVED:
        return False
    if not str(initial.get("id") or "").startswith("domain/"):
        return True
    from ndl.approve import initial_is_approved

    try:
        book_id = book_dir.relative_to(root).as_posix()
    except ValueError:
        return False
    return initial_is_approved(book_id, root=root)


def _scene_authority_gap(
    scene_id: str,
    record: dict,
    *,
    root: Path,
    authoritative_only: bool,
) -> str | None:
    if not scene_id.startswith("domain/"):
        return None
    from ndl.approve import observation_is_approved, prose_is_approved
    from ndl.observe import current_observation_path, derive_worldstate

    try:
        observation_path = current_observation_path(scene_id, root=root)
    except Exception:
        observation_path = None
    observation = None
    if observation_path and observation_path.is_file():
        try:
            loaded = load_document(observation_path)
        except (OSError, ValueError):
            loaded = None
        if isinstance(loaded, dict):
            observation = loaded
    if observation is None:
        return f"{scene_id}: no current narrative observation exists for the derived worldstate."
    observation_status = observation.get("status")
    if observation_status in EXCLUDED_FILE_STATUSES:
        return f"{scene_id}: observation status is {observation_status}."
    current_hash = scene_prose_hash(scene_id, root=root)
    if current_hash and observation.get("prose_hash") != current_hash:
        return f"{scene_id}: observation is stale relative to the current prose."
    derived = derive_worldstate(observation, scene_id, root=root)
    if record.get("prose_hash") != derived.get("prose_hash") or record.get("status") != derived.get("status"):
        return f"{scene_id}: derived worldstate is inconsistent with its source observation."
    observed_ids = [item.get("id") for item in observation.get("worldstate_changes") or [] if isinstance(item, dict)]
    stored_ids = [item.get("id") for item in record.get("changes") or [] if isinstance(item, dict)]
    if observed_ids != stored_ids:
        return f"{scene_id}: derived worldstate was modified independently of its source observation."
    if not authoritative_only:
        return None
    if not prose_is_approved(scene_id, root=root):
        return f"{scene_id}: prose is not approved."
    if observation_status != APPROVED or not observation_is_approved(scene_id, root=root):
        return f"{scene_id}: observation status is {observation_status}, not approved."
    if record.get("status") != APPROVED:
        return f"{scene_id}: worldstate status is {record.get('status')}, not approved."
    return None


def _stale_reason(record: dict, scene_id: str, root: Path) -> str | None:
    recorded = record.get("prose_hash")
    current = scene_prose_hash(scene_id, root=root)
    if current and (not isinstance(recorded, str) or not recorded):
        return "worldstate does not identify the prose version it observed."
    if isinstance(recorded, str) and recorded and current != recorded:
        return "worldstate is stale relative to the current prose."
    return None


def _baseline_status(status: object) -> str:
    if status == APPROVED:
        return "approved"
    if status in EXCLUDED_FILE_STATUSES:
        return str(status)
    if status in ACTIVE_DRAFT_STATUSES:
        return "draft"
    if status:
        return str(status)
    return "missing"


def _scope_doc(initial: dict, scope: str) -> tuple[dict | None, str | None]:
    matches = [
        item
        for item in initial.get("scopes") or []
        if isinstance(item, dict) and item.get("id") == scope
    ]
    if len(matches) > 1:
        return matches[0], f"Initial worldstate has duplicate scope {scope}."
    if not matches:
        return None, None
    return matches[0], None


def _initial_path(book_dir: Path) -> Path | None:
    path = book_dir / "worldstate" / "initial.yaml"
    return path if path.is_file() else None


def _scene_worldstate_path(scene_id: str, root: Path) -> Path | None:
    try:
        scene_path = resolve(scene_id, root=root)
    except Exception:
        return None
    if scene_path.name != "scene.yaml":
        return None
    path = scene_path.parent / "worldstate.yaml"
    return path if path.is_file() else None


def _ordered_scenes(book_dir: Path, root: Path) -> tuple[list[tuple[str, str | None, int | None]], list[str]]:
    scenes_dir = book_dir / "scenes"
    found: list[tuple[str, str | None, int | None]] = []
    issues: list[str] = []
    if not scenes_dir.is_dir():
        return found, issues
    book_id = book_dir.relative_to(root).as_posix()
    seen_orders: dict[int, str] = {}
    for scene_dir in scenes_dir.iterdir():
        if not is_scene_directory(scene_dir):
            continue
        scene_id = f"{book_id}/scenes/{scene_dir.name}"
        try:
            scene, _path = read_scene(scene_id, root=root)
        except Exception:
            continue
        scope = scene.get("temporal_scope") if isinstance(scene.get("temporal_scope"), str) else None
        order, order_issue = _presentation_order(scene, scene_dir.name, scene_id)
        if order_issue:
            issues.append(order_issue)
        if order is not None:
            if order in seen_orders:
                issues.append(
                    f"presentation order {order} is ambiguous: {seen_orders[order]} and {scene_id}"
                )
            else:
                seen_orders[order] = scene_id
        found.append((scene_id, scope, order))
    found.sort(key=lambda item: (item[2] is None, item[2] if item[2] is not None else 0, item[0]))
    return found, issues


def _presentation_order(scene: dict, slug: str, scene_id: str) -> tuple[int | None, str | None]:
    declared = scene.get("order") if isinstance(scene.get("order"), int) else None
    slug_order = _slug_order(slug)
    if declared is not None and slug_order is not None and declared != slug_order:
        return declared, (
            f"{scene_id}: scene order {declared} conflicts with directory order {slug_order}."
        )
    if declared is not None:
        return declared, None
    if slug_order is not None:
        return slug_order, None
    return None, f"{scene_id}: presentation order is missing."


def _scene_order(scene_id: str, scenes: list[tuple[str, str | None, int | None]]) -> int | None:
    for other_id, _scope, order in scenes:
        if other_id == scene_id:
            return order
    return None


def _load_worldstate(path: Path | None) -> dict | None:
    if path is None or not path.is_file():
        return None
    try:
        loaded = load_document(path)
    except (OSError, ValueError):
        return None
    if isinstance(loaded, dict) and loaded.get("type") == "world-state":
        return loaded
    return None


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


def _world_from_work(work: str, root: Path) -> str | None:
    parts = work.split("/")
    if len(parts) >= 2 and parts[0] == "domain":
        return parts[1]
    return None


def worldstate_id_for_scene(scene_id: str) -> str:
    return scene_id.replace("/scenes/", "/worldstate/")
