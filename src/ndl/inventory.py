"""Prepare the fictional-knowledge inventory for semantic context selection.

The inventory is deterministic. It lists source sections, resolved dependencies,
preceding narrative context, and worldstate status. It does not decide semantic
relevance.
"""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

from ndl.entities import (
    biography_source_ids,
    resolve_scene_cast,
    resolve_scene_dependencies,
    scene_cast,
    scene_dependencies,
    section_slug,
    slugify,
)
from ndl.repo import artifact_id, load_document, posix_rel, split_front_matter
from ndl.resolve import is_archive, is_scene_directory, read_scene, resolve, resolve_optional
from ndl.continuity import continuity_sections
from ndl.contributions import contribution_sections, orphaned_identities
from ndl.temporal import claim_applicability, scene_documents
from ndl.worldstate import resolve_worldstate

HEADING = re.compile(r"^(#{1,6})\s+(.*)$")
SKIP_HEADINGS = {
    "clear up",
    "already decided, listed so the raw notes can be closed",
    "needs resolve",
    "needs more attention",
    "held because a standing lock collides",
}
LATER_MARKERS = (
    "after the panther",
    "at the last battle",
    "last battle",
    "yigoryl gives",
    "they choose each other",
    "choose each other",
    "staff sings",
    "discovers power",
    "sanctum of embers",
)


def build_inventory(scene_id: str, *, root: Path, include: list[str] | None = None) -> dict:
    scene, scene_path = read_scene(scene_id, root=root)
    beats = _load_beats(scene, root)
    world = _world_name(scene_id)
    dependencies = resolve_scene_dependencies(scene_id, scene, root=root)
    cast = resolve_scene_cast(scene_id, scene, root=root)
    includes = _normalize_includes(include)
    sections: list[dict] = []
    limitations: list[str] = [
        "The inventory lists available fictional knowledge. Semantic relevance is decided by a separate selection invocation.",
        "Historical raw discussion is excluded from the inventory.",
        "The declared cast is an expectation of who appears or materially affects the scene. It is not an allowlist of who may appear.",
        "World articles remain fully inventoried in this pass. Discrete biography filtering does not yet cut geography, politics, or other shared articles.",
    ]
    excluded = [
        "raw/: historical discussion is not current fictional knowledge",
        "evaluations: evaluator instructions are not authoring context",
        "observed heatmaps: observed scores are not intended direction",
        "preceding literary intent: reader-experience direction is not preceding event context",
        "undeclared biographies: listed in source_catalog without section text",
    ]

    catalog: list[dict] = []
    loaded_bios: set[str] = set()
    if world:
        sections.extend(_world_sections(root, world))
        catalog = _bio_catalog(root, world)
        loaded_bios = biography_source_ids(dependencies, cast)
        extra, include_errors = _resolve_includes(includes, catalog)
        limitations.extend(include_errors)
        loaded_bios.update(extra)
        sections.extend(_bio_sections(root, world, loaded_bios))
        sections.extend(_bio_fact_sections(root, world, loaded_bios, scene, scene_id))
        sections.extend(_relationship_sections(root, world, loaded_bios))
    else:
        limitations.append("This scene is not under domain/<world>/, so original-fiction world files were not inventoried.")

    sections.extend(_preceding_sections(root, scene_id, scene_path))
    sections.extend(continuity_sections(scene_id, root=root))
    sections.extend(contribution_sections(scene_id, root=root))
    sections.extend(_spine_sections(root, scene))
    sections.extend(_question_sections(root, scene_id, scene))
    if world:
        orphans = orphaned_identities(scene_path.parent.parent.parent, root=root)
        if orphans:
            listed = ", ".join(item["id"] for item in orphans)
            limitations.append(
                "Scene-derived identities without remaining accepted support are potentially orphaned: "
                + listed
            )
            orphan_ids = {item["id"] for item in orphans}
            sections = [
                section
                for section in sections
                if not (
                    section.get("kind") in {"character", "character-fact"}
                    and section.get("source_id") in orphan_ids
                )
            ]

    worldstate = resolve_worldstate(scene_id, root=root)
    limitations.extend(worldstate.get("limitations") or [])
    if dependencies["errors"]:
        limitations.extend(dependencies["errors"])
    if cast["errors"]:
        limitations.extend(cast["errors"])

    required_sources = _required_sources(dependencies, loaded_bios)
    for section in sections:
        section["required"] = section["source_id"] in required_sources or (
            section.get("kind") == "character" and section["source_id"] in required_sources
        )

    inventoried = {section.get("source_id") for section in sections}
    for item in catalog:
        item["inventoried"] = item.get("source_id") in inventoried

    inventory = {
        "scene_id": scene_id,
        "work": scene.get("work"),
        "inventory_includes": includes,
        "assignment": {
            "literary_intent": scene.get("literary_intent"),
            "reader_learning": scene.get("reader_learning"),
            "reader_wonder": scene.get("reader_wonder"),
            "reader_withhold": scene.get("reader_withhold"),
            "summary": scene.get("summary"),
            "pov": scene.get("pov"),
            "transition": scene.get("transition"),
            "beats": beats,
            "dependencies": scene_dependencies(scene),
            "cast": scene_cast(scene),
        },
        "dependencies": dependencies,
        "cast": cast,
        "required_sources": sorted(required_sources),
        "source_catalog": catalog,
        "sections": sections,
        "worldstate": worldstate,
        "limitations": limitations,
        "excluded": excluded,
    }
    inventory["input_hash"] = inventory_hash(inventory, scene=scene, beats_doc=_load_beats_doc(scene, root))
    inventory["selector_contract"] = SELECTOR_CONTRACT
    return inventory


