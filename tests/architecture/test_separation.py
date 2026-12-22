"""Structural and semantic checks for narrative separation of concerns."""

from __future__ import annotations

import json
import shutil
import sys
import tempfile
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from ndl.brief import assemble_brief, render_brief  # noqa: E402
from ndl.prose import render_write_result, replace_scene_prose  # noqa: E402
from ndl.repo import load_document  # noqa: E402
from ndl.resolve import read_prose, resolve  # noqa: E402
from ndl.validate import _scene_withhold_errors, validate_repo  # noqa: E402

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
WITHHELD_TRUTH = "The presence is a primordial dragon."


def load_schema(name: str) -> dict:
    return json.loads((ROOT / "schemas" / name).read_text(encoding="utf-8"))


def test_cold_open_scene_uses_separated_fields() -> None:
    meta = load_document(ROOT / "domain/anvernish/book1/scenes/000-cold-open/scene.yaml")
    body = (ROOT / "domain/anvernish/book1/scenes/000-cold-open/prose.md").read_text(encoding="utf-8")
    assert isinstance(meta, dict)
    assert "word_count" not in meta
    errors = list(Draft202012Validator(load_schema("scene.schema.json")).iter_errors(meta))
    assert errors == []
    assert SCENE_FORBIDDEN.isdisjoint(meta)
    assert meta["literary_intent"]
    assert meta["reader_learning"]
    assert meta["reader_wonder"]
    assert meta["reader_withhold"] == [
        "The being is a primordial dragon god.",
        "The barren rock is the future world of Avernesh.",
        "The fire becomes its sun.",
        "The specific reason the planet caught his attention.",
    ]
    assert meta["required_text"]["opening_line"] == "He existed before time and space knew which direction to go."
    assert "He existed before time and space knew which direction to go." in body


def test_scene_schema_accepts_reader_withhold() -> None:
    meta = load_document(ROOT / "domain/anvernish/book1/scenes/000-cold-open/scene.yaml")
    assert isinstance(meta, dict)
    sample = dict(meta)
    sample["reader_withhold"] = [WITHHELD_TRUTH]
    errors = list(Draft202012Validator(load_schema("scene.schema.json")).iter_errors(sample))
    assert errors == []
    sample["reader_withhold"] = [""]
    errors = list(Draft202012Validator(load_schema("scene.schema.json")).iter_errors(sample))
    assert errors
    sample["withhold"] = ["Do not name the presence."]
    sample["reader_withhold"] = [WITHHELD_TRUTH]
    errors = list(Draft202012Validator(load_schema("scene.schema.json")).iter_errors(sample))
    assert errors == []


def test_validator_rejects_blank_and_duplicate_reader_withhold() -> None:
    identifier = "domain/anvernish/book1/scenes/example"
    assert _scene_withhold_errors(identifier, {"reader_withhold": ["  "]}) == [
        f"{identifier}: reader_withhold/0: empty truth"
    ]
    duplicate = _scene_withhold_errors(
        identifier,
        {"reader_withhold": [WITHHELD_TRUTH, WITHHELD_TRUTH]},
    )
    assert duplicate == [f"{identifier}: reader_withhold/1: duplicate truth"]
    assert _scene_withhold_errors(identifier, {"reader_withhold": [WITHHELD_TRUTH]}) == []


def test_cold_open_beats_are_events() -> None:
    doc = load_document(ROOT / "domain/anvernish/book1/scenes/000-cold-open/beats.yaml")
    assert isinstance(doc, dict)
    errors = list(Draft202012Validator(load_schema("beats.schema.json")).iter_errors(doc))
    assert errors == []
    for beat in doc["beats"]:
        assert BEAT_FORBIDDEN.isdisjoint(beat)
        assert beat["action"]
        assert "reader" not in beat["action"].lower()


def test_cold_open_heatmap_uses_fantasy_v2() -> None:
    doc = load_document(ROOT / "domain/anvernish/book1/scenes/000-cold-open/heatmap.yaml")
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
    assert brief["required_text"]["opening_line"] == "He existed before time and space knew which direction to go."
    assert brief["author_knows_fictional_truth"] is True
    assert brief["beats"]
    assert "The primordial dragon travels through emerging realities" in brief["beats"][0]["action"]
    payload = {key: value for key, value in brief.items() if key not in {"included", "excluded", "voice"}}
    dumped = yaml.safe_dump(payload, allow_unicode=True).lower()
    rendered = render_brief(brief).lower()
    current_prose = read_prose("domain/anvernish/book1/scenes/000-cold-open").lower()
    assert current_prose
    assert current_prose not in dumped
    assert current_prose not in rendered
    assert "# inspection" not in rendered
    assert "you may invent appropriate details" in rendered
    assert "the dragon moved through the forming dark" not in dumped
    assert brief["mode"] == "fresh"


