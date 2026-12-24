"""Schema, identity, and score checks for narrative artifacts."""

from __future__ import annotations

from pathlib import Path

import json

import yaml
from jsonschema import Draft202012Validator

from ndl.journeys import journey_errors
from ndl.repo import load_document, repo_root
from ndl.resolve import (
    discover_runs,
    existing_canonical_prose,
    is_archive,
    is_scene_directory,
    logical_id,
    prose_word_count,
    run_number,
)

SCHEMA_FOR_TYPE = {
    "book": "book.schema.json",
    "source": "source.schema.json",
    "outline": "outline.schema.json",
    "act": "act.schema.json",
    "sequence": "sequence.schema.json",
    "scene": "scene.schema.json",
    "beats": "beats.schema.json",
    "heatmap": "heatmap.schema.json",
    "world-state": "world-state.schema.json",
    "question": "question.schema.json",
    "bio": "bio.schema.json",
    "article": "article.schema.json",
    "relationship": "relationship.schema.json",
    "thread": "thread.schema.json",
    "spine": "spine.schema.json",
    "arc": "arc.schema.json",
    "pattern": "pattern.schema.json",
    "evaluation": "evaluation.schema.json",
    "literary-evaluation": "literary-evaluation.schema.json",
    "approval": "approval.schema.json",
    "run": "run.schema.json",
    "progress": "progress.schema.json",
    "context-selection": "context-selection.schema.json",
    "narrative-observation": "narrative-observation.schema.json",
    "scene-revision": "scene-revision.schema.json",
}

ROOTS = ("references", "domain", "patterns")
RUBRIC_DIMENSIONS = {
    "fantasy.v1": (
        "pacing",
        "action_intensity",
        "dramatic_tension",
        "emotional_intensity",
        "character_development",
        "character_revelation",
        "worldbuilding",
        "mystery_and_intrigue",
        "stakes",
        "humor_and_levity",
        "narrative_progression",
    ),
    "fantasy.v2": (
        "pacing",
        "action_intensity",
        "dramatic_tension",
        "emotional_intensity",
        "character_development",
        "character_revelation",
        "worldbuilding",
        "mystery_and_intrigue",
        "stakes",
        "humor_and_levity",
        "narrative_progression",
        "wonder_and_awe",
        "intimacy",
        "discovery",
    ),
}


def validate_repo(root: Path | None = None) -> list[str]:
    root = root or repo_root()
    schemas = _load_schemas(root)
    errors: list[str] = []
    documents: dict[str, dict] = {}
    seen_ids: dict[str, str] = {}
    errors.extend(_layout_errors(root))
    for path in _artifact_paths(root):
        try:
            loaded = load_document(path)
        except (OSError, ValueError, yaml.YAMLError) as exc:
            errors.append(f"{_rel(path, root)}: {exc}")
            continue
        if not isinstance(loaded, dict):
            errors.append(f"{_rel(path, root)}: document is not a mapping")
            continue
        doc_type = loaded.get("type")
        schema_name = SCHEMA_FOR_TYPE.get(doc_type)
        if schema_name is None:
            errors.append(f"{_rel(path, root)}: unknown type {doc_type!r}")
            continue
        identifier = loaded.get("id")
        expected = logical_id(path, root)
        if identifier != expected:
            errors.append(f"{_rel(path, root)}: id is {identifier!r}, path id is {expected!r}")
        schema_doc = loaded
        if path.name == "scene.yaml":
            errors.extend(_scene_centric_card_errors(_rel(path, root), path, loaded))
            schema_doc = _scene_centric_schema_doc(path, loaded)
        validator = Draft202012Validator(schemas[schema_name])
        for error in sorted(validator.iter_errors(schema_doc), key=lambda item: list(item.path)):
            location = "/".join(str(part) for part in error.path) or "(root)"
            errors.append(f"{_rel(path, root)}: {location}: {error.message}")
        key = str(identifier)
        if key in seen_ids:
            errors.append(f"{_rel(path, root)}: duplicate id {key} also in {seen_ids[key]}")
        else:
            seen_ids[key] = _rel(path, root)
            documents[key] = loaded
        if doc_type == "scene" and str(identifier).startswith("domain/"):
            errors.extend(_scene_dependency_errors(str(identifier), loaded, root))
            errors.extend(_scene_cast_errors(str(identifier), loaded, root))
        if doc_type == "heatmap":
            errors.extend(_heatmap_errors(_rel(path, root), loaded))
        if doc_type == "literary-evaluation":
            errors.extend(_literary_evaluation_errors(_rel(path, root), loaded))
        if doc_type == "outline":
            errors.extend(_outline_errors(_rel(path, root), loaded))
        if doc_type == "spine":
            errors.extend(_spine_errors(_rel(path, root), loaded))
        if doc_type == "arc":
            errors.extend(_arc_errors(_rel(path, root), loaded))
        if doc_type == "act":
            errors.extend(_act_errors(_rel(path, root), loaded))
    errors.extend(_reference_errors(documents, root))
    errors.extend(journey_errors(documents, root))
    errors.extend(_coverage_errors(documents))
    errors.extend(_run_number_errors(root))
    return errors


