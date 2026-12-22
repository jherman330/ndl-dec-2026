"""Literary continuity sections derived from approved observations.

These sections are inventory inputs for context selection. They are not
novelist-facing infrastructure records.
"""

from __future__ import annotations

from pathlib import Path

from ndl.repo import load_document, posix_rel
from ndl.resolve import is_scene_directory, read_scene
from ndl.worldstate import resolve_state, scene_prose_hash

CONTINUITY_CATEGORIES = (
    ("events", "events", "Realized events"),
    ("immediate", "immediate_continuity", "Immediate scene-boundary circumstances"),
    ("temporary", "immediate_continuity", "Temporary conditions"),
    ("unresolved", "unresolved", "Unresolved implications"),
    ("relationships", "events", "Relationship manifestations"),
    ("new-details", "new_facts", "Newly introduced fictional details"),
    ("intentions", "character_knowledge", "Character intentions and knowledge"),
)


def continuity_sections(scene_id: str, *, root: Path) -> list[dict]:
    scene, scene_path = read_scene(scene_id, root=root)
    if scene_path.name != "scene.yaml":
        return []
    scope = scene.get("temporal_scope") if isinstance(scene.get("temporal_scope"), str) else None
    if not scope:
        return []
    preceding = _same_scope_preceding(scene_id, scene_path, scope, root)
    if not preceding:
        return []
    found: list[dict] = []
    immediate_id = preceding[-1]
    for other_id in preceding:
        observation = _approved_observation(other_id, root=root)
        if observation is None:
            continue
        categories = CONTINUITY_CATEGORIES if other_id == immediate_id else (
            ("unresolved", "unresolved", "Unresolved implications"),
            ("new-details", "new_facts", "Newly introduced fictional details"),
        )
        for section_id, field, title in categories:
            text = _category_text(observation, field, section_id, other_id, immediate=(other_id == immediate_id))
            if not text:
                continue
            from ndl.observe import current_observation_path, observation_id

            found.append(
                {
                    "source_id": observation_id(other_id),
                    "section_id": section_id,
                    "kind": "continuity",
                    "title": f"{title}: {other_id.rsplit('/', 1)[-1]}",
                    "text": text,
                    "path": posix_rel(current_observation_path(other_id, root=root), root),
                    "temporal": "prior",
                }
            )
    found.extend(_condition_sections(scene_id, scene, root=root))
    return found


def _condition_sections(scene_id: str, scene: dict, *, root: Path) -> list[dict]:
    resolved = resolve_state(scene_id, when="before", root=root, authoritative_only=True)
    if not resolved.get("authoritative"):
        return []
    relevant = _relevant_subjects(scene)
    grouped: dict[str, list[str]] = {}
    for item in resolved.get("entries") or []:
        subject = str(item.get("subject") or "")
        if relevant and subject not in relevant and subject not in {"world", "the-watch"}:
            continue
        fact = str(item.get("fact") or "").strip()
        if not fact:
            continue
        duration = item.get("duration") or "unknown"
        presence = item.get("presence") or "known"
        line = fact
        if presence in {"unknown", "absent"}:
            line = f"{fact} This condition is {presence}."
        if duration in {"temporary", "immediate"}:
            line = f"{line} This is a {duration} condition, not a permanent rule."
        grouped.setdefault(subject or "world", []).append(line)
    found = []
    book_id = scene_id.rsplit("/scenes/", 1)[0]
    for subject, lines in grouped.items():
        section_id = _section_token(subject)
        found.append(
            {
                "source_id": f"{book_id}/worldstate/resolved",
                "section_id": section_id,
                "kind": "condition",
                "title": f"Current conditions: {section_id}",
                "text": "Current conditions:\n" + "\n".join(f"- {line}" for line in lines),
                "path": f"{book_id}/worldstate/initial.yaml",
                "temporal": "current",
            }
        )
    return found