def inventory_hash(inventory: dict, *, scene: dict, beats_doc: dict) -> str:
    payload = {
        "scene": _scene_hash_payload(scene),
        "beats": beats_doc,
        "dependencies": inventory.get("dependencies", {}).get("declared"),
        "cast": inventory.get("cast", {}).get("declared"),
        "inventory_includes": inventory.get("inventory_includes") or [],
        "source_catalog": [
            {
                "source_id": item.get("source_id"),
                "name": item.get("name"),
                "kind": item.get("kind"),
            }
            for item in inventory.get("source_catalog") or []
        ],
        "sections": [
            {
                "source_id": section.get("source_id"),
                "section_id": section.get("section_id"),
                "text_hash": _sha256(str(section.get("text") or "")),
            }
            for section in inventory.get("sections") or []
        ],
        "worldstate": inventory.get("worldstate"),
        "required_sources": inventory.get("required_sources"),
        "continuity": [
            {
                "source_id": section.get("source_id"),
                "section_id": section.get("section_id"),
                "text_hash": _sha256(str(section.get("text") or "")),
            }
            for section in inventory.get("sections") or []
            if section.get("kind") in {"continuity", "condition"}
        ],
    }
    encoded = json.dumps(payload, sort_keys=True, ensure_ascii=False, default=str)
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def render_inventory(inventory: dict) -> str:
    import yaml

    return yaml.safe_dump(inventory, sort_keys=False, allow_unicode=True, width=10000)


def section_lookup(inventory: dict) -> dict[tuple[str, str], dict]:
    found: dict[tuple[str, str], dict] = {}
    for section in inventory.get("sections") or []:
        key = (str(section.get("source_id")), str(section.get("section_id")))
        found[key] = section
    return found