def write_index(root: Path | None = None) -> Path:
    root = root or repo_root()
    rows = []
    for path in _artifact_paths(root):
        try:
            loaded = load_document(path)
        except (OSError, ValueError, yaml.YAMLError):
            continue
        if not isinstance(loaded, dict) or "id" not in loaded:
            continue
        identifier = loaded.get("id")
        if any(row["id"] == identifier for row in rows):
            continue
        rows.append(
            {
                "id": identifier,
                "type": loaded.get("type"),
                "status": loaded.get("status"),
                "work": loaded.get("work"),
                "path": _rel(path, root),
            }
        )
    rows.sort(key=lambda row: str(row["id"]))
    destination = root / "index" / "catalog.yaml"
    from ndl.repo import dump_yaml

    dump_yaml(
        destination,
        {"generated_by": "ndl index", "artifacts": rows},
        "# Generated by ndl index. Do not hand-edit.",
    )
    return destination


def _literary_evaluation_errors(label: str, doc: dict) -> list[str]:
    errors = []
    for index, finding in enumerate(doc.get("findings") or []):
        if not isinstance(finding, dict):
            continue
        severity = finding.get("severity")
        evidence = finding.get("evidence")
        if severity in {"critical", "major", "moderate"} and not (isinstance(evidence, str) and evidence.strip()):
            errors.append(f"{label}: findings/{index}: {severity} finding needs evidence")
        if finding.get("basis") == "preferential" and severity in {"critical", "major"}:
            errors.append(f"{label}: findings/{index}: a preference cannot be critical or major")
    for index, score in enumerate(doc.get("scores") or []):
        if not isinstance(score, dict):
            continue
        applicability = score.get("applicability")
        value = score.get("value")
        if applicability == "applicable" and not isinstance(value, int):
            errors.append(f"{label}: scores/{index}: applicable score needs a value")
        if applicability in {"not_applicable", "insufficient_evidence"} and value is not None:
            errors.append(f"{label}: scores/{index}: {applicability} score must not carry a value")
    return errors


def _heatmap_errors(label: str, doc: dict) -> list[str]:
    errors = []
    scores = doc.get("scores") or []
    if not isinstance(scores, list):
        return errors
    rubric = doc.get("rubric")
    allowed = RUBRIC_DIMENSIONS.get(rubric) if isinstance(rubric, str) else None
    if allowed is None:
        errors.append(f"{label}: unknown rubric {rubric!r}")
        allowed = ()
    seen: set[str] = set()
    for index, score in enumerate(scores):
        if not isinstance(score, dict):
            continue
        dimension = score.get("dimension")
        if dimension not in allowed:
            errors.append(f"{label}: scores/{index}: unknown dimension {dimension!r}")
        elif dimension in seen:
            errors.append(f"{label}: scores/{index}: duplicate dimension {dimension}")
        else:
            seen.add(dimension)
        value = score.get("value")
        if isinstance(value, int) and not 0 <= value <= 10:
            errors.append(f"{label}: scores/{index}: value {value} is outside 0-10")
    if doc.get("status") == "approved" and set(allowed) - seen:
        missing = ", ".join(sorted(set(allowed) - seen))
        errors.append(f"{label}: approved heatmap is missing {missing}")
    return errors


def _spine_errors(label: str, doc: dict) -> list[str]:
    points = doc.get("points")
    if not isinstance(points, list):
        return []
    orders = [point.get("order") for point in points if isinstance(point, dict)]
    expected = list(range(1, len(orders) + 1))
    if orders != expected:
        return [f"{label}: points must be ordered 1 through {len(orders)}"]
    return []


def _arc_errors(label: str, doc: dict) -> list[str]:
    scenes = doc.get("scenes")
    if not isinstance(scenes, list):
        return []
    orders = [scene.get("order") for scene in scenes if isinstance(scene, dict)]
    expected = list(range(1, len(orders) + 1))
    if orders != expected:
        return [f"{label}: scenes must be ordered 1 through {len(orders)}"]
    return []


