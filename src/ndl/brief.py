"""Assemble the creative brief supplied to the prose-authoring agent."""

from __future__ import annotations

from pathlib import Path

import yaml

from ndl.classify import classify_scene_knowledge
from ndl.context import gather_fictional_context, render_context_entries
from ndl.continuity import consolidate_continuity_entries, is_author_reserved
from ndl.inventory import build_inventory
from ndl.repo import load_document, repo_root
from ndl.resolve import (
    ResolveError,
    prescribed_heatmap_path,
    read_prose,
    read_scene,
    resolve,
    resolve_optional,
)
from ndl.selection import load_current_selection, render_projection
from ndl.temporal import filter_projection_text, future_needles

NOVELIST_ASSIGNMENT = """You are the novelist responsible for bringing the following scene to life as part of a high-fantasy novel.

The supplied context establishes the fictional world, its characters, the events of the scene and the intended reader experience.

Use this material as the foundation for your storytelling. Exercise your own literary judgment in determining the scene's length, rhythm, imagery, descriptions, dialogue and execution.

Bring imaginative value to the scene beyond the events explicitly described. You may invent appropriate details, observations, interactions and manifestations of the fictional world that enrich the story and remain consistent with established fictional truths.

The narrative specifications describe intended outcomes and fictional events. They are not an outline to translate mechanically into prose.

The scene's reader learning, wonder and withholding guidance describe the intended relationship between the reader and the story. The author may know more than the reader. Withholding a truth does not prohibit depicting its observable manifestations or allowing the reader to draw inferences.

The prescribed heatmap describes the intended narrative texture and reader experience. Use it as literary guidance.

Follow the literary voice guidance and preserve explicitly required text.

Write the complete scene as it would appear in a finished novel.

Tell the story naturally, with imagination and confidence.

Return only the finished prose."""

HEATMAP_GUIDANCE = (
    "These scores describe intended narrative texture and reader experience. "
    "They are literary guidance, not numerical quotas, length limits, or restrictions on characterization, description, or invention."
)

DIMENSION_LABELS = {
    "pacing": "Pacing",
    "action_intensity": "Action intensity",
    "dramatic_tension": "Dramatic tension",
    "emotional_intensity": "Emotional intensity",
    "character_development": "Character development",
    "character_revelation": "Character revelation",
    "worldbuilding": "Worldbuilding",
    "mystery_and_intrigue": "Mystery and intrigue",
    "stakes": "Stakes",
    "humor_and_levity": "Humor and levity",
    "narrative_progression": "Narrative progression",
    "wonder_and_awe": "Wonder and awe",
    "intimacy": "Intimacy",
    "discovery": "Discovery",
}


