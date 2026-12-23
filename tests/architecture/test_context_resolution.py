"""Deterministic checks for dependency resolution, selection freshness, and projection assembly."""

from __future__ import annotations

import shutil
import sys
import tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from ndl.brief import assemble_brief, render_brief, render_inspection  # noqa: E402
from ndl.classify import classify_scene_knowledge  # noqa: E402
from ndl.entities import resolve_dependency, resolve_scene_dependencies, build_entity_index  # noqa: E402
from ndl.inventory import build_inventory  # noqa: E402
from ndl.repo import load_document  # noqa: E402
from ndl.selection import SelectionError, load_current_selection, store_selection  # noqa: E402
from ndl.validate import validate_repo  # noqa: E402

COLD_OPEN = "domain/anvernish/book1/scenes/000-cold-open"
ORDINARY = "domain/anvernish/book1/scenes/100-ordinary-life"
TAVERN = "domain/anvernish/book1/scenes/110-tavern-fixture"


def _copy_live_world(root: Path) -> None:
    for relative in (
        "domain/anvernish/world",
        "domain/anvernish/book1/work.yaml",
        "domain/anvernish/book1/spine/spine.yaml",
        "domain/anvernish/book1/questions",
        "domain/anvernish/voice.md",
        "domain/anvernish/book1/scenes/000-cold-open/scene.yaml",
        "domain/anvernish/book1/scenes/000-cold-open/beats.yaml",
        "domain/anvernish/book1/scenes/000-cold-open/heatmap.yaml",
        "domain/anvernish/book1/scenes/100-ordinary-life/scene.yaml",
        "domain/anvernish/book1/scenes/100-ordinary-life/beats.yaml",
        "domain/anvernish/book1/scenes/100-ordinary-life/heatmap.yaml",
        "schemas/context-selection.schema.json",
    ):
        source = ROOT / relative
        destination = root / relative
        if source.is_dir():
            shutil.copytree(source, destination, dirs_exist_ok=True)
        else:
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, destination)


def _install_tavern_fixture(root: Path) -> None:
    destination = root / "domain/anvernish/book1/scenes/110-tavern-fixture"
    destination.mkdir(parents=True, exist_ok=True)
    for name in ("scene.yaml", "beats.yaml", "heatmap.yaml"):
        shutil.copy2(ROOT / "tests/fixtures/context/tavern" / name, destination / name)


def _mock_selection(scene_id: str, root: Path, texts: list[tuple[str, str, str]]) -> dict:
    inventory = build_inventory(scene_id, root=root)
    lookup = {(section["source_id"], section["section_id"]): section for section in inventory["sections"]}
    selected = []
    projection = []
    for source_id, section_id, kind in texts:
        assert (source_id, section_id) in lookup, f"missing {source_id}#{section_id}"
        selected.append(
            {
                "source_id": source_id,
                "section_id": section_id,
                "rationale": f"Mock selection of {source_id}#{section_id} for deterministic testing.",
            }
        )
        projection.append(
            {
                "kind": kind,
                "text": lookup[(source_id, section_id)]["text"][:500],
                "sources": [{"source_id": source_id, "section_id": section_id}],
            }
        )
    required = set(inventory["required_sources"])
    selected_sources = {item["source_id"] for item in selected}
    for source_id in sorted(required - selected_sources):
        section = next(item for item in inventory["sections"] if item["source_id"] == source_id)
        selected.append(
            {
                "source_id": source_id,
                "section_id": section["section_id"],
                "rationale": "Required dependency source.",
            }
        )
        projection.append(
            {
                "kind": section["kind"],
                "text": section["text"][:500],
                "sources": [{"source_id": source_id, "section_id": section["section_id"]}],
            }
        )
    return {
        "input_hash": inventory["input_hash"],
        "selected": selected,
        "projection": projection,
        "unresolved_questions": [],
        "contradictions": [],
        "temporal_limitations": ["No worldstate artifacts were found."],
    }


def test_scenes_without_dependencies_remain_valid() -> None:
    schema_scene = load_document(ROOT / "references/homeland/design/scenes/house-do-urden.md")
    assert isinstance(schema_scene, dict)
    assert "dependencies" not in schema_scene