def _category_text(
    observation: dict,
    field: str,
    section_id: str,
    scene_id: str,
    *,
    immediate: bool,
) -> str:
    slug = scene_id.rsplit("/", 1)[-1]
    lines: list[str] = []
    if section_id == "temporary":
        for item in observation.get("immediate_continuity") or []:
            if isinstance(item, dict) and item.get("duration") == "temporary" and item.get("summary"):
                lines.append(str(item["summary"]).strip())
        for item in observation.get("worldstate_changes") or []:
            if isinstance(item, dict) and item.get("duration") == "temporary" and item.get("fact"):
                lines.append(str(item["fact"]).strip())
    elif section_id == "relationships":
        for item in observation.get("events") or []:
            summary = str(item.get("summary") or "")
            if isinstance(item, dict) and summary and _looks_relational(summary):
                lines.append(summary.strip())
    elif section_id == "intentions":
        for item in observation.get("character_knowledge") or []:
            if not isinstance(item, dict):
                continue
            claim = str(item.get("claim") or "").strip()
            stance = item.get("stance")
            if not claim:
                continue
            if stance == "intention":
                lines.append(f"Intention, not yet a completed fact: {claim}")
            elif stance in {"belief", "inference"}:
                lines.append(f"A character's {stance}, not established world fact: {claim}")
            else:
                lines.append(claim)
        for item in observation.get("immediate_continuity") or []:
            summary = str(item.get("summary") or "")
            if isinstance(item, dict) and summary and "wash" in summary.lower():
                lines.append(summary.strip())
    elif field == "events":
        for item in observation.get("events") or []:
            if isinstance(item, dict) and item.get("summary"):
                lines.append(str(item["summary"]).strip())
    elif field == "immediate_continuity":
        for item in observation.get("immediate_continuity") or []:
            if isinstance(item, dict) and item.get("summary"):
                lines.append(str(item["summary"]).strip())
    elif field == "unresolved":
        for item in observation.get("unresolved") or []:
            if isinstance(item, dict) and item.get("question"):
                lines.append(str(item["question"]).strip())
    elif field == "new_facts":
        for item in observation.get("new_facts") or []:
            if isinstance(item, dict) and item.get("statement"):
                lines.append(str(item["statement"]).strip())
    if not lines:
        return ""
    heading = (
        f"From the immediately preceding scene {slug}:"
        if immediate
        else f"Still relevant from earlier scene {slug}:"
    )
    body = "\n".join(f"- {line}" for line in lines)
    note = ""
    if section_id == "unresolved":
        note = (
            "\nThese matters remain unspecified. They are not established facts. "
            "You may develop them if the scene needs it, consistent with established fictional truths "
            "and the scene's authorial intent. Do not present them as already settled."
        )
    if section_id in {"events", "immediate"}:
        note = (
            "\nThese are prior circumstances and creative opportunities. "
            "They are not mandatory beats for the next scene."
        )
    return f"{heading}\n{body}{note}"


RESERVED_MARKERS = (
    "is open",
    "stays open",
    "remain open",
    "remains open",
    "not locked",
)


def is_author_reserved(text: str) -> bool:
    blob = text.lower()
    return any(marker in blob for marker in RESERVED_MARKERS)


def consolidate_continuity_entries(entries: list[dict]) -> list[dict]:
    continuity = [item for item in entries if item.get("kind") == "continuity"]
    if len(continuity) <= 1:
        return entries
    circumstances: list[str] = []
    unspecified: list[str] = []
    sources: list[dict] = []
    seen_sources: set[tuple[str, str]] = set()
    for item in continuity:
        section_ids = {
            str(source.get("section_id") or "")
            for source in item.get("sources") or []
            if isinstance(source, dict)
        }
        lines = _projection_lines(str(item.get("text") or ""))
        if "unresolved" in section_ids:
            unspecified.extend(lines)
        else:
            circumstances.extend(lines)
        for source in item.get("sources") or []:
            if not isinstance(source, dict):
                continue
            key = (str(source.get("source_id") or ""), str(source.get("section_id") or ""))
            if key in seen_sources or not key[0] or not key[1]:
                continue
            seen_sources.add(key)
            sources.append({"source_id": key[0], "section_id": key[1]})
    circumstances = _merge_related(_dedupe_lines(circumstances))
    unspecified = _dedupe_lines(unspecified)
    blocks = []
    if circumstances:
        blocks.append("Preceding circumstances:")
        blocks.extend(f"- {line}" for line in circumstances)
        blocks.append(
            "These are prior circumstances and creative opportunities. "
            "They are not mandatory beats for the next scene."
        )
    if unspecified:
        blocks.append("Still unspecified:")
        blocks.extend(f"- {line}" for line in unspecified)
        blocks.append(
            "These matters remain unspecified. They are not established facts. "
            "You may develop them if the scene needs it, consistent with established fictional truths "
            "and the scene's authorial intent. Do not present them as already settled."
        )
    if not blocks:
        return [item for item in entries if item.get("kind") != "continuity"]
    consolidated = {
        "kind": "continuity",
        "text": "\n".join(blocks),
        "sources": sources,
    }
    found = []
    inserted = False
    for item in entries:
        if item.get("kind") == "continuity":
            if not inserted:
                found.append(consolidated)
                inserted = True
            continue
        found.append(item)
    return found


def _projection_lines(text: str) -> list[str]:
    skip_prefixes = (
        "from the immediately preceding scene",
        "still relevant from earlier scene",
        "these are prior circumstances",
        "these matters are not established",
        "these matters remain unspecified",
        "preceding circumstances:",
        "still unspecified:",
    )
    lines = []
    for raw in text.splitlines():
        line = raw.strip()
        if line.startswith("- "):
            line = line[2:].strip()
        if not line:
            continue
        lowered = line.lower()
        if any(lowered.startswith(prefix) for prefix in skip_prefixes):
            continue
        lines.append(line)
    return lines