def assemble_brief(scene_id: str, *, revision: bool = False, root: Path | None = None) -> dict:
    root = root or repo_root()
    try:
        scene, _scene_path = read_scene(scene_id, root=root)
    except ResolveError as exc:
        raise ValueError(str(exc)) from exc

    included: list[str] = []
    excluded: list[str] = []
    brief: dict = {
        "scene_id": scene_id,
        "mode": "revision" if revision else "fresh",
    }

    work_id = scene.get("work")
    world = _world_name(scene_id)
    if isinstance(scene.get("act_id"), str):
        brief["act"] = _direction(root, scene["act_id"], "premise")
        included.append(scene["act_id"])
    else:
        excluded.append("act: none assigned")
    if isinstance(scene.get("sequence_id"), str):
        brief["sequence"] = _direction(root, scene["sequence_id"], "objective")
        included.append(scene["sequence_id"])
    else:
        excluded.append("sequence: none assigned")

    for key in (
        "literary_intent",
        "reader_learning",
        "reader_wonder",
        "reader_withhold",
        "required_text",
        "author_requirements",
        "withhold",
        "transition",
        "pov",
    ):
        if key in scene:
            brief[key] = scene[key]
            included.append(f"scene.{key}")
        else:
            excluded.append(f"scene.{key}: absent")

    excluded.append("scene.summary: navigation metadata, not creative direction; it may still be used as a retrieval key")
    excluded.append("scene.observed: observed reader experience, not intended direction")

    original_fiction = _is_original_fiction(scene_id)
    inventory = None
    classification = None
    selection_state = None
    if original_fiction:
        selection_state = load_current_selection(scene_id, root=root)
        inventory = selection_state.get("inventory") or build_inventory(scene_id, root=root)
        classification = classify_scene_knowledge(scene if isinstance(scene, dict) else {}, inventory)
        brief["knowledge_classification"] = classification
        included.append("knowledge_classification")
        fictional_truth = _classified_fictional_truth(classification, root, scene_id, scene if isinstance(scene, dict) else {})
    else:
        fictional_truth = _fictional_truth(root, scene_id, scene if isinstance(scene, dict) else {})
    if fictional_truth:
        brief["fictional_truth"] = fictional_truth
        included.append("fictional_truth")
    else:
        excluded.append("fictional_truth: none recorded for this scene")

    beats_id = scene.get("beats_id")
    beats_doc: dict = {}
    if isinstance(beats_id, str):
        loaded_beats = load_document(resolve(beats_id, root=root))
        beats_doc = loaded_beats if isinstance(loaded_beats, dict) else {}
        brief["beats"] = _beat_brief(beats_doc)
        included.append(beats_id)
    else:
        excluded.append("beats: none linked")

    heatmap_path = prescribed_heatmap_path(scene_id, root=root)
    if heatmap_path is not None:
        heatmap = load_document(heatmap_path)
        brief["heatmap"] = _heatmap_brief(heatmap if isinstance(heatmap, dict) else {})
        included.append(str(heatmap.get("id") if isinstance(heatmap, dict) else heatmap_path))
    else:
        excluded.append("heatmap: none")

    voice_id = f"domain/{world}/voice" if world else None
    voice_path = root / "domain" / world / "voice.md" if world else None
    if voice_path and voice_path.exists():
        brief["voice"] = _voice_guidance(voice_path.read_text(encoding="utf-8"))
        included.append(voice_id or str(voice_path))
    else:
        excluded.append("voice: not found")

    if original_fiction:
        context, selection_state = _selected_fictional_context(
            scene_id,
            inventory or {},
            classification or {},
            root=root,
            selection_state=selection_state,
        )
    else:
        context = gather_fictional_context(
            scene_id,
            scene if isinstance(scene, dict) else {},
            brief.get("beats") or [],
            root=root,
        )
    brief["fictional_context"] = context
    brief["selection"] = selection_state
    for source in context.get("sources") or []:
        included.append(str(source.get("source")))
    excluded.extend(context.get("excluded") or [])
    excluded.append("evaluations: evaluator instructions are not authoring context")
    if revision:
        brief["previous_prose"] = read_prose(scene_id, root=root)
        included.append("scene.body")
    else:
        excluded.append("previous prose: omitted on a fresh generation")

    brief["included"] = included
    brief["excluded"] = excluded
    brief["voice_loaded"] = "voice" in brief
    brief["previous_prose_included"] = revision
    brief["author_knows_fictional_truth"] = bool(
        brief.get("beats")
        or brief.get("fictional_truth")
        or brief.get("reader_withhold")
        or context.get("entries")
        or (classification or {}).get("unresolved_questions")
        or (classification or {}).get("contradictions")
    )
    brief["creative_prompt"] = render_creative_prompt(brief)
    return brief


def render_brief(brief: dict) -> str:
    if _is_original_fiction(brief.get("scene_id")):
        return brief.get("creative_prompt") or render_creative_prompt(brief)
    return _render_legacy_brief(brief)


def render_inspection(brief: dict) -> str:
    context = brief.get("fictional_context") or {}
    selection = brief.get("selection") or {}
    classification = brief.get("knowledge_classification") or {}
    inspection = {
        "mode": brief.get("mode"),
        "included": brief.get("included"),
        "excluded": brief.get("excluded"),
        "voice_loaded": brief.get("voice_loaded"),
        "previous_prose_included": brief.get("previous_prose_included"),
        "author_knows_fictional_truth": brief.get("author_knows_fictional_truth"),
        "dependencies": context.get("dependencies"),
        "selection_status": selection.get("status"),
        "selection_fresh": selection.get("fresh"),
        "selection_path": selection.get("path"),
        "input_hash": selection.get("input_hash"),
        "recorded_hash": selection.get("recorded_hash"),
        "context_sources": context.get("sources") or [],
        "projection": context.get("projection") or [],
        "classification_mismatches": classification.get("classification_mismatches") or [],
        "unresolved_questions": classification.get("unresolved_questions") or context.get("unresolved_questions") or [],
        "contradictions": classification.get("contradictions") or context.get("conflicts") or [],
        "temporal_limitations": context.get("temporal_limitations") or [],
        "worldstate": context.get("worldstate"),
        "conflicts": context.get("conflicts") or [],
        "limitations": context.get("limitations") or [],
        "temporal_limitations": context.get("temporal_limitations") or [],
        "provenance_note": (
            "Deterministic provenance validation checks identifiers and source links. "
            "It does not prove semantic factual accuracy."
        ),
    }
    if context.get("matched_names") is not None:
        inspection["matched_names"] = context.get("matched_names") or []
        inspection["matched_places"] = context.get("matched_places") or []
        inspection["query_terms"] = context.get("query_terms") or []
    return yaml.safe_dump(inspection, sort_keys=False, allow_unicode=True, width=10000)