SELECTOR_CONTRACT = {
    "role": "Select and project fictional context for one scene. Do not write prose.",
    "optimize_for": "Sufficient relevant knowledge for believable storytelling, not the smallest prompt.",
    "must_return": [
        "selected source sections with rationale",
        "a coherent projected representation of the relevant fictional knowledge, with source references",
        "unresolved questions, contradictions, and temporal limitations when present",
    ],
    "must_preserve": [
        "established fictional facts",
        "meaningful limitations",
        "uncertainty",
        "temporal distinctions",
        "unresolved questions",
        "genuine contradictions",
        "relevant future knowledge when it serves foreshadowing or continuity",
    ],
    "must_distinguish": [
        "relevant established fictional knowledge",
        "relevant current narrative state",
        "immediate predecessor continuity",
        "enduring worldstate",
        "future narrative knowledge useful for intentional foreshadowing or continuity",
        "future narrative knowledge irrelevant to the current scene",
    ],
    "must_not": [
        "invent fictional facts",
        "silently resolve conflicts",
        "treat a withheld unanswered question as an established truth",
        "discard personality, relationship, behavioral, or historical character knowledge merely because beats omit it",
        "treat the declared cast as an exhaustive allowlist of who may appear",
        "treat a stored selection with unresolved requested_sources as final context",
        "present later-book developments as already true when worldstate cannot confirm them",
        "include irrelevant future knowledge merely because it can be labeled as not yet true",
        "enumerate later plot events that the current scene does not need",
        "include every resolved state entry or every observation category",
        "include unrelated observations from another temporal scope",
        "treat prior observations as mandatory beats",
        "present an unresolved implication as established fact",
        "repeat the same continuity merely because it appears in more than one observation category",
        "treat an ordinary unspecified matter as a prohibition against invention",
    ],
    "when_uncertain": "Retain meaningful established context rather than filtering aggressively. If future knowledge has no legitimate narrative purpose in this scene, exclude it.",
    "output": "YAML matching the context-selection contract: selected, projection, unresolved_questions, contradictions, temporal_limitations, and the inventory input_hash.",
}


def _scene_hash_payload(scene: dict) -> dict:
    return {key: value for key, value in scene.items() if key != "observed"}


def _required_sources(dependencies: dict, bios: set[str] | None = None) -> set[str]:
    required: set[str] = set()
    resolved = dependencies.get("resolved") or {}
    for kind in ("characters", "locations", "factions", "entities", "artifacts"):
        for item in resolved.get(kind) or []:
            if item.get("status") == "resolved" and item.get("source_id"):
                required.add(str(item["source_id"]))
    required.update(bios or [])
    return required


def _normalize_includes(include: list[str] | None) -> list[str]:
    found: list[str] = []
    for item in include or []:
        value = str(item).strip()
        if value and value not in found:
            found.append(value)
    return found


def _bio_catalog(root: Path, world: str) -> list[dict]:
    bios = root / "domain" / world / "world" / "bios"
    found: list[dict] = []
    if not bios.exists():
        return found
    for path in sorted(bios.rglob("*")):
        if path.suffix.lower() not in {".md", ".yaml", ".yml"} or not path.is_file() or is_archive(path):
            continue
        try:
            loaded = load_document(path)
        except (OSError, ValueError):
            continue
        if not isinstance(loaded, dict) or loaded.get("type") != "bio":
            continue
        source_id = str(loaded.get("id") or artifact_id(path, root))
        found.append(
            {
                "source_id": source_id,
                "name": loaded.get("name"),
                "kind": loaded.get("kind") or "character",
                "path": posix_rel(path, root),
            }
        )
    return found


def _resolve_includes(includes: list[str], catalog: list[dict]) -> tuple[set[str], list[str]]:
    by_id = {str(item.get("source_id")): item for item in catalog}
    by_name = {}
    for item in catalog:
        name = str(item.get("name") or "").strip().lower()
        if name:
            by_name.setdefault(name, []).append(item)
        stem = str(item.get("source_id") or "").rsplit("/", 1)[-1].lower()
        if stem:
            by_name.setdefault(stem, []).append(item)
    resolved: set[str] = set()
    errors: list[str] = []
    for identifier in includes:
        if identifier in by_id:
            resolved.add(identifier)
            continue
        matches = by_name.get(identifier.lower()) or []
        unique = {str(item.get("source_id")) for item in matches}
        if len(unique) == 1:
            resolved.add(next(iter(unique)))
            continue
        if len(unique) > 1:
            errors.append(f"inventory include {identifier!r} is ambiguous: {', '.join(sorted(unique))}")
            continue
        errors.append(f"inventory include {identifier!r} does not resolve to a biography")
    return resolved, errors