def _dedupe_lines(lines: list[str]) -> list[str]:
    kept: list[str] = []
    for line in lines:
        replaced = False
        drop = False
        for index, existing in enumerate(kept):
            if not _similar(line, existing):
                continue
            if len(line) > len(existing):
                kept[index] = line
                replaced = True
            else:
                drop = True
            break
        if not drop and not replaced:
            kept.append(line)
    return kept


TOPIC_MARKERS = (
    ("kit", ("pack",)),
    ("race", ("race", "pots")),
    ("steer", ("steer", "steers", "haired")),
    ("tonight", ("tonight", "wash", "washes")),
)


def _topic(line: str) -> str | None:
    blob = line.lower()
    for name, markers in TOPIC_MARKERS:
        if any(marker in blob for marker in markers):
            return name
    return None


def _merge_related(lines: list[str]) -> list[str]:
    merged: list[str] = []
    used: set[int] = set()
    for index, line in enumerate(lines):
        if index in used:
            continue
        topic = _topic(line)
        group = [line]
        if topic:
            for other_index, other in enumerate(lines[index + 1 :], start=index + 1):
                if other_index in used:
                    continue
                if _topic(other) == topic:
                    group.append(other)
                    used.add(other_index)
        used.add(index)
        merged.append(" ".join(group) if len(group) > 1 else line)
    return merged


def _similar(left: str, right: str) -> bool:
    left_tokens = _tokens(left)
    right_tokens = _tokens(right)
    if not left_tokens or not right_tokens:
        return left.strip().lower() == right.strip().lower()
    overlap = len(left_tokens & right_tokens) / min(len(left_tokens), len(right_tokens))
    return overlap >= 0.62


def _tokens(text: str) -> set[str]:
    cleaned = "".join(char.lower() if char.isalnum() or char.isspace() else " " for char in text)
    stop = {
        "the",
        "and",
        "for",
        "that",
        "with",
        "from",
        "this",
        "she",
        "her",
        "his",
        "him",
        "they",
        "them",
        "has",
        "have",
        "had",
        "was",
        "were",
        "are",
        "not",
        "until",
    }
    return {token for token in cleaned.split() if len(token) > 2 and token not in stop}


def _looks_relational(summary: str) -> bool:
    blob = summary.lower()
    return any(
        token in blob
        for token in ("steer", "partner", "know the captain", "familiar", "hand it is", "assists")
    )


def _approved_observation(scene_id: str, *, root: Path) -> dict | None:
    from ndl.approve import observation_is_approved, prose_is_approved
    from ndl.observe import current_observation_path

    if not prose_is_approved(scene_id, root=root) or not observation_is_approved(scene_id, root=root):
        return None
    try:
        path = current_observation_path(scene_id, root=root)
    except Exception:
        return None
    if not path.is_file():
        return None
    loaded = load_document(path)
    if not isinstance(loaded, dict):
        return None
    current = scene_prose_hash(scene_id, root=root)
    if current and loaded.get("prose_hash") != current:
        return None
    return loaded


def _same_scope_preceding(scene_id: str, scene_path: Path, scope: str, root: Path) -> list[str]:
    scenes_dir = scene_path.parent.parent
    current_order = _slug_order(scene_path.parent.name)
    declared = None
    try:
        scene, _path = read_scene(scene_id, root=root)
        declared = scene.get("order") if isinstance(scene.get("order"), int) else None
    except Exception:
        declared = None
    if declared is not None:
        current_order = declared
    if current_order is None:
        return []
    found: list[tuple[int, str]] = []
    book_id = scene_id.rsplit("/scenes/", 1)[0]
    for scene_dir in scenes_dir.iterdir():
        if not is_scene_directory(scene_dir):
            continue
        other_id = f"{book_id}/scenes/{scene_dir.name}"
        if other_id == scene_id:
            continue
        try:
            other, _path = read_scene(other_id, root=root)
        except Exception:
            continue
        other_scope = other.get("temporal_scope") if isinstance(other.get("temporal_scope"), str) else None
        if other_scope != scope:
            continue
        order = other.get("order") if isinstance(other.get("order"), int) else _slug_order(scene_dir.name)
        if order is None or order >= current_order:
            continue
        found.append((order, other_id))
    found.sort()
    return [item[1] for item in found]


def _relevant_subjects(scene: dict) -> set[str]:
    subjects: set[str] = set()
    dependencies = scene.get("dependencies") or {}
    for key in ("characters", "locations", "factions", "entities"):
        for item in dependencies.get(key) or []:
            if isinstance(item, str):
                subjects.add(item)
    cast = scene.get("cast") or {}
    for key in ("appearing", "impacting"):
        for item in cast.get(key) or []:
            if isinstance(item, dict) and isinstance(item.get("id"), str):
                subjects.add(item["id"])
    return subjects


def _section_token(subject: str) -> str:
    return subject.rsplit("/", 1)[-1].replace(" ", "-")


def _slug_order(slug: str) -> int | None:
    digits = []
    for char in slug:
        if char.isdigit():
            digits.append(char)
        else:
            break
    return int("".join(digits)) if digits else None