def render_creative_prompt(brief: dict) -> str:
    sections = [
        ("Authoring assignment", NOVELIST_ASSIGNMENT),
        ("Relevant fictional context", _render_fictional_context(brief)),
        ("Scene literary intent", _render_intent(brief)),
        ("Intended reader experience", _render_reader_experience(brief)),
        ("Narrative beats", _render_beats(brief)),
        ("Intended narrative texture", _render_heatmap(brief)),
        ("Literary voice", (brief.get("voice") or "No literary voice file was found.").strip()),
    ]
    requirements = _render_requirements(brief)
    if requirements:
        sections.append(("Explicit author requirements and required text", requirements))
    if brief.get("mode") == "revision" and brief.get("previous_prose"):
        sections.append(("Current prose for revision", str(brief["previous_prose"]).strip()))
    parts = []
    for index, (title, body) in enumerate(sections, start=1):
        parts.append(f"{index}. {title}\n\n{body.strip()}")
    return "\n\n".join(parts).strip() + "\n"


def _render_legacy_brief(brief: dict) -> str:
    payload = {
        key: value
        for key, value in brief.items()
        if key not in {"included", "excluded", "fictional_context", "creative_prompt"}
    }
    inspection = {
        "mode": brief.get("mode"),
        "included": brief.get("included"),
        "excluded": brief.get("excluded"),
        "voice_loaded": brief.get("voice_loaded"),
        "previous_prose_included": brief.get("previous_prose_included"),
        "author_knows_fictional_truth": brief.get("author_knows_fictional_truth"),
    }
    return (
        yaml.safe_dump(payload, sort_keys=False, allow_unicode=True, width=10000).rstrip()
        + "\n\n# Inspection\n"
        + yaml.safe_dump(inspection, sort_keys=False, allow_unicode=True, width=10000)
    )


def _is_original_fiction(scene_id: object) -> bool:
    return isinstance(scene_id, str) and scene_id.startswith("domain/")


def _render_fictional_context(brief: dict) -> str:
    context = brief.get("fictional_context") or {}
    classification = brief.get("knowledge_classification") or {}
    blocks = [render_context_entries(context.get("entries") or [])]
    truths = brief.get("fictional_truth") or []
    if truths:
        lines = ["Author knowledge, including truths the reader is not yet meant to know:"]
        for item in truths:
            if isinstance(item, dict) and item.get("truth"):
                lines.append(f"- {item['truth']}")
        blocks.append("\n".join(lines))
    unresolved = classification.get("unresolved_questions") or context.get("unresolved_questions") or []
    withhold = {
        str(item)
        for item in (brief.get("reader_withhold") or brief.get("withhold") or [])
        if isinstance(item, str)
    }
    continuity_text = " ".join(
        str(item.get("text") or "")
        for item in context.get("entries") or []
        if isinstance(item, dict) and item.get("kind") == "continuity"
    ).lower()
    reserved = [
        item
        for item in unresolved
        if is_author_reserved(str(item)) or str(item) in withhold
    ]
    ordinary = [
        item
        for item in unresolved
        if item not in reserved and str(item).lower() not in continuity_text
    ]
    if reserved:
        blocks.append(
            "Author-reserved decisions. These remain open for the author. Do not close them on the page:\n"
            + "\n".join(f"- {item}" for item in reserved)
        )
    if ordinary:
        blocks.append(
            "Unspecified matters. These are not established facts. "
            "You may invent appropriate details and develop unresolved circumstances "
            "consistent with established fictional truths and this scene's authorial intent. "
            "Do not present them as already settled:\n"
            + "\n".join(f"- {item}" for item in ordinary)
        )
    contradictions = classification.get("contradictions") or context.get("conflicts") or []
    if contradictions:
        blocks.append(
            "Unresolved distinctions. Preserve the conflict; do not silently choose one source:\n"
            + "\n".join(f"- {item}" for item in contradictions)
        )
    return "\n\n".join(block for block in blocks if block).strip()


