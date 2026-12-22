"""Assemble the creative brief supplied to the prose-authoring agent."""

from __future__ import annotations

from pathlib import Path

import yaml

from ndl.repo import load_document, repo_root
from ndl.resolve import (
    ResolveError,
    prescribed_heatmap_path,
    read_prose,
    read_scene,
    resolve,
    resolve_optional,
)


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

    excluded.append("scene.summary: navigation metadata, not creative direction")
    excluded.append("scene.observed: observed reader experience, not intended direction")

    fictional_truth = _fictional_truth(root, scene_id, scene if isinstance(scene, dict) else {})
    if fictional_truth:
        brief["fictional_truth"] = fictional_truth
        included.append("fictional_truth")
    else:
        excluded.append("fictional_truth: none recorded for this scene")

    beats_id = scene.get("beats_id")
    if isinstance(beats_id, str):
        beats = load_document(resolve(beats_id, root=root))
        brief["beats"] = _beat_brief(beats if isinstance(beats, dict) else {})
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

    excluded.append("canon: unrelated world files stay out of a fresh brief")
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
    brief["author_knows_fictional_truth"] = bool(brief.get("beats") or brief.get("fictional_truth") or brief.get("reader_withhold"))
    return brief


def render_brief(brief: dict) -> str:
    payload = {key: value for key, value in brief.items() if key not in {"included", "excluded"}}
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