def _world_sections(root: Path, world: str) -> list[dict]:
    world_dir = root / "domain" / world / "world"
    found: list[dict] = []
    if not world_dir.exists():
        return found
    for path in sorted(world_dir.glob("*.md")):
        if not path.is_file() or is_archive(path):
            continue
        found.extend(_file_sections(path, root, kind=_article_kind(path)))
    return found


def _bio_sections(root: Path, world: str, allowed: set[str]) -> list[dict]:
    bios = root / "domain" / world / "world" / "bios"
    found: list[dict] = []
    if not bios.exists():
        return found
    for path in sorted(bios.rglob("*")):
        if path.suffix.lower() not in {".md", ".yaml", ".yml"} or not path.is_file() or is_archive(path):
            continue
        sections = _file_sections(path, root, kind="character")
        source_id = artifact_id(path, root)
        try:
            loaded = load_document(path)
        except (OSError, ValueError):
            loaded = {}
        if isinstance(loaded, dict) and isinstance(loaded.get("id"), str):
            source_id = loaded["id"]
        if source_id not in allowed:
            continue
        for section in sections:
            section["dependency_required"] = True
            section["temporal"] = _temporal_status(section.get("title") or "", section.get("text") or "")
        found.extend(sections)
    return found


def _bio_fact_sections(
    root: Path,
    world: str,
    allowed: set[str],
    scene: dict,
    scene_id: str,
) -> list[dict]:
    bios = root / "domain" / world / "world" / "bios"
    found: list[dict] = []
    if not bios.exists():
        return found
    scenes = scene_documents(root, str(scene.get("work") or ""))
    current = dict(scene)
    current.setdefault("id", scene_id)
    for path in sorted(bios.rglob("*")):
        if path.suffix.lower() not in {".md", ".yaml", ".yml"} or not path.is_file() or is_archive(path):
            continue
        try:
            loaded = load_document(path)
        except (OSError, ValueError):
            continue
        if not isinstance(loaded, dict):
            continue
        source_id = loaded.get("id") if isinstance(loaded.get("id"), str) else artifact_id(path, root)
        if source_id not in allowed:
            continue
        for index, claim in enumerate(loaded.get("facts") or [], start=1):
            if not isinstance(claim, dict):
                continue
            statement = str(claim.get("statement") or "").strip()
            if not statement:
                continue
            applicability = claim_applicability(claim, current, scenes)
            found.append(
                {
                    "source_id": source_id,
                    "section_id": f"fact-{index}",
                    "kind": "character-fact",
                    "title": statement,
                    "text": statement,
                    "path": posix_rel(path, root),
                    "temporal": applicability,
                    "true_in": claim.get("true_in"),
                    "stance": claim.get("stance"),
                    "dependency_required": True,
                }
            )
    return found


def _relationship_sections(root: Path, world: str, allowed_bios: set[str] | None = None) -> list[dict]:
    found: list[dict] = []
    for folder in (
        root / "domain" / world / "world" / "relationships",
        root / "domain" / world / "book1" / "knowledge" / "relationships",
    ):
        if not folder.exists():
            continue
        for path in sorted(folder.rglob("*")):
            if path.suffix.lower() not in {".md", ".yaml", ".yml"} or not path.is_file() or is_archive(path):
                continue
            try:
                loaded = load_document(path)
            except (OSError, ValueError):
                continue
            if not isinstance(loaded, dict) or loaded.get("type") != "relationship":
                continue
            endpoints = {str(item) for item in loaded.get("endpoints") or [] if str(item).strip()}
            if allowed_bios is not None and endpoints and not (endpoints & allowed_bios):
                continue
            text = str(loaded.get("claim") or "")
            found.append(
                {
                    "source_id": str(loaded.get("id") or artifact_id(path, root)),
                    "section_id": "claim",
                    "kind": "relationship",
                    "title": "Relationship",
                    "text": text,
                    "path": posix_rel(path, root),
                    "temporal": "unknown",
                }
            )
    return found