def _render_intent(brief: dict) -> str:
    intent = brief.get("literary_intent")
    if isinstance(intent, str) and intent.strip():
        return " ".join(intent.split())
    return "No literary intent was recorded."


def _render_reader_experience(brief: dict) -> str:
    lines: list[str] = []
    learning = brief.get("reader_learning") or []
    if learning:
        lines.append("The reader should come to understand:")
        lines.extend(f"- {item}" for item in learning)
    wonder = brief.get("reader_wonder") or []
    if wonder:
        lines.append("The reader may wonder:")
        for item in wonder:
            if isinstance(item, dict):
                text = item.get("text") or item.get("question_id")
                if text:
                    lines.append(f"- {text}")
            else:
                lines.append(f"- {item}")
    withhold = brief.get("reader_withhold") or brief.get("withhold") or []
    if withhold:
        lines.append(
            "The following truths should not yet be explicitly revealed to the reader. "
            "You still know them. Withholding a truth does not prohibit depicting its observable manifestations."
        )
        lines.extend(f"- {item}" for item in withhold)
    if brief.get("pov"):
        lines.append(f"Point of view: {brief['pov']}")
    if brief.get("transition"):
        lines.append(f"Transition: {brief['transition']}")
    return "\n".join(lines) if lines else "No reader-experience fields were recorded."


def _render_beats(brief: dict) -> str:
    beats = brief.get("beats") or []
    if not beats:
        return "No beats were recorded."
    lines = []
    for beat in beats:
        order = beat.get("order")
        action = beat.get("action") or ""
        lines.append(f"{order}. {action}".strip())
        for key in ("participants", "information", "emotional_change", "state_change"):
            if beat.get(key):
                lines.append(f"   {key.replace('_', ' ')}: {beat[key]}")
    return "\n".join(lines)


def _render_heatmap(brief: dict) -> str:
    heatmap = brief.get("heatmap") or {}
    scores = heatmap.get("scores") or []
    lines = [HEATMAP_GUIDANCE]
    for score in scores:
        if not isinstance(score, dict):
            continue
        dimension = str(score.get("dimension") or "")
        value = score.get("value")
        label = DIMENSION_LABELS.get(dimension, dimension.replace("_", " "))
        lines.append(f"- {label}: {value} ({_texture_gloss(value)})")
    return "\n".join(lines)


def _texture_gloss(value: object) -> str:
    try:
        number = int(value)
    except (TypeError, ValueError):
        return "unspecified"
    if number <= 0:
        return "little or no emphasis"
    if number <= 2:
        return "low emphasis"
    if number <= 4:
        return "moderate emphasis"
    if number <= 6:
        return "clear emphasis"
    if number <= 8:
        return "strong emphasis"
    return "dominant emphasis"


def _render_requirements(brief: dict) -> str:
    lines: list[str] = []
    required = brief.get("required_text") or {}
    if isinstance(required, dict):
        for key, value in required.items():
            if isinstance(value, str) and value.strip():
                lines.append(f"{key.replace('_', ' ')}: {value}")
            elif isinstance(value, list):
                lines.append(f"{key.replace('_', ' ')}:")
                lines.extend(f"- {item}" for item in value)
    requirements = brief.get("author_requirements") or []
    if isinstance(requirements, str) and requirements.strip():
        lines.append(requirements.strip())
    elif isinstance(requirements, list):
        lines.extend(str(item) for item in requirements if str(item).strip())
    return "\n".join(lines)


def _world_name(scene_id: str) -> str | None:
    parts = scene_id.split("/")
    if len(parts) >= 2 and parts[0] == "domain":
        return parts[1]
    return None


def _direction(root: Path, identifier: str, field: str) -> str | None:
    path = resolve_optional(identifier, root=root)
    if path is None:
        return None
    loaded = load_document(path)
    if isinstance(loaded, dict):
        value = loaded.get(field)
        return value if isinstance(value, str) else None
    return None