def _act_errors(label: str, doc: dict) -> list[str]:
    scenes = doc.get("scenes")
    if not isinstance(scenes, list):
        return []
    orders = [scene.get("order") for scene in scenes if isinstance(scene, dict)]
    expected = list(range(1, len(orders) + 1))
    if orders != expected:
        return [f"{label}: scenes must be ordered 1 through {len(orders)}"]
    return []


def _act_reference_errors(identifier: str, doc: dict, documents: dict[str, dict]) -> list[str]:
    errors = []
    for index, scene in enumerate(doc.get("scenes") or []):
        if not isinstance(scene, dict):
            continue
        scene_id = scene.get("scene_id")
        if isinstance(scene_id, str) and scene_id not in documents:
            errors.append(f"{identifier}: scenes/{index} scene_id {scene_id} does not resolve")
        elif isinstance(scene_id, str) and documents.get(scene_id, {}).get("type") != "scene":
            errors.append(f"{identifier}: scenes/{index} scene_id {scene_id} is not a scene")
        elif isinstance(scene_id, str):
            scene_act = documents.get(scene_id, {}).get("act_id")
            if isinstance(scene_act, str) and scene_act != identifier:
                errors.append(
                    f"{identifier}: scenes/{index} scene_id {scene_id} belongs to {scene_act}"
                )
    return errors


def _outline_errors(label: str, doc: dict) -> list[str]:
    errors = []
    if doc.get("prose_included") is not False:
        errors.append(f"{label}: prose_included must be false")
    seen: set[str] = set()
    for part in doc.get("parts") or []:
        if not isinstance(part, dict):
            continue
        for section in part.get("sections") or []:
            if not isinstance(section, dict):
                continue
            section_id = section.get("id")
            if section_id in seen:
                errors.append(f"{label}: duplicate section id {section_id}")
            seen.add(section_id)
            title = section.get("title")
            if isinstance(title, str) and len(title.split()) > 24:
                errors.append(f"{label}: section title is long enough to be prose: {section_id}")
    return errors


def _reference_errors(documents: dict[str, dict], root: Path) -> list[str]:
    errors = []
    for identifier, doc in documents.items():
        work = doc.get("work")
        if isinstance(work, str) and work not in documents and doc.get("type") != "book":
            errors.append(f"{identifier}: work {work} does not resolve")
        if doc.get("type") == "scene":
            errors.extend(_scene_reference_errors(identifier, doc, documents))
            errors.extend(_scene_question_errors(identifier, doc, documents))
            errors.extend(_scene_withhold_errors(identifier, doc))
        if doc.get("type") == "act":
            errors.extend(_act_reference_errors(identifier, doc, documents))
        if doc.get("type") == "question":
            errors.extend(_question_file_errors(identifier, doc, documents))
        if doc.get("type") == "literary-evaluation":
            scene_id = doc.get("scene_id")
            if not isinstance(scene_id, str) or documents.get(scene_id, {}).get("type") != "scene":
                errors.append(f"{identifier}: scene_id {scene_id} is not a scene")
        if doc.get("type") == "beats":
            errors.extend(_beats_reference_errors(identifier, doc, documents))
        if doc.get("type") == "world-state":
            errors.extend(_world_state_errors(identifier, doc, documents, root))
        if doc.get("type") == "narrative-observation":
            errors.extend(_observation_errors(identifier, doc, documents, root))
        if doc.get("type") == "relationship":
            errors.extend(_relationship_errors(identifier, doc, documents))
        errors.extend(_claim_ref_errors(identifier, doc, documents))
    return errors


def _scene_reference_errors(identifier: str, doc: dict, documents: dict[str, dict]) -> list[str]:
    errors = []
    chapter_id = doc.get("chapter_id")
    if isinstance(chapter_id, str) and not _chapter_exists(chapter_id, documents):
        errors.append(f"{identifier}: chapter_id {chapter_id} is not in an outline")
    for key in ("act_id", "sequence_id", "beats_id"):
        value = doc.get(key)
        if isinstance(value, str) and value not in documents:
            errors.append(f"{identifier}: {key} {value} does not resolve")
    act_id = doc.get("act_id")
    if isinstance(act_id, str) and act_id in documents:
        act_doc = documents[act_id]
        if act_doc.get("type") != "act":
            errors.append(f"{identifier}: act_id {act_id} is not an act")
        else:
            listed = [
                item.get("scene_id")
                for item in act_doc.get("scenes") or []
                if isinstance(item, dict) and item.get("scene_id")
            ]
            if listed and identifier not in listed:
                errors.append(f"{identifier}: act_id {act_id} does not list this scene")
    beats_id = doc.get("beats_id")
    if isinstance(beats_id, str) and beats_id in documents:
        beats_doc = documents[beats_id]
        if beats_doc.get("type") != "beats":
            errors.append(f"{identifier}: beats_id {beats_id} is not a beats file")
        elif beats_doc.get("scene_id") != identifier:
            errors.append(f"{identifier}: beats file {beats_id} belongs to another scene")
    if doc.get("status") == "approved" and not isinstance(beats_id, str):
        errors.append(f"{identifier}: approved scene has no beats file")
    return errors