def test_live_dependencies_resolve_unambiguously() -> None:
    cold = load_document(ROOT / "domain/anvernish/book1/scenes/000-cold-open/scene.yaml")
    ordinary = load_document(ROOT / "domain/anvernish/book1/scenes/100-ordinary-life/scene.yaml")
    assert isinstance(cold, dict) and isinstance(ordinary, dict)
    cold_resolved = resolve_scene_dependencies(COLD_OPEN, cold, root=ROOT)
    ordinary_resolved = resolve_scene_dependencies(ORDINARY, ordinary, root=ROOT)
    assert cold_resolved["errors"] == []
    assert ordinary_resolved["errors"] == []
    assert cold_resolved["resolved"]["entities"][0]["source_id"] == "domain/anvernish/world/world"
    assert ordinary_resolved["resolved"]["characters"][0]["source_id"] == "domain/anvernish/world/bios/kimmi"
    assert ordinary_resolved["resolved"]["locations"][0]["section_id"] == "4-highmere"
    assert ordinary_resolved["resolved"]["factions"][0]["section_id"] == "2-the-watch"


def test_ambiguous_slug_is_reported() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        geography = root / "domain/demo/world/geography.md"
        geography.parent.mkdir(parents=True)
        geography.write_text(
            "---\nid: domain/demo/world/geography\ntype: article\nwork: domain/demo/book1/work\nsubtype: other\ntitle: Geography\nstatus: draft\n---\n\n## 1. Highmere\n\nOne.\n\n## 2. Highmere\n\nTwo.\n",
            encoding="utf-8",
        )
        index = build_entity_index(root, "demo")
        try:
            resolve_dependency("locations", "highmere", index=index, root=root)
        except Exception as exc:
            assert "ambiguous" in str(exc)
        else:
            raise AssertionError("expected ambiguous location slug")


def test_character_dependency_retrieves_biography_sections() -> None:
    inventory = build_inventory(ORDINARY, root=ROOT)
    bio_sections = [
        section
        for section in inventory["sections"]
        if section["source_id"] == "domain/anvernish/world/bios/kimmi"
    ]
    titles = {section["section_id"] for section in bio_sections}
    assert "1-identity" in titles
    assert "4-character" in titles
    assert "5-relationships" in titles
    assert any(section.get("dependency_required") for section in bio_sections)


def test_missing_selection_is_not_replaced_by_lexical_matching() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _copy_live_world(root)
        brief = assemble_brief(COLD_OPEN, root=root)
        prompt = render_brief(brief)
        inspection = render_inspection(brief)
        assert brief["selection"]["status"] == "missing"
        assert "cannot come into this plane in full" not in prompt
        assert "selection_status: missing" in inspection
        assert "matched_names:" not in inspection


def test_store_and_assemble_projection() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _copy_live_world(root)
        record = _mock_selection(
            COLD_OPEN,
            root,
            [
                ("domain/anvernish/world/world", "1-world-identity", "world"),
                ("domain/anvernish/world/world", "3-cosmology", "history"),
            ],
        )
        stored = store_selection(COLD_OPEN, record, root=root)
        assert stored["freshness"] == "current"
        brief = assemble_brief(COLD_OPEN, root=root)
        prompt = render_brief(brief)
        assert brief["selection"]["fresh"] is True
        assert "Avernesh is a medieval high-fantasy land" in prompt
        assert "The specific reason the planet caught his attention." in prompt
        assert "Do not invent a canonical answer" not in prompt
        assert "should not yet be explicitly revealed to the reader" in prompt
        inspection = render_inspection(brief)
        assert "classification_mismatches:" in inspection
        assert "does not prove semantic factual accuracy" in inspection


def test_stale_selection_is_not_reused() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _copy_live_world(root)
        record = _mock_selection(
            ORDINARY,
            root,
            [("domain/anvernish/world/bios/kimmi", "1-identity", "character")],
        )
        store_selection(ORDINARY, record, root=root)
        scene_path = root / "domain/anvernish/book1/scenes/100-ordinary-life/scene.yaml"
        scene = load_document(scene_path)
        assert isinstance(scene, dict)
        scene["summary"] = "Changed summary to invalidate the selection hash."
        scene_path.write_text(yaml.safe_dump(scene, sort_keys=False, allow_unicode=True), encoding="utf-8")
        state = load_current_selection(ORDINARY, root=root)
        assert state["status"] == "stale"
        assert state["fresh"] is False
        brief = assemble_brief(ORDINARY, root=root)
        prompt = render_brief(brief)
        assert "Kimmi is a central figure of Book One" not in prompt
        assert "stale" in render_inspection(brief)