def _beat_brief(doc: dict) -> list[dict]:
    rows = []
    for beat in doc.get("beats") or []:
        if not isinstance(beat, dict):
            continue
        row = {"order": beat.get("order"), "action": beat.get("action")}
        for key in ("participants", "information", "emotional_change", "state_change", "flexibility"):
            if beat.get(key):
                row[key] = beat[key]
        rows.append(row)
    return rows


def _heatmap_brief(doc: dict) -> dict:
    scores = []
    for score in doc.get("scores") or []:
        if isinstance(score, dict):
            scores.append({"dimension": score.get("dimension"), "value": score.get("value")})
    return {"intent": doc.get("intent"), "rubric": doc.get("rubric"), "scores": scores}


def _voice_guidance(text: str) -> str:
    marker = "## 1. Overall voice"
    if marker in text:
        return text[text.index(marker) :].strip()
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) == 3:
            return parts[2].strip()
    return text.strip()


def _selected_fictional_context(
    scene_id: str,
    inventory: dict,
    classification: dict,
    *,
    root: Path,
    selection_state: dict | None = None,
) -> tuple[dict, dict]:
    selection_state = selection_state or load_current_selection(scene_id, root=root)
    temporal = list((inventory.get("worldstate") or {}).get("limitations") or [])
    mixed = [
        f"{section.get('source_id')}#{section.get('section_id')} mixes persistent knowledge with later developments."
        for section in inventory.get("sections") or []
        if section.get("temporal") == "mixed" and section.get("kind") == "character"
    ]
    if mixed and not (inventory.get("worldstate") or {}).get("available"):
        temporal.append(
            "Biography sections include later developments. No worldstate marks which of those events have already happened."
        )
    context = {
        "entries": [],
        "projection": [],
        "conflicts": list(classification.get("contradictions") or []),
        "unresolved_questions": list(classification.get("unresolved_questions") or []),
        "temporal_limitations": temporal,
        "limitations": list(inventory.get("limitations") or []) + list(selection_state.get("limitations") or []),
        "sources": [],
        "excluded": list(inventory.get("excluded") or []),
        "dependencies": inventory.get("dependencies"),
        "worldstate": {
            "available": (inventory.get("worldstate") or {}).get("available"),
            "as_of": (inventory.get("worldstate") or {}).get("as_of"),
            "limitations": (inventory.get("worldstate") or {}).get("limitations") or [],
        },
    }
    record = selection_state.get("record")
    if selection_state.get("fresh") and isinstance(record, dict):
        entries = _temporally_project(
            consolidate_continuity_entries(render_projection(record)),
            inventory,
        )
        context["entries"] = entries
        context["projection"] = [
            {
                "kind": item.get("kind"),
                "text": item.get("text"),
                "sources": item.get("sources"),
            }
            for item in entries
        ]
        for item in record.get("selected") or []:
            if isinstance(item, dict):
                context["sources"].append(
                    {
                        "source": f"{item.get('source_id')}#{item.get('section_id')}",
                        "reason": item.get("rationale"),
                        "kind": "selected",
                    }
                )
        for item in record.get("unresolved_questions") or []:
            if item not in context["unresolved_questions"]:
                context["unresolved_questions"].append(item)
        for item in record.get("contradictions") or []:
            if item not in context["conflicts"]:
                context["conflicts"].append(item)
        for item in record.get("temporal_limitations") or []:
            if item not in context["temporal_limitations"]:
                context["temporal_limitations"].append(item)
        context["limitations"].append(
            "Projected context is a derived representation. Provenance links identify sources; they do not prove semantic accuracy."
        )
    else:
        context["limitations"].append(
            "No current valid context selection was available, so projected fictional context was not assembled."
        )
        context["entries"] = []
    return context, selection_state


