"""Architectural checks for narrative observation storage and validation."""

from __future__ import annotations

import shutil
import sys
import tempfile
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from ndl.approve import approve  # noqa: E402
from ndl.observe import (  # noqa: E402
    ObservationError,
    assemble_observe_brief,
    excerpt_exists,
    observation_status,
    store_observation,
    validate_observation,
)
from ndl.repo import load_document  # noqa: E402
from ndl.resolve import prose_hash, resolve  # noqa: E402
from ndl.validate import validate_repo  # noqa: E402
from ndl.worldstate import resolve_state  # noqa: E402

KIMMI = "domain/demo/world/bios/kimmi"
PROSE = "Kimmi carries another soldier's pack toward town.\n"
SCENE = "domain/demo/book1/scenes/100-start"


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _install_fixture(root: Path, *, initial_status: str = "approved") -> None:
    shutil.copytree(ROOT / "schemas", root / "schemas", dirs_exist_ok=True)
    _write(
        root / "domain/demo/book1/work.yaml",
        "id: domain/demo/book1/work\ntype: book\nrole: original\ntitle: Demo\nstatus: draft\ncast_policy: original-cast\n",
    )
    _write(
        root / "domain/demo/book1/scenes/100-start/scene.yaml",
        "id: domain/demo/book1/scenes/100-start\n"
        "type: scene\n"
        "work: domain/demo/book1/work\n"
        "status: draft\n"
        "origin: authored\n"
        "order: 100\n"
        "temporal_scope: book-present\n"
        "literary_intent: Fixture scene for observation.\n"
        "cast:\n  appearing: []\n  impacting: []\n"
        "dependencies:\n  characters: []\n  locations: []\n  factions: []\n  entities: []\n  artifacts: []\n",
    )
    _write(root / "domain/demo/book1/scenes/100-start/prose.md", PROSE)
    _write(
        root / "domain/demo/book1/scenes/000-history/scene.yaml",
        "id: domain/demo/book1/scenes/000-history\n"
        "type: scene\n"
        "work: domain/demo/book1/work\n"
        "status: draft\n"
        "origin: authored\n"
        "temporal_scope: primordial\n"
        "literary_intent: Historical fixture scene.\n"
        "cast:\n  appearing: []\n  impacting: []\n"
        "dependencies:\n  characters: []\n  locations: []\n  factions: []\n  entities: []\n  artifacts: []\n",
    )
    _write(root / "domain/demo/book1/scenes/000-history/prose.md", "A barren world waits.\n")
    _write(
        root / "domain/demo/book1/worldstate/initial.yaml",
        yaml.safe_dump(
            {
                "id": "domain/demo/book1/worldstate/initial",
                "type": "world-state",
                "work": "domain/demo/book1/work",
                "kind": "initial",
                "status": initial_status,
                "scopes": [
                    {
                        "id": "primordial",
                        "entries": [
                            {
                                "subject": "world",
                                "dimension": "condition",
                                "key": "barren",
                                "fact": "The world is barren.",
                                "presence": "known",
                                "duration": "enduring",
                                "sources": ["fixture"],
                            }
                        ],
                    },
                    {
                        "id": "book-present",
                        "entries": [
                            {
                                "subject": KIMMI,
                                "dimension": "possessions",
                                "key": "sword",
                                "fact": "Kimmi carries a sword.",
                                "presence": "known",
                                "duration": "enduring",
                                "sources": ["fixture"],
                            },
                            {
                                "subject": KIMMI,
                                "dimension": "location",
                                "key": "current",
                                "fact": "Kimmi's current location is not established.",
                                "presence": "unknown",
                                "duration": "immediate",
                                "sources": ["fixture"],
                            },
                        ],
                    },
                ],
            },
            sort_keys=False,
        ),
    )
    if initial_status == "approved":
        approve("domain/demo/book1/worldstate/initial", reviewer="fixture", root=root)