def test_historical_selection_is_preserved() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _copy_live_world(root)
        first = _mock_selection(
            COLD_OPEN,
            root,
            [("domain/anvernish/world/world", "1-world-identity", "world")],
        )
        store_selection(COLD_OPEN, first, root=root)
        second = _mock_selection(
            COLD_OPEN,
            root,
            [("domain/anvernish/world/world", "2-tone-and-atmosphere", "world")],
        )
        store_selection(COLD_OPEN, second, root=root)
        history = list((root / "domain/anvernish/book1/scenes/000-cold-open/context/history").glob("*-selection.yaml"))
        assert len(history) == 1
        historical = load_document(history[0])
        assert isinstance(historical, dict)
        assert historical["freshness"] == "historical"
        current = load_current_selection(COLD_OPEN, root=root)
        assert current["fresh"] is True
        assert any(item["section_id"] == "2-tone-and-atmosphere" for item in current["record"]["selected"])


def test_invalid_provenance_is_rejected() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _copy_live_world(root)
        record = _mock_selection(
            COLD_OPEN,
            root,
            [("domain/anvernish/world/world", "1-world-identity", "world")],
        )
        record["projection"][0]["sources"] = [{"source_id": "domain/anvernish/world/world", "section_id": "missing-section"}]
        try:
            store_selection(COLD_OPEN, record, root=root)
        except SelectionError as exc:
            assert "not in the current inventory" in str(exc)
        else:
            raise AssertionError("expected provenance validation failure")


def test_cold_open_classification_mismatch_is_reported() -> None:
    scene = load_document(ROOT / "domain/anvernish/book1/scenes/000-cold-open/scene.yaml")
    inventory = build_inventory(COLD_OPEN, root=ROOT)
    classified = classify_scene_knowledge(scene if isinstance(scene, dict) else {}, inventory)
    claims = {item["claim"]: item["classified_as"] for item in classified["classification_mismatches"]}
    assert claims["The specific reason the planet caught his attention."] == "unresolved_question"
    assert "The being is a primordial dragon god." in claims
    brief = assemble_brief(COLD_OPEN, root=ROOT)
    assert brief["reader_withhold"][-1] == "The specific reason the planet caught his attention."


def test_tavern_fixture_exercises_required_context_dimensions() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _copy_live_world(root)
        _install_tavern_fixture(root)
        inventory = build_inventory(TAVERN, root=root)
        resolved = inventory["dependencies"]["resolved"]
        assert {item["source_id"] for item in resolved["characters"]} == {
            "domain/anvernish/world/bios/kimmi",
            "domain/anvernish/world/bios/kaelin",
        }
        assert resolved["locations"][0]["name"] == "Highmere"
        assert resolved["factions"][0]["name"] == "The watch"
        bio_ids = {
            section["source_id"]
            for section in inventory["sections"]
            if section["kind"] == "character" and section.get("dependency_required")
        }
        assert "domain/anvernish/world/bios/kimmi" in bio_ids
        assert "domain/anvernish/world/bios/kaelin" in bio_ids
        preceding = [section for section in inventory["sections"] if section["kind"] == "preceding"]
        assert any(section["source_id"].endswith("100-ordinary-life") for section in preceding)
        assert any(section["source_id"].endswith("000-cold-open") for section in preceding)
        geography = " ".join(
            section["text"] for section in inventory["sections"] if section["source_id"] == "domain/anvernish/world/geography"
        )
        politics = " ".join(
            section["text"] for section in inventory["sections"] if section["source_id"] == "domain/anvernish/world/politics"
        )
        kimmi = " ".join(
            section["text"] for section in inventory["sections"] if section["source_id"] == "domain/anvernish/world/bios/kimmi"
        )
        assert "watch tavern" in geography.lower()
        assert "military watch" in politics.lower()
        assert "have not yet chosen each other" in kimmi.lower()
        assert inventory["worldstate"]["knowledge_complete"] is False
        if inventory["worldstate"]["available"]:
            assert inventory["worldstate"]["initial_baseline"] == "approved"
        record = _mock_selection(
            TAVERN,
            root,
            [
                ("domain/anvernish/world/bios/kimmi", "1-identity", "character"),
                ("domain/anvernish/world/bios/kimmi", "4-character", "character"),
                ("domain/anvernish/world/bios/kimmi", "5-relationships", "relationship"),
                ("domain/anvernish/world/bios/kaelin", "1-identity", "character"),
                ("domain/anvernish/world/bios/kaelin", "5-relationships", "relationship"),
                ("domain/anvernish/world/geography", "4-highmere", "location"),
                ("domain/anvernish/world/politics", "2-the-watch", "faction"),
                ("domain/anvernish/book1/scenes/100-ordinary-life", "preceding-events", "preceding"),
            ],
        )
        store_selection(TAVERN, record, root=root)
        prompt = render_brief(assemble_brief(TAVERN, root=root))
        assert "Kimmi" in prompt
        assert "Kaelin" in prompt
        assert "Highmere" in prompt
        assert "watch" in prompt.lower()
        assert "TEST FIXTURE" in prompt
        live_tavern = ROOT / "domain/anvernish/book1/scenes/110-tavern-fixture"
        assert not live_tavern.exists()