def _temporally_project(entries: list[dict], inventory: dict) -> list[dict]:
    needles = future_needles(inventory.get("sections") or [])
    projected: list[dict] = []
    for item in entries:
        text = filter_projection_text(str(item.get("text") or ""), needles)
        if not text:
            continue
        projected.append({**item, "text": text})
    opening = [
        section
        for section in inventory.get("sections") or []
        if section.get("kind") == "character-fact" and section.get("temporal") == "opening"
    ]
    existing = " ".join(str(item.get("text") or "") for item in projected).lower()
    for section in opening:
        statement = str(section.get("text") or "").strip()
        if not statement or statement.lower() in existing:
            continue
        projected.append(
            {
                "kind": "character",
                "text": statement,
                "sources": [
                    {
                        "source_id": section.get("source_id"),
                        "section_id": section.get("section_id"),
                    }
                ],
            }
        )
        existing += " " + statement.lower()
    contributions = [
        section
        for section in inventory.get("sections") or []
        if section.get("kind") == "contribution" and section.get("temporal") == "opening"
    ]
    for section in contributions:
        statement = str(section.get("text") or "").strip()
        if not statement or statement.lower() in existing:
            continue
        projected.append(
            {
                "kind": "contribution",
                "text": statement,
                "sources": [
                    {
                        "source_id": section.get("source_id"),
                        "section_id": section.get("section_id"),
                    }
                ],
            }
        )
        existing += " " + statement.lower()
    worldstate = inventory.get("worldstate") or {}
    if worldstate.get("available"):
        for entry in worldstate.get("entries") or []:
            fact = str(entry.get("fact") or "").strip()
            if not fact or fact.lower() in existing:
                continue
            projected.append(
                {
                    "kind": "condition",
                    "text": fact,
                    "sources": [{"source_id": entry.get("source") or "worldstate", "section_id": "resolved"}],
                }
            )
            existing += " " + fact.lower()
    return projected


def _classified_fictional_truth(classification: dict, root: Path, scene_id: str, scene: dict) -> list[dict]:
    truths: list[dict] = []
    seen: set[str] = set()
    for item in classification.get("withheld_truths") or []:
        if isinstance(item, str) and item.strip() and item not in seen:
            truths.append({"source": "classified.withheld_truth", "truth": item})
            seen.add(item)
    for question in _scene_questions(root, scene_id, scene):
        truth = question.get("world_truth")
        question_id = question.get("id")
        if isinstance(truth, str) and truth.strip() and truth not in seen:
            truths.append({"source": question_id, "truth": truth})
            seen.add(truth)
    return truths


def _fictional_truth(root: Path, scene_id: str, scene: dict) -> list[dict]:
    truths: list[dict] = []
    seen: set[str] = set()
    for item in scene.get("reader_withhold") or []:
        if isinstance(item, str) and item.strip() and item not in seen:
            truths.append({"source": "scene.reader_withhold", "truth": item})
            seen.add(item)
    for question in _scene_questions(root, scene_id, scene):
        truth = question.get("world_truth")
        question_id = question.get("id")
        if isinstance(truth, str) and truth.strip() and truth not in seen:
            truths.append({"source": question_id, "truth": truth})
            seen.add(truth)
    return truths


def _scene_questions(root: Path, scene_id: str, scene: dict) -> list[dict]:
    found: list[dict] = []
    seen: set[str] = set()
    for item in scene.get("reader_wonder") or []:
        if isinstance(item, dict) and isinstance(item.get("question_id"), str):
            question = _load_question(root, item["question_id"])
            if question and question.get("id") not in seen:
                found.append(question)
                seen.add(str(question.get("id")))
    work = scene.get("work")
    if isinstance(work, str):
        for path in _question_paths(root, work):
            try:
                loaded = load_document(path)
            except (OSError, ValueError, yaml.YAMLError):
                continue
            if not isinstance(loaded, dict) or loaded.get("type") != "question":
                continue
            question_id = loaded.get("id")
            if not isinstance(question_id, str) or question_id in seen:
                continue
            events = loaded.get("events") or []
            if any(isinstance(event, dict) and event.get("scene_id") == scene_id for event in events):
                found.append(loaded)
                seen.add(question_id)
    return found


def _load_question(root: Path, question_id: str) -> dict | None:
    path = resolve_optional(question_id, root=root)
    if path is None:
        return None
    loaded = load_document(path)
    return loaded if isinstance(loaded, dict) else None


def _question_paths(root: Path, work_id: str) -> list[Path]:
    work_dir = root / Path(work_id).parent
    found: list[Path] = []
    for folder in (work_dir / "questions", work_dir / "knowledge" / "questions"):
        if not folder.exists():
            continue
        for path in folder.rglob("*"):
            if path.suffix.lower() in {".md", ".yaml", ".yml"} and path.is_file() and "archive" not in path.parts:
                found.append(path)
    return sorted(found)