def _observation(prose: str = PROSE) -> dict:
    return {
        "id": "domain/demo/book1/observations/100-start",
        "type": "narrative-observation",
        "work": "domain/demo/book1/work",
        "scene_id": SCENE,
        "status": "draft",
        "scope": "book-present",
        "prose_ref": "domain/demo/book1/scenes/100-start/prose.md",
        "prose_hash": prose_hash(prose),
        "prior_state": {
            "authoritative": True,
            "initial_baseline": "approved",
            "complete": True,
            "include_draft": False,
        },
        "events": [
            {
                "id": "carry-pack",
                "summary": "Kimmi carries another soldier's pack toward town.",
                "basis": "explicit",
                "evidence": [
                    {
                        "excerpt": "Kimmi carries another soldier's pack toward town.",
                        "basis": "explicit",
                    }
                ],
            }
        ],
        "worldstate_changes": [
            {
                "id": "borrowed-pack",
                "subject": KIMMI,
                "dimension": "possessions",
                "key": "borrowed-pack",
                "fact": "Kimmi is carrying another soldier's pack.",
                "effect": "establish",
                "duration": "immediate",
                "confidence": "observed",
                "stance": "fact",
                "sources": [SCENE],
                "evidence": [
                    {
                        "excerpt": "Kimmi carries another soldier's pack",
                        "basis": "explicit",
                    }
                ],
            },
            {
                "id": "location-current",
                "subject": KIMMI,
                "dimension": "location",
                "key": "current",
                "before": "Kimmi's current location is not established.",
                "fact": "Kimmi is traveling toward town.",
                "effect": "change",
                "duration": "immediate",
                "confidence": "observed",
                "stance": "fact",
                "sources": [SCENE],
                "reused_identity": True,
                "evidence": [
                    {
                        "excerpt": "toward town",
                        "basis": "explicit",
                    }
                ],
            },
        ],
        "immediate_continuity": [
            {
                "id": "return-toward-town",
                "summary": "Kimmi is traveling toward town with a borrowed pack.",
                "duration": "immediate",
                "subject": KIMMI,
                "evidence": [
                    {
                        "excerpt": "toward town",
                        "basis": "explicit",
                    }
                ],
            }
        ],
        "new_facts": [],
        "character_knowledge": [
            {
                "id": "kimmi-knows-pack",
                "character": KIMMI,
                "claim": "Kimmi knows she is carrying another soldier's pack.",
                "stance": "knowledge",
                "basis": "inferred",
                "evidence": [
                    {
                        "excerpt": "Kimmi carries another soldier's pack",
                        "basis": "inferred",
                    }
                ],
            }
        ],
        "reader_revelations": [
            {
                "id": "reader-sees-pack",
                "statement": "The reader sees Kimmi carrying another soldier's pack.",
                "basis": "explicit",
                "evidence": [
                    {
                        "excerpt": "Kimmi carries another soldier's pack",
                        "basis": "explicit",
                    }
                ],
            }
        ],
        "unresolved": [
            {
                "id": "when-taken",
                "question": "When Kimmi took the pack is not established.",
                "evidence": [
                    {
                        "excerpt": "Kimmi carries another soldier's pack",
                        "basis": "unresolved",
                    }
                ],
            }
        ],
        "conflicts": [],
        "reconciliations": [
            {
                "subject": KIMMI,
                "dimension": "possessions",
                "key": "sword",
                "disposition": "no_recorded_update",
            },
            {
                "subject": KIMMI,
                "dimension": "location",
                "key": "current",
                "disposition": "changed",
            },
        ],
    }


def test_observe_brief_includes_declared_cast() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _install_fixture(root)
        brief = assemble_observe_brief(SCENE, root=root)
        assert "cast" in brief
        assert brief["cast"]["declared"]["appearing"] == []
        assert "allowlist" in brief["cast"]["note"]


def test_observation_without_enrichment_remains_valid() -> None:
    schema = yaml.safe_load((ROOT / "schemas/narrative-observation.schema.json").read_text(encoding="utf-8"))
    Draft202012Validator(schema).validate(_observation())


def test_observation_enrichment_validates_and_does_not_write_canon() -> None:
    schema = yaml.safe_load((ROOT / "schemas/narrative-observation.schema.json").read_text(encoding="utf-8"))
    record = _observation()
    record["enrichment"] = {
        "undeclared_established": [],
        "new_named": [
            {
                "id": "named-soldier",
                "summary": "A named watch soldier appears.",
                "name": "Harl",
                "proposed_destination": "biography",
                "basis": "explicit",
                "evidence": [{"excerpt": "Kimmi carries another soldier's pack", "basis": "explicit"}],
            }
        ],
        "new_unnamed_candidates": [],
        "character_information": [],
        "proposed_canon": [],
    }
    Draft202012Validator(schema).validate(record)
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _install_fixture(root)
        store_observation(SCENE, record, root=root)
        stored = load_document(root / "domain/demo/book1/scenes/100-start/observation.yaml")
        assert isinstance(stored, dict)
        assert stored["enrichment"]["new_named"][0]["name"] == "Harl"
        assert not (root / "domain/demo/world/bios/harl.md").exists()


def test_observation_schema_and_store() -> None:
    schema = yaml.safe_load((ROOT / "schemas/narrative-observation.schema.json").read_text(encoding="utf-8"))
    Draft202012Validator(schema).validate(_observation())
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _install_fixture(root)
        stored = store_observation(SCENE, _observation(), root=root)
        observation = load_document(root / "domain/demo/book1/scenes/100-start/observation.yaml")
        worldstate = load_document(root / "domain/demo/book1/scenes/100-start/worldstate.yaml")
        assert isinstance(observation, dict) and isinstance(worldstate, dict)
        assert observation["status"] == "draft"
        assert worldstate["status"] == "draft"
        assert worldstate["prose_hash"] == observation["prose_hash"]
        assert [item["id"] for item in worldstate["changes"]] == [
            item["id"] for item in observation["worldstate_changes"]
        ]
        assert stored["status"] == "draft"
        assert resolve("domain/demo/book1/observations/100-start", root=root).name == "observation.yaml"