def test_validate_accepts_live_dependency_metadata() -> None:
    errors = validate_repo(ROOT)
    assert errors == []


def test_authored_scenes_require_cast_and_complete_dependencies() -> None:
    ordinary = load_document(ROOT / "domain/anvernish/book1/scenes/100-ordinary-life/scene.yaml")
    childhood = load_document(ROOT / "domain/anvernish/book1/scenes/130-childhood/scene.yaml")
    assert isinstance(ordinary, dict) and isinstance(childhood, dict)
    assert ordinary["cast"]["appearing"]
    assert "impacting" in ordinary["cast"]
    assert set(ordinary["dependencies"]) == {"characters", "locations", "factions", "entities", "artifacts"}
    appearing_ids = {item.get("id") for item in childhood["cast"]["appearing"]}
    assert "domain/anvernish/world/bios/monsters/varkesh" in appearing_ids
    ordinary_ids = {item.get("id") for item in ordinary["cast"]["appearing"]}
    assert "domain/anvernish/world/bios/kaelin" in ordinary_ids


def test_inventory_filters_irrelevant_biographies() -> None:
    ordinary = build_inventory(ORDINARY, root=ROOT)
    childhood = build_inventory("domain/anvernish/book1/scenes/130-childhood", root=ROOT)
    ordinary_bios = {section["source_id"] for section in ordinary["sections"] if section["kind"] == "character"}
    childhood_bios = {section["source_id"] for section in childhood["sections"] if section["kind"] == "character"}
    assert "domain/anvernish/world/bios/kimmi" in ordinary_bios
    assert "domain/anvernish/world/bios/kaelin" in ordinary_bios
    assert "domain/anvernish/world/bios/yigoryl" not in ordinary_bios
    assert "domain/anvernish/world/bios/aldemar" not in ordinary_bios
    assert "domain/anvernish/world/bios/monsters/alpine-lions" not in ordinary_bios
    assert childhood_bios == {
        "domain/anvernish/world/bios/kimmi",
        "domain/anvernish/world/bios/kaelin",
        "domain/anvernish/world/bios/monsters/varkesh",
    }
    catalog_ids = {item["source_id"] for item in ordinary["source_catalog"]}
    assert "domain/anvernish/world/bios/yigoryl" in catalog_ids
    yigoryl = next(item for item in ordinary["source_catalog"] if item["source_id"] == "domain/anvernish/world/bios/yigoryl")
    assert yigoryl["inventoried"] is False
    assert "text" not in yigoryl
    familiarity = {
        item["name"]: item.get("familiarity")
        for item in ordinary["assignment"]["cast"]["appearing"]
    }
    assert familiarity["Kimmi"] == "personal"
    assert familiarity["unnamed farmers"] == "stranger"


def test_inventory_include_loads_requested_biography() -> None:
    inventory = build_inventory(
        ORDINARY,
        root=ROOT,
        include=["domain/anvernish/world/bios/yigoryl"],
    )
    bios = {section["source_id"] for section in inventory["sections"] if section["kind"] == "character"}
    assert "domain/anvernish/world/bios/yigoryl" in bios
    assert inventory["inventory_includes"] == ["domain/anvernish/world/bios/yigoryl"]


def test_cast_id_loads_biography_without_explicit_dependency() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _copy_live_world(root)
        path = root / "domain/anvernish/book1/scenes/100-ordinary-life/scene.yaml"
        scene = load_document(path)
        assert isinstance(scene, dict)
        scene["dependencies"]["characters"] = ["domain/anvernish/world/bios/kimmi"]
        path.write_text(yaml.safe_dump(scene, sort_keys=False, allow_unicode=True), encoding="utf-8")
        inventory = build_inventory(ORDINARY, root=root)
        bios = {section["source_id"] for section in inventory["sections"] if section["kind"] == "character"}
        assert "domain/anvernish/world/bios/kaelin" in bios