def _preceding_sections(root: Path, scene_id: str, scene_path: Path) -> list[dict]:
    if scene_path.name != "scene.yaml":
        return []
    scenes_dir = scene_path.parent.parent
    current_order = _slug_order(scene_path.parent.name)
    if current_order is None:
        return []
    found: list[dict] = []
    for scene_dir in sorted(scenes_dir.iterdir()):
        if not is_scene_directory(scene_dir):
            continue
        order = _slug_order(scene_dir.name)
        if order is None or order >= current_order:
            continue
        preceding_id = f"{scene_id.rsplit('/', 1)[0]}/{scene_dir.name}"
        try:
            preceding, _path = read_scene(preceding_id, root=root)
        except Exception:
            continue
        beats = _load_beats(preceding, root)
        lines = [f"Earlier scene: {scene_dir.name}."]
        for beat in beats:
            action = beat.get("action")
            if isinstance(action, str) and action.strip():
                lines.append(f"- {action.strip()}")
        found.append(
            {
                "source_id": preceding_id,
                "section_id": "preceding-events",
                "kind": "preceding",
                "title": f"Preceding events: {scene_dir.name}",
                "text": "\n".join(lines),
                "path": posix_rel(scene_dir / "scene.yaml", root),
                "temporal": "prior",
            }
        )
    return found


def _spine_sections(root: Path, scene: dict) -> list[dict]:
    work = scene.get("work")
    if not isinstance(work, str):
        return []
    spine_id = str(Path(work).parent / "spine").replace("\\", "/")
    path = resolve_optional(spine_id, root=root)
    if path is None:
        return []
    loaded = load_document(path)
    if not isinstance(loaded, dict):
        return []
    found = []
    for point in loaded.get("points") or []:
        if not isinstance(point, dict):
            continue
        order = point.get("order")
        title = str(point.get("title") or f"Point {order}")
        statement = str(point.get("statement") or "")
        serves = str(point.get("serves") or "")
        found.append(
            {
                "source_id": spine_id,
                "section_id": f"point-{order}",
                "kind": "spine",
                "title": title,
                "text": f"{title}: {statement} {serves}".strip(),
                "path": posix_rel(path, root),
                "temporal": "book-direction",
            }
        )
    return found


def _question_sections(root: Path, scene_id: str, scene: dict) -> list[dict]:
    work = scene.get("work")
    if not isinstance(work, str):
        return []
    work_dir = root / Path(work).parent
    folder = work_dir / "questions"
    found: list[dict] = []
    if not folder.exists():
        return found
    linked_ids = {
        item.get("question_id")
        for item in scene.get("reader_wonder") or []
        if isinstance(item, dict) and item.get("question_id")
    }
    for path in sorted(folder.rglob("*")):
        if path.suffix.lower() not in {".md", ".yaml", ".yml"} or not path.is_file() or is_archive(path):
            continue
        try:
            loaded = load_document(path)
        except (OSError, ValueError):
            continue
        if not isinstance(loaded, dict) or loaded.get("type") != "question":
            continue
        question_id = str(loaded.get("id") or artifact_id(path, root))
        events = loaded.get("events") or []
        linked = question_id in linked_ids or any(
            isinstance(event, dict) and event.get("scene_id") == scene_id for event in events
        )
        if not linked:
            continue
        text = loaded.get("text") or ""
        truth = loaded.get("world_truth") or ""
        lines = []
        if text:
            lines.append(f"Question: {text}")
        if truth:
            lines.append(f"Author answer: {truth}")
        else:
            lines.append("Author answer: not established.")
        found.append(
            {
                "source_id": question_id,
                "section_id": "question",
                "kind": "question",
                "title": str(text or question_id),
                "text": "\n".join(lines),
                "path": posix_rel(path, root),
                "temporal": "scene",
                "world_truth": truth or None,
            }
        )
    return found