def test_brief_includes_reader_withhold_as_author_knowledge() -> None:
    live = assemble_brief("domain/anvernish/book1/scenes/000-cold-open")
    assert live["reader_withhold"] == [
        "The being is a primordial dragon god.",
        "The barren rock is the future world of Avernesh.",
        "The fire becomes its sun.",
        "The specific reason the planet caught his attention.",
    ]
    assert live["reader_withhold"][0] == "The being is a primordial dragon god."
    assert live["author_knows_fictional_truth"] is True
    mismatches = (live.get("knowledge_classification") or {}).get("classification_mismatches") or []
    assert any(item["claim"] == "The specific reason the planet caught his attention." for item in mismatches)
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for relative in (
            "domain/anvernish/book1/scenes/000-cold-open/scene.yaml",
            "domain/anvernish/book1/scenes/000-cold-open/beats.yaml",
            "domain/anvernish/book1/scenes/000-cold-open/heatmap.yaml",
            "domain/anvernish/voice.md",
        ):
            source = ROOT / relative
            destination = root / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, destination)
        scene_path = root / "domain/anvernish/book1/scenes/000-cold-open/scene.yaml"
        meta = load_document(scene_path)
        assert isinstance(meta, dict)
        meta["reader_withhold"] = [WITHHELD_TRUTH]
        scene_path.write_text(yaml.safe_dump(meta, sort_keys=False, allow_unicode=True), encoding="utf-8")
        withheld = assemble_brief("domain/anvernish/book1/scenes/000-cold-open", root=root)
        assert withheld["reader_withhold"] == [WITHHELD_TRUTH]
        assert withheld["author_knows_fictional_truth"] is True
        assert "previous_prose" not in withheld
        rendered = render_brief(withheld)
        assert WITHHELD_TRUTH in rendered


def test_revision_brief_includes_current_prose() -> None:
    brief = assemble_brief("domain/anvernish/book1/scenes/000-cold-open", revision=True)
    assert brief["mode"] == "revision"
    assert brief["previous_prose_included"] is True
    assert "He existed before time and space knew which direction to go." in brief["previous_prose"]


def test_write_prose_preserves_front_matter_and_hides_previous_body() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        scene_relative = "domain/anvernish/book1/scenes/000-cold-open/scene.yaml"
        prose_relative = "domain/anvernish/book1/scenes/000-cold-open/prose.md"
        for relative in (scene_relative, prose_relative):
            source = ROOT / relative
            destination = root / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, destination)
        live_before = (ROOT / prose_relative).read_text(encoding="utf-8")
        card_before = (root / scene_relative).read_text(encoding="utf-8")
        old_body = (root / prose_relative).read_text(encoding="utf-8")
        new_prose = "He existed before time and space knew which direction to go. A new body."
        result = replace_scene_prose(
            "domain/anvernish/book1/scenes/000-cold-open",
            new_prose,
            root=root,
        )
        written = (root / prose_relative).read_text(encoding="utf-8")
        assert (root / scene_relative).read_text(encoding="utf-8") == card_before
        assert written.strip() == new_prose
        assert old_body.strip() not in written
        output = render_write_result(result)
        assert old_body.strip() not in output
        assert "previous_prose_returned: false" in output
        assert "prose.md" in output
        assert (ROOT / prose_relative).read_text(encoding="utf-8") == live_before
        assert resolve("domain/anvernish/book1/scenes/000-cold-open", root=root) == root / scene_relative


def test_repo_validates_except_known_raw_context() -> None:
    errors = validate_repo(ROOT)
    assert errors == ["domain/anvernish/raw/raw-context.md: missing YAML front matter"]


if __name__ == "__main__":
    test_cold_open_scene_uses_separated_fields()
    test_scene_schema_accepts_reader_withhold()
    test_validator_rejects_blank_and_duplicate_reader_withhold()
    test_cold_open_beats_are_events()
    test_cold_open_heatmap_uses_fantasy_v2()
    test_homeland_heatmap_stays_on_v1()
    test_fresh_brief_preserves_requirement_and_omits_prose()
    test_brief_includes_reader_withhold_as_author_knowledge()
    test_revision_brief_includes_current_prose()
    test_write_prose_preserves_front_matter_and_hides_previous_body()
    test_repo_validates_except_known_raw_context()
    print("11 passed")