def _beats_reference_errors(identifier: str, doc: dict, documents: dict[str, dict]) -> list[str]:
    errors = []
    scene_id = doc.get("scene_id")
    if not isinstance(scene_id, str) or scene_id not in documents:
        errors.append(f"{identifier}: scene_id {scene_id} does not resolve")
        return errors
    scene = documents[scene_id]
    if scene.get("type") != "scene":
        errors.append(f"{identifier}: scene_id {scene_id} is not a scene")
    elif scene.get("beats_id") != identifier:
        errors.append(f"{identifier}: scene {scene_id} does not point back at this beats file")
    errors.extend(_beat_span_errors(identifier, doc, scene))
    return errors


def _world_state_errors(identifier: str, doc: dict, documents: dict[str, dict], root: Path) -> list[str]:
    from ndl.worldstate import canonical_subject

    errors: list[str] = []
    kind = doc.get("kind") or "scene"
    work = doc.get("work")
    if isinstance(work, str) and work not in documents:
        errors.append(f"{identifier}: work {work} does not resolve")
    if kind == "initial":
        if doc.get("after") or doc.get("changes") or doc.get("scope") or doc.get("prose_hash"):
            errors.append(f"{identifier}: initial worldstate cannot carry scene-level fields")
        scopes = doc.get("scopes")
        if not isinstance(scopes, list):
            errors.append(f"{identifier}: initial worldstate requires scopes")
        else:
            seen: set[str] = set()
            for index, scope in enumerate(scopes):
                if not isinstance(scope, dict):
                    continue
                scope_id = scope.get("id")
                if isinstance(scope_id, str):
                    if scope_id in seen:
                        errors.append(f"{identifier}: duplicate scope {scope_id}")
                    seen.add(scope_id)
                seen_identities: set[tuple[str, str, str]] = set()
                for entry_index, entry in enumerate(scope.get("entries") or []):
                    if not isinstance(entry, dict):
                        continue
                    if not entry.get("key") or not entry.get("dimension") or not entry.get("subject"):
                        errors.append(
                            f"{identifier}: scopes/{index}/entries/{entry_index}: keyed state entries need subject, dimension, and key"
                        )
                        continue
                    subject = str(entry.get("subject"))
                    if identifier.startswith("domain/"):
                        canonical, error = canonical_subject(subject, work=str(work or ""), root=root)
                        if error:
                            errors.append(
                                f"{identifier}: scopes/{index}/entries/{entry_index}: {error}"
                            )
                        elif canonical:
                            subject = canonical
                    identity = (subject, str(entry.get("dimension")), str(entry.get("key")))
                    if identity in seen_identities:
                        errors.append(
                            f"{identifier}: scopes/{index}: duplicate state identity {identity}"
                        )
                    seen_identities.add(identity)
        return errors

    if doc.get("scopes"):
        errors.append(f"{identifier}: scene worldstate cannot carry initial scopes")
    after = doc.get("after")
    if not isinstance(after, str) or documents.get(after, {}).get("type") != "scene":
        return [f"{identifier}: after {after} is not a scene"]
    scene = documents.get(after) or {}
    if isinstance(work, str) and isinstance(scene.get("work"), str) and work != scene.get("work"):
        errors.append(f"{identifier}: work {work} does not match scene work {scene.get('work')}")
    scene_scope = scene.get("temporal_scope")
    declared_scope = doc.get("scope")
    if isinstance(scene_scope, str) and isinstance(declared_scope, str) and scene_scope != declared_scope:
        errors.append(
            f"{identifier}: scope {declared_scope} conflicts with scene temporal_scope {scene_scope}"
        )
    if identifier.startswith("domain/"):
        expected_after = identifier.replace("/worldstate/", "/scenes/")
        if after != expected_after:
            errors.append(f"{identifier}: after {after} does not match scene {expected_after}")
        if not isinstance(scene_scope, str) or not scene_scope:
            errors.append(f"{identifier}: scene {after} has no temporal_scope")
        if not declared_scope:
            errors.append(f"{identifier}: original-fiction scene worldstate requires scope")
        if not doc.get("prose_hash"):
            errors.append(f"{identifier}: scene worldstate requires prose_hash")
    seen_change_ids: set[str] = set()
    for index, change in enumerate(doc.get("changes") or []):
        if not isinstance(change, dict):
            continue
        before = change.get("before")
        fact = change.get("fact")
        if isinstance(before, str) and isinstance(fact, str) and before.strip() == fact.strip():
            errors.append(f"{identifier}: changes/{index}: before and fact are the same state")
        if identifier.startswith("domain/"):
            if not change.get("id"):
                errors.append(f"{identifier}: changes/{index}: original-fiction changes need id")
            elif str(change.get("id")) in seen_change_ids:
                errors.append(f"{identifier}: changes/{index}: duplicate change id {change.get('id')}")
            else:
                seen_change_ids.add(str(change.get("id")))
            if not change.get("dimension") or not change.get("key") or not change.get("subject"):
                errors.append(
                    f"{identifier}: changes/{index}: original-fiction changes need subject, dimension, and key"
                )
            if not change.get("effect"):
                errors.append(f"{identifier}: changes/{index}: original-fiction changes need effect")
            sources = change.get("sources")
            if not isinstance(sources, list) or not sources:
                errors.append(f"{identifier}: changes/{index}: original-fiction changes need provenance")
            subject = change.get("subject")
            if isinstance(subject, str):
                _canonical, error = canonical_subject(subject, work=str(work or ""), root=root)
                if error:
                    errors.append(f"{identifier}: changes/{index}: {error}")
    return errors


