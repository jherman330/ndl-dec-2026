"""Structural and semantic checks for narrative separation of concerns."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from ndl.brief import assemble_brief  # noqa: E402
from ndl.repo import load_document, split_front_matter  # noqa: E402
from ndl.validate import validate_repo  # noqa: E402

SCENE_FORBIDDEN = {
    "description",
    "narrative_intent",
    "scene_objective",
    "reader_knowledge",
    "reader_inference",
    "reader_questions",
    "reader_emotion_entering",
    "reader_emotion_leaving",
    "reader_emotion_transition",
}
BEAT_FORBIDDEN = {"function", "reader_change", "tension_change"}


def load_schema(name: str) -> dict:
    return json.loads((ROOT / "schemas" / name).read_text(encoding="utf-8"))


def test_cold_open_scene_uses_separated_fields() -> None:
    meta, body = split_front_matter((ROOT / "domain/anvernish/book1/scenes/000-cold-open.md").read_text(encoding="utf-8"))
    assert isinstance(meta, dict)
    errors = list(Draft202012Validator(load_schema("scene.schema.json")).iter_errors(meta))
    assert errors == []
    assert SCENE_FORBIDDEN.isdisjoint(meta)
    assert meta["literary_intent"]
    assert meta["reader_learning"] == ["Creation can be incidental to a primordial being."]
    assert "He existed before time and space knew which direction to go." in meta["author_requirements"]
    assert "He was already moving" in body


def test_cold_open_beats_are_events() -> None:
    doc = load_document(ROOT / "domain/anvernish/book1/beats/000-cold-open.yaml")
    assert isinstance(doc, dict)
    errors = list(Draft202012Validator(load_schema("beats.schema.json")).iter_errors(doc))
    assert errors == []
    for beat in doc["beats"]:
        assert BEAT_FORBIDDEN.isdisjoint(beat)
        assert beat["action"]
        assert "reader" not in beat["action"].lower()


def test_cold_open_heatmap_uses_fantasy_v2() -> None:
    doc = load_document(ROOT / "domain/anvernish/book1/heatmaps/000-cold-open.yaml")
    assert isinstance(doc, dict)
    assert doc["rubric"] == "fantasy.v2"
    dimensions = {score["dimension"] for score in doc["scores"]}
    assert "wonder_and_awe" in dimensions


def test_homeland_heatmap_stays_on_v1() -> None:
    doc = load_document(ROOT / "references/homeland/design/heatmaps/house-do-urden.yaml")
    assert isinstance(doc, dict)
    assert doc["rubric"] == "fantasy.v1"


def test_fresh_brief_preserves_requirement_and_omits_prose() -> None:
    brief = assemble_brief("domain/anvernish/book1/scenes/000-cold-open")
    assert brief["voice_loaded"] is True
    assert brief["previous_prose_included"] is False
    assert "previous_prose" not in brief
    assert brief["author_requirements"] == ["He existed before time and space knew which direction to go."]
    assert brief["hidden_identity_leaked"] is False
    payload = {key: value for key, value in brief.items() if key not in {"included", "excluded", "voice"}}
    dumped = yaml.safe_dump(payload, allow_unicode=True).lower()
    assert "he was already moving before time and space had a direction" not in dumped
    assert "world_truth" not in dumped
    assert "the presence is the dragon" not in dumped


def test_revision_brief_includes_current_prose() -> None:
    brief = assemble_brief("domain/anvernish/book1/scenes/000-cold-open", revision=True)
    assert brief["previous_prose_included"] is True
    assert "He was already moving" in brief["previous_prose"]


def test_repo_validates_except_known_raw_context() -> None:
    errors = validate_repo(ROOT)
    assert errors == ["domain/anvernish/raw/raw-context.md: missing YAML front matter"]


if __name__ == "__main__":
    test_cold_open_scene_uses_separated_fields()
    test_cold_open_beats_are_events()
    test_cold_open_heatmap_uses_fantasy_v2()
    test_homeland_heatmap_stays_on_v1()
    test_fresh_brief_preserves_requirement_and_omits_prose()
    test_revision_brief_includes_current_prose()
    test_repo_validates_except_known_raw_context()
    print("7 passed")