def test_evidence_hash_and_stale_detection() -> None:
    assert excerpt_exists("toward town", PROSE)
    assert not excerpt_exists("the pack was damaged", PROSE)
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _install_fixture(root)
        store_observation(SCENE, _observation(), root=root)
        (root / "domain/demo/book1/scenes/100-start/prose.md").write_text(
            "Kimmi walks alone.\n",
            encoding="utf-8",
        )
        status = observation_status(SCENE, root=root)
        assert status["fresh"] is False
        assert status["status"] == "stale"
        bad = _observation()
        bad["worldstate_changes"][0]["evidence"][0]["excerpt"] = "the pack was damaged"
        errors = validate_observation(bad, SCENE, root=root)
        assert any("excerpt was not found" in error or "prose_hash" in error for error in errors)


def test_identity_reuse_and_belief_separation() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _install_fixture(root)
        record = _observation()
        record["worldstate_changes"].append(
            {
                "id": "speculative-damage",
                "subject": KIMMI,
                "dimension": "possessions",
                "key": "borrowed-pack-damage",
                "fact": "The borrowed pack may be damaged.",
                "effect": "establish",
                "confidence": "inferred",
                "stance": "speculation",
                "sources": [SCENE],
                "evidence": [
                    {
                        "excerpt": "Kimmi carries another soldier's pack",
                        "basis": "inferred",
                    }
                ],
            }
        )
        store_observation(SCENE, record, root=root)
        after = resolve_state(SCENE, when="after", root=root, authoritative_only=False)
        authoritative = resolve_state(SCENE, when="after", root=root)
        assert authoritative["complete"] is False
        assert not any(item.get("key") == "borrowed-pack" for item in authoritative["entries"])
        keys = {(item["dimension"], item["key"]) for item in after["entries"]}
        assert ("possessions", "sword") in keys
        assert ("possessions", "borrowed-pack") in keys
        assert ("possessions", "borrowed-pack-damage") not in keys
        assert any(item.get("stance") == "speculation" for item in after["excluded"])
        reused = _observation()
        reused["worldstate_changes"][1]["key"] = "whereabouts"
        reused["worldstate_changes"][1]["reused_identity"] = False
        errors = validate_observation(reused, SCENE, root=root)
        assert any("reuse existing identity" in error for error in errors)


def test_draft_boundary_history_and_scope() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _install_fixture(root, initial_status="draft")
        brief = assemble_observe_brief(SCENE, root=root, include_draft=False)
        assert brief["prior_state"]["authoritative"] is False
        assert brief["prior_state"]["include_draft"] is False
        draft_brief = assemble_observe_brief(SCENE, root=root, include_draft=True)
        assert draft_brief["prior_state"]["include_draft"] is True
        assert any("not authoritative" in item.lower() or "draft" in item.lower() for item in draft_brief["limitations"])
        store_observation(SCENE, _observation(), root=root, include_draft=True)
        store_observation(SCENE, _observation(), root=root, include_draft=True)
        history = list((root / "domain/demo/book1/scenes/100-start/observations/history").glob("*-observation.yaml"))
        assert len(history) == 1
        historical = load_document(history[0])
        assert isinstance(historical, dict)
        assert historical["status"] == "superseded"
        present = resolve_state(SCENE, when="before", root=root, authoritative_only=False)
        primordial = resolve_state(
            "domain/demo/book1/scenes/000-history",
            when="before",
            root=root,
            authoritative_only=False,
        )
        assert present["scope"] == "book-present"
        assert primordial["scope"] == "primordial"
        approved = _observation()
        approved["status"] = "approved"
        try:
            store_observation(SCENE, approved, root=root, include_draft=True)
        except ObservationError:
            raise AssertionError("store should force draft rather than fail solely because input said approved")
        stored = load_document(root / "domain/demo/book1/scenes/100-start/observation.yaml")
        assert isinstance(stored, dict)
        assert stored["status"] == "draft"


def test_homeland_journals_remain_compatible() -> None:
    schema = yaml.safe_load((ROOT / "schemas/world-state.schema.json").read_text(encoding="utf-8"))
    journal = load_document(ROOT / "references/homeland/knowledge/journal/speak-less.yaml")
    assert isinstance(journal, dict)
    Draft202012Validator(schema).validate(journal)
    errors = validate_repo(ROOT)
    assert errors == []


if __name__ == "__main__":
    test_observation_schema_and_store()
    test_evidence_hash_and_stale_detection()
    test_identity_reuse_and_belief_separation()
    test_draft_boundary_history_and_scope()
    test_homeland_journals_remain_compatible()
    test_observe_brief_includes_declared_cast()
    test_observation_without_enrichment_remains_valid()
    test_observation_enrichment_validates_and_does_not_write_canon()
    print("8 passed")