def _observation_errors(identifier: str, doc: dict, documents: dict[str, dict], root: Path) -> list[str]:
    from ndl.observe import derive_worldstate, validate_observation

    errors: list[str] = []
    scene_id = doc.get("scene_id")
    if not isinstance(scene_id, str) or documents.get(scene_id, {}).get("type") != "scene":
        errors.append(f"{identifier}: scene_id {scene_id} is not a scene")
        return errors
    historical = doc.get("status") == "superseded" or doc.get("freshness") == "historical"
    include_draft = bool((doc.get("prior_state") or {}).get("include_draft"))
    if historical:
        return errors
    errors.extend(
        f"{identifier}: {error}"
        for error in validate_observation(
            doc,
            scene_id,
            root=root,
            include_draft=include_draft,
            require_current_hash=True,
            allow_approved=True,
        )
    )
    worldstate_id = scene_id.replace("/scenes/", "/worldstate/")
    worldstate = documents.get(worldstate_id)
    if isinstance(worldstate, dict):
        derived = derive_worldstate(doc, scene_id, root=root)
        if worldstate.get("prose_hash") != derived.get("prose_hash"):
            errors.append(f"{identifier}: derived worldstate prose_hash does not match the observation")
        observed_ids = [item.get("id") for item in doc.get("worldstate_changes") or [] if isinstance(item, dict)]
        stored_ids = [item.get("id") for item in worldstate.get("changes") or [] if isinstance(item, dict)]
        if observed_ids != stored_ids:
            errors.append(
                f"{identifier}: worldstate.yaml must be derived from this observation and not edited independently"
            )
        if worldstate.get("status") != derived.get("status"):
            errors.append(
                f"{identifier}: derived worldstate status must match the source observation"
            )
    return errors


def _scene_dependency_errors(identifier: str, doc: dict, root: Path) -> list[str]:
    from ndl.entities import DEPENDENCY_KINDS, resolve_scene_dependencies

    errors: list[str] = []
    if doc.get("origin") == "authored":
        deps = doc.get("dependencies")
        if not isinstance(deps, dict):
            errors.append(f"{identifier}: authored scenes must declare dependencies")
        else:
            for kind in DEPENDENCY_KINDS:
                if kind not in deps:
                    errors.append(f"{identifier}: dependencies.{kind} must be declared, even when empty")
                elif not isinstance(deps.get(kind), list):
                    errors.append(f"{identifier}: dependencies.{kind} must be a list")
    if "dependencies" not in doc:
        return errors
    resolved = resolve_scene_dependencies(identifier, doc, root=root)
    errors.extend(f"{identifier}: {error}" for error in resolved.get("errors") or [])
    return errors


def _scene_cast_errors(identifier: str, doc: dict, root: Path) -> list[str]:
    from ndl.entities import CAST_KINDS, resolve_scene_cast

    errors: list[str] = []
    if doc.get("origin") == "authored":
        cast = doc.get("cast")
        if not isinstance(cast, dict):
            errors.append(f"{identifier}: authored scenes must declare cast")
        else:
            for kind in CAST_KINDS:
                if kind not in cast:
                    errors.append(f"{identifier}: cast.{kind} must be declared, even when empty")
                elif not isinstance(cast.get(kind), list):
                    errors.append(f"{identifier}: cast.{kind} must be a list")
    if "cast" not in doc:
        return errors
    resolved = resolve_scene_cast(identifier, doc, root=root)
    errors.extend(f"{identifier}: {error}" for error in resolved.get("errors") or [])
    return errors