def _file_sections(path: Path, root: Path, *, kind: str) -> list[dict]:
    text = path.read_text(encoding="utf-8")
    body = _markdown_body(text)
    source_id = artifact_id(path, root)
    try:
        loaded = load_document(path)
    except (OSError, ValueError):
        loaded = {}
    if isinstance(loaded, dict) and isinstance(loaded.get("id"), str):
        source_id = loaded["id"]
    found = []
    for title, section_text in _sections(body):
        key = re.sub(r"^\d+\.\s*", "", title).strip().lower()
        if key in SKIP_HEADINGS or title.lower() in SKIP_HEADINGS or key.startswith("clear up"):
            continue
        cleaned = section_text.strip()
        if not cleaned:
            continue
        found.append(
            {
                "source_id": source_id,
                "section_id": section_slug(title) or "opening",
                "kind": kind,
                "title": title,
                "text": cleaned,
                "path": posix_rel(path, root),
                "temporal": _temporal_status(title, cleaned),
            }
        )
    return found


def _temporal_status(title: str, text: str) -> str:
    blob = f"{title}\n{text}".lower()
    later = any(marker in blob for marker in LATER_MARKERS)
    opening = "beginning of book one" in blob or "at the start of book one" in blob or "start of book one" in blob
    if later and opening:
        return "mixed"
    if later:
        return "mixed"
    if opening:
        return "opening"
    return "persistent"


def _article_kind(path: Path) -> str:
    stem = path.stem.lower()
    if "magic" in stem:
        return "magic"
    if "geo" in stem:
        return "location"
    if "politic" in stem:
        return "faction"
    if path.name == "world.md":
        return "world"
    return "world"


def _load_beats(scene: dict, root: Path) -> list[dict]:
    doc = _load_beats_doc(scene, root)
    rows = []
    for beat in doc.get("beats") or []:
        if isinstance(beat, dict):
            rows.append(
                {
                    "order": beat.get("order"),
                    "action": beat.get("action"),
                    "participants": beat.get("participants"),
                    "information": beat.get("information"),
                }
            )
    return rows


def _load_beats_doc(scene: dict, root: Path) -> dict:
    beats_id = scene.get("beats_id")
    if not isinstance(beats_id, str):
        return {}
    path = resolve_optional(beats_id, root=root)
    if path is None:
        return {}
    loaded = load_document(path)
    return loaded if isinstance(loaded, dict) else {}


def _markdown_body(text: str) -> str:
    if text.startswith("---"):
        try:
            _meta, body = split_front_matter(text)
            return body
        except ValueError:
            return text
    return text


def _sections(body: str) -> list[tuple[str, str]]:
    sections: list[tuple[str, str]] = []
    title = "Opening"
    lines: list[str] = []
    for line in body.splitlines():
        heading = HEADING.match(line)
        if heading:
            if lines:
                sections.append((title, "\n".join(lines).strip()))
            title = heading.group(2).strip()
            lines = []
            continue
        lines.append(line)
    if lines:
        sections.append((title, "\n".join(lines).strip()))
    return sections


def _slug_order(slug: str) -> int | None:
    match = re.match(r"^(\d+)", slug)
    return int(match.group(1)) if match else None


def _world_name(scene_id: str) -> str | None:
    parts = scene_id.split("/")
    if len(parts) >= 2 and parts[0] == "domain":
        return parts[1]
    return None


def _sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()