def test_unresolved_source_request_is_not_stored_as_final() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _copy_live_world(root)
        _install_tavern_fixture(root)
        record = _mock_selection(
            TAVERN,
            root,
            [
                ("domain/anvernish/world/bios/kimmi", "1-identity", "character"),
                ("domain/anvernish/world/bios/kaelin", "1-identity", "character"),
            ],
        )
        record["requested_sources"] = ["domain/anvernish/world/bios/yigoryl"]
        try:
            store_selection(TAVERN, record, root=root)
        except SelectionError as exc:
            assert "requested_sources" in str(exc)
        else:
            raise AssertionError("expected unresolved source requests to block final storage")


def test_brief_reproduces_expanded_inventory_includes() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _copy_live_world(root)
        inventory = build_inventory(
            ORDINARY,
            root=root,
            include=["domain/anvernish/world/bios/yigoryl"],
        )
        lookup = {(section["source_id"], section["section_id"]): section for section in inventory["sections"]}
        selected = []
        projection = []
        for source_id, section_id, kind in (
            ("domain/anvernish/world/bios/kimmi", "1-identity", "character"),
            ("domain/anvernish/world/bios/kaelin", "1-identity", "character"),
            ("domain/anvernish/world/bios/yigoryl", "1-identity", "character"),
        ):
            selected.append(
                {
                    "source_id": source_id,
                    "section_id": section_id,
                    "rationale": "Expanded inventory fixture.",
                }
            )
            projection.append(
                {
                    "kind": kind,
                    "text": lookup[(source_id, section_id)]["text"][:200],
                    "sources": [{"source_id": source_id, "section_id": section_id}],
                }
            )
        required = set(inventory["required_sources"])
        selected_sources = {item["source_id"] for item in selected}
        for source_id in sorted(required - selected_sources):
            section = next(item for item in inventory["sections"] if item["source_id"] == source_id)
            selected.append(
                {
                    "source_id": source_id,
                    "section_id": section["section_id"],
                    "rationale": "Required dependency source.",
                }
            )
            projection.append(
                {
                    "kind": section["kind"],
                    "text": section["text"][:200],
                    "sources": [{"source_id": source_id, "section_id": section["section_id"]}],
                }
            )
        stored = store_selection(
            ORDINARY,
            {
                "input_hash": inventory["input_hash"],
                "inventory_includes": ["domain/anvernish/world/bios/yigoryl"],
                "selected": selected,
                "projection": projection,
            },
            root=root,
        )
        assert stored["inventory_includes"] == ["domain/anvernish/world/bios/yigoryl"]
        brief = assemble_brief(ORDINARY, root=root)
        assert brief["selection"]["fresh"] is True
        assert brief["selection"]["inventory_includes"] == ["domain/anvernish/world/bios/yigoryl"]
        prompt = render_brief(brief)
        assert "Yigoryl" in prompt


def test_invalid_cast_id_fails_validation() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _copy_live_world(root)
        shutil.copytree(ROOT / "schemas", root / "schemas", dirs_exist_ok=True)
        path = root / "domain/anvernish/book1/scenes/100-ordinary-life/scene.yaml"
        scene = load_document(path)
        assert isinstance(scene, dict)
        scene["cast"]["appearing"].append({"name": "Nobody", "id": "domain/anvernish/world/bios/nobody"})
        path.write_text(yaml.safe_dump(scene, sort_keys=False, allow_unicode=True), encoding="utf-8")
        errors = validate_repo(root)
        assert any("nobody" in error for error in errors)


if __name__ == "__main__":
    test_scenes_without_dependencies_remain_valid()
    test_live_dependencies_resolve_unambiguously()
    test_ambiguous_slug_is_reported()
    test_character_dependency_retrieves_biography_sections()
    test_missing_selection_is_not_replaced_by_lexical_matching()
    test_store_and_assemble_projection()
    test_stale_selection_is_not_reused()
    test_historical_selection_is_preserved()
    test_invalid_provenance_is_rejected()
    test_cold_open_classification_mismatch_is_reported()
    test_tavern_fixture_exercises_required_context_dimensions()
    test_validate_accepts_live_dependency_metadata()
    test_authored_scenes_require_cast_and_complete_dependencies()
    test_inventory_filters_irrelevant_biographies()
    test_inventory_include_loads_requested_biography()
    test_cast_id_loads_biography_without_explicit_dependency()
    test_unresolved_source_request_is_not_stored_as_final()
    test_brief_reproduces_expanded_inventory_includes()
    test_invalid_cast_id_fails_validation()
    print("20 passed")