def _scene_withhold_errors(identifier: str, doc: dict) -> list[str]:
    errors = []
    seen: set[str] = set()
    for index, item in enumerate(doc.get("reader_withhold") or []):
        if not isinstance(item, str):
            continue
        truth = item.strip()
        if not truth:
            errors.append(f"{identifier}: reader_withhold/{index}: empty truth")
            continue
        if truth in seen:
            errors.append(f"{identifier}: reader_withhold/{index}: duplicate truth")
            continue
        seen.add(truth)
    return errors


def _scene_question_errors(identifier: str, doc: dict, documents: dict[str, dict]) -> list[str]:
    errors = []
    seen: set[str] = set()
    for index, item in enumerate(doc.get("reader_wonder") or []):
        if not isinstance(item, dict):
            continue
        question_id = item.get("question_id")
        if not isinstance(question_id, str):
            continue
        if question_id in seen:
            errors.append(f"{identifier}: reader_wonder/{index}: duplicate question {question_id}")
            continue
        seen.add(question_id)
        question = documents.get(question_id)
        if question is None:
            continue
        if question.get("type") != "question":
            errors.append(f"{identifier}: reader_wonder/{index}: {question_id} is not a question")
            continue
        if question.get("text") != item.get("text"):
            errors.append(f"{identifier}: reader_wonder/{index}: text does not match {question_id}")
        state = item.get("state")
        matched = any(
            isinstance(event, dict) and event.get("scene_id") == identifier and event.get("state") == state
            for event in question.get("events") or []
        )
        if not matched:
            errors.append(
                f"{identifier}: reader_wonder/{index}: {question_id} has no {state} event for this scene"
            )
    return errors


def _question_file_errors(identifier: str, doc: dict, documents: dict[str, dict]) -> list[str]:
    errors = []
    seen: set[str] = set()
    for index, event in enumerate(doc.get("events") or []):
        if not isinstance(event, dict):
            continue
        scene_id = event.get("scene_id")
        state = event.get("state")
        if not isinstance(scene_id, str):
            continue
        if scene_id in seen:
            errors.append(f"{identifier}: events/{index}: duplicate scene {scene_id}")
            continue
        seen.add(scene_id)
        scene = documents.get(scene_id)
        if not isinstance(scene, dict) or scene.get("type") != "scene":
            errors.append(f"{identifier}: events/{index}: {scene_id} is not a scene")
            continue
        matched = False
        for item in scene.get("reader_wonder") or []:
            if not isinstance(item, dict) or item.get("question_id") != identifier:
                continue
            if item.get("text") != doc.get("text"):
                errors.append(f"{identifier}: events/{index}: scene text does not match this question")
            if item.get("state") != state:
                errors.append(f"{identifier}: events/{index}: scene state is {item.get('state')}, file state is {state}")
            matched = True
            break
        if not matched:
            errors.append(f"{identifier}: events/{index}: {scene_id} does not list this question")
    return errors


def _relationship_errors(identifier: str, doc: dict, documents: dict[str, dict]) -> list[str]:
    errors = []
    for index, endpoint in enumerate(doc.get("endpoints") or []):
        if isinstance(endpoint, str) and endpoint not in documents:
            errors.append(f"{identifier}: endpoints/{index} {endpoint} does not resolve")
    learned = doc.get("learned_in")
    if isinstance(learned, str) and documents.get(learned, {}).get("type") != "scene":
        errors.append(f"{identifier}: learned_in {learned} is not a scene")
    return errors


def _claim_ref_errors(identifier: str, doc: dict, documents: dict[str, dict]) -> list[str]:
    errors = []
    scopes = {
        str(item.get("temporal_scope"))
        for item in documents.values()
        if item.get("type") == "scene" and isinstance(item.get("temporal_scope"), str)
    }
    work = doc.get("work")
    scene_prefix = ""
    if isinstance(work, str) and work.endswith("/work"):
        scene_prefix = work[: -len("/work")] + "/scenes/"
    for key in ("facts", "interpretations", "changes"):
        for index, claim in enumerate(doc.get(key) or []):
            if not isinstance(claim, dict):
                continue
            learned = claim.get("learned_in")
            if isinstance(learned, str) and documents.get(learned, {}).get("type") != "scene":
                errors.append(f"{identifier}: {key}/{index}/learned_in {learned} is not a scene")
            true_in = claim.get("true_in")
            if not isinstance(true_in, str):
                continue
            if documents.get(true_in, {}).get("type") == "scene":
                continue
            if true_in in scopes:
                continue
            if scene_prefix and true_in.startswith(scene_prefix) and "/" not in true_in[len(scene_prefix) :]:
                continue
            errors.append(
                f"{identifier}: {key}/{index}/true_in {true_in} is not a scene or temporal scope"
            )
    return errors


