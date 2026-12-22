"""Deterministic checks for the literary evaluation framework."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from ndl.validate import _literary_evaluation_errors  # noqa: E402


def prose_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def load_schema() -> dict:
    return json.loads((ROOT / "schemas" / "literary-evaluation.schema.json").read_text(encoding="utf-8"))


def sample(**overrides: object) -> dict:
    doc = {
        "id": "domain/anvernish/book1/evaluations/000-cold-open-evaluate-prose",
        "type": "literary-evaluation",
        "work": "domain/anvernish/book1/work",
        "status": "draft",
        "scene_id": "domain/anvernish/book1/scenes/000-cold-open",
        "prose_ref": "domain/anvernish/book1/scenes/000-cold-open",
        "prose_hash": prose_hash("body"),
        "evaluator": "test",
        "skill": "evaluate-prose",
        "skill_version": "1",
        "rubric": "prose-quality.v1",
        "context_mode": "informed",
        "scope": "scene",
        "findings": [
            {
                "id": "f1",
                "dimension": "clarity",
                "category": "positive_observation",
                "severity": "informational",
                "confidence": "high",
                "basis": "interpretive",
                "evidence": "He moved on.",
                "explanation": "The departure is plain.",
            }
        ],
    }
    doc.update(overrides)
    return doc


def test_schema_accepts_sample() -> None:
    errors = list(Draft202012Validator(load_schema()).iter_errors(sample()))
    assert errors == []


def test_preference_cannot_be_major() -> None:
    doc = sample()
    doc["findings"][0]["basis"] = "preferential"
    doc["findings"][0]["severity"] = "major"
    doc["findings"][0]["category"] = "editorial_preference"
    errors = _literary_evaluation_errors("sample", doc)
    assert any("preference" in error for error in errors)


def test_not_applicable_has_no_value() -> None:
    doc = sample()
    doc["scores"] = [
        {
            "dimension": "dialogue",
            "applicability": "not_applicable",
            "value": 2,
            "confidence": "high",
            "evidence": "No speech.",
        }
    ]
    errors = _literary_evaluation_errors("sample", doc)
    assert any("must not carry a value" in error for error in errors)


def test_fixtures_name_expected_results() -> None:
    data = yaml.safe_load((ROOT / "tests" / "literary" / "fixtures.yaml").read_text(encoding="utf-8"))
    assert len(data["fixtures"]) >= 8
    for fixture in data["fixtures"]:
        assert fixture["evaluator"]
        assert "expected_findings" in fixture
        assert "expected_non_findings" in fixture


def test_prose_hash_changes_with_text() -> None:
    assert prose_hash("a") != prose_hash("b")


if __name__ == "__main__":
    test_schema_accepts_sample()
    test_preference_cannot_be_major()
    test_not_applicable_has_no_value()
    test_fixtures_name_expected_results()
    test_prose_hash_changes_with_text()
    print("5 passed")