def _beat_span_errors(identifier: str, doc: dict, scene: dict) -> list[str]:
    errors = []
    spans = scene.get("source_spans") or []
    for index, beat in enumerate(doc.get("beats") or []):
        if not isinstance(beat, dict):
            continue
        start = beat.get("paragraph_start")
        end = beat.get("paragraph_end")
        if start is None and end is None:
            continue
        if not isinstance(start, int) or not isinstance(end, int):
            errors.append(f"{identifier}: beats/{index}: paragraph span needs a start and an end")
            continue
        if start > end:
            errors.append(f"{identifier}: beats/{index}: paragraph {start} starts after {end}")
            continue
        if not _paragraphs_inside_scene(spans, start, end):
            errors.append(
                f"{identifier}: beats/{index}: paragraphs {start}-{end} fall outside the scene"
            )
    return errors


def _paragraphs_inside_scene(spans: object, start: int, end: int) -> bool:
    if not isinstance(spans, list):
        return False
    for span in spans:
        if not isinstance(span, dict):
            continue
        span_start = span.get("paragraph_start")
        span_end = span.get("paragraph_end")
        if isinstance(span_start, int) and isinstance(span_end, int) and span_start <= start and end <= span_end:
            return True
    return False


def _coverage_errors(documents: dict[str, dict]) -> list[str]:
    errors = []
    expected = _chapter_lengths(documents)
    covered: dict[str, list[str | None]] = {}
    for identifier, doc in documents.items():
        if doc.get("type") != "scene":
            continue
        for span in doc.get("source_spans") or []:
            if not isinstance(span, dict):
                continue
            chapter_id = span.get("chapter_id")
            start = span.get("paragraph_start")
            end = span.get("paragraph_end")
            if not isinstance(chapter_id, str) or chapter_id not in expected:
                continue
            if not isinstance(start, int) or not isinstance(end, int) or start > end:
                errors.append(f"{identifier}: span {start}-{end} is not an ordered range")
                continue
            length = expected[chapter_id]
            if start < 1 or end > length:
                errors.append(
                    f"{identifier}: paragraphs {start}-{end} fall outside {chapter_id} ({length} paragraphs)"
                )
                continue
            slots = covered.setdefault(chapter_id, [None] * length)
            for paragraph in range(start, end + 1):
                prior = slots[paragraph - 1]
                if prior is not None:
                    errors.append(
                        f"{chapter_id}: paragraph {paragraph} is in {prior} and {identifier}"
                    )
                else:
                    slots[paragraph - 1] = identifier
    for chapter_id, slots in covered.items():
        missing = [index + 1 for index, owner in enumerate(slots) if owner is None]
        if missing:
            errors.append(f"{chapter_id}: paragraphs not in a scene: {_ranges(missing)}")
    return errors


def _chapter_lengths(documents: dict[str, dict]) -> dict[str, int]:
    lengths = {}
    for doc in documents.values():
        if doc.get("type") != "outline":
            continue
        for part in doc.get("parts") or []:
            if not isinstance(part, dict):
                continue
            for section in part.get("sections") or []:
                if not isinstance(section, dict) or section.get("kind") != "chapter":
                    continue
                section_id = section.get("id")
                count = section.get("paragraph_count")
                if isinstance(section_id, str) and isinstance(count, int):
                    lengths[section_id] = count
    return lengths


def _ranges(paragraphs: list[int]) -> str:
    if not paragraphs:
        return ""
    groups: list[str] = []
    start = previous = paragraphs[0]
    for paragraph in paragraphs[1:]:
        if paragraph == previous + 1:
            previous = paragraph
            continue
        groups.append(f"{start}-{previous}" if start != previous else str(start))
        start = previous = paragraph
    groups.append(f"{start}-{previous}" if start != previous else str(start))
    return ", ".join(groups)


def _chapter_exists(chapter_id: str, documents: dict[str, dict]) -> bool:
    for doc in documents.values():
        if doc.get("type") != "outline":
            continue
        for part in doc.get("parts") or []:
            if not isinstance(part, dict):
                continue
            for section in part.get("sections") or []:
                if isinstance(section, dict) and section.get("id") == chapter_id:
                    return True
    return False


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


def _layout_errors(root: Path) -> list[str]:
    errors: list[str] = []
    for name in ROOTS:
        base = root / name
        if not base.exists():
            continue
        for scenes in base.rglob("scenes"):
            if not scenes.is_dir() or is_archive(scenes):
                continue
            for child in scenes.iterdir():
                if child.name == "archive" or not child.is_dir():
                    artifact = child.with_suffix("")
                    scene_dir = scenes / child.stem
                    if child.suffix.lower() == ".md" and is_scene_directory(scene_dir):
                        errors.append(
                            f"{_rel(child, root)}: scene exists in both artifact-centric and scene-centric layouts"
                        )
                    continue
                if child.name == "archive":
                    continue
                if not is_scene_directory(child):
                    errors.append(f"{_rel(child, root)}: scene directory has no scene.yaml")
                    continue
                errors.extend(_scene_directory_errors(child, root))
                sibling = scenes / f"{child.name}.md"
                if sibling.is_file():
                    errors.append(
                        f"{_rel(sibling, root)}: scene exists in both artifact-centric and scene-centric layouts"
                    )
    return errors


def _scene_directory_errors(scene_dir: Path, root: Path) -> list[str]:
    errors: list[str] = []
    allowed_files = {
        "scene.yaml",
        "prose.md",
        "beats.yaml",
        "heatmap.yaml",
        "heatmap.observed.yaml",
        "worldstate.yaml",
        "observation.yaml",
    }
    canonical = scene_dir / "prose" / "prose.md"
    legacy = scene_dir / "prose.md"
    if canonical.is_file() and legacy.is_file() and canonical.read_bytes() != legacy.read_bytes():
        errors.append(f"{_rel(scene_dir, root)}: scene has two different canonical prose files")
    prose_dir = scene_dir / "prose"
    if prose_dir.is_dir():
        errors.extend(_prose_directory_errors(prose_dir, root))
    for path in scene_dir.iterdir():
        if path.name in {"evaluations", "runs", "context", "observations", "prose", "revisions"} and path.is_dir():
            continue
        if path.is_file() and (path.name in allowed_files or path.name.startswith("heatmap.observed.")):
            continue
        errors.append(f"{_rel(path, root)}: unexpected path in scene directory")
    return errors


def _prose_directory_errors(prose_dir: Path, root: Path) -> list[str]:
    errors: list[str] = []
    for path in prose_dir.iterdir():
        if path.name == "prose.md" and path.is_file():
            continue
        if path.name == "revisions" and path.is_dir():
            for child in path.iterdir():
                if child.is_file() and child.name.startswith("prose-v") and child.suffix == ".md":
                    continue
                errors.append(f"{_rel(child, root)}: unexpected path in prose revisions")
            continue
        if path.name == "history" and path.is_dir():
            continue
        errors.append(f"{_rel(path, root)}: unexpected path in prose directory")
    return errors


def _scene_centric_card_errors(label: str, path: Path, doc: dict) -> list[str]:
    errors: list[str] = []
    if "word_count" in doc:
        errors.append(f"{label}: scene-centric cards do not store word_count")
    if doc.get("status") == "approved":
        prose = existing_canonical_prose(path.parent)
        if prose is None or not prose.read_text(encoding="utf-8").strip():
            errors.append(f"{label}: approved scene-centric scene has no prose")
    return errors


def _scene_centric_schema_doc(path: Path, doc: dict) -> dict:
    schema_doc = dict(doc)
    if doc.get("status") == "approved" and "word_count" not in schema_doc:
        prose = existing_canonical_prose(path.parent)
        if prose is not None and prose.is_file():
            schema_doc["word_count"] = prose_word_count(prose.read_text(encoding="utf-8"))
    return schema_doc


def _run_number_errors(root: Path) -> list[str]:
    errors: list[str] = []
    books: list[Path] = []
    domain = root / "domain"
    if domain.is_dir():
        for world in domain.iterdir():
            book = world / "book1"
            if book.is_dir():
                books.append(book)
    references = root / "references"
    if references.is_dir():
        for work in references.iterdir():
            if work.is_dir():
                books.append(work)
    for book in books:
        seen: dict[int, str] = {}
        for path in discover_runs(book):
            number = run_number(path)
            if number is None:
                continue
            label = _rel(path, root)
            if number in seen:
                errors.append(f"{label}: duplicate run number {number} also in {seen[number]}")
            else:
                seen[number] = label
    return errors


def _load_schemas(root: Path) -> dict[str, dict]:
    schemas = {}
    for name in set(SCHEMA_FOR_TYPE.values()):
        path = root / "schemas" / name
        schemas[name] = json.loads(path.read_text(encoding="utf-8"))
    return schemas


def _rel(path: Path, root: Path) -> str:
    return path.resolve().relative_to(root).as_posix()
