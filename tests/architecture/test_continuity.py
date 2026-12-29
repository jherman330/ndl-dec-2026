"""Architectural checks for approval, continuity selection, and novelist projection."""

from __future__ import annotations

import shutil
import sys
import tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from ndl.approve import ApprovalError, approve, observation_is_approved, reject  # noqa: E402
from ndl.brief import NOVELIST_ASSIGNMENT, assemble_brief, render_brief, render_inspection  # noqa: E402
from ndl.inventory import build_inventory  # noqa: E402
from ndl.observe import assemble_observe_brief, store_observation  # noqa: E402
from ndl.repo import load_document  # noqa: E402
from ndl.resolve import resolve  # noqa: E402
from ndl.selection import load_current_selection, store_selection  # noqa: E402
from ndl.validate import validate_repo  # noqa: E402
from ndl.worldstate import resolve_state  # noqa: E402

ORDINARY = "domain/anvernish/book1/scenes/100-ordinary-life"
COLD_OPEN = "domain/anvernish/book1/scenes/000-cold-open"
TAVERN = "domain/anvernish/book1/scenes/110-tavern-fixture"
INITIAL = "domain/anvernish/book1/worldstate/initial"
ORDINARY_OBS = "domain/anvernish/book1/observations/100-ordinary-life"


def _copy_live_continuity(root: Path) -> None:
    for relative in (
        "schemas",
        "domain/anvernish/world",
        "domain/anvernish/book1/work.yaml",
        "domain/anvernish/book1/spine/spine.yaml",
        "domain/anvernish/book1/questions",
        "domain/anvernish/voice.md",
        "domain/anvernish/book1/worldstate/initial.yaml",
        "domain/anvernish/book1/scenes/000-cold-open/scene.yaml",
        "domain/anvernish/book1/scenes/000-cold-open/beats.yaml",
        "domain/anvernish/book1/scenes/000-cold-open/heatmap.yaml",
        "domain/anvernish/book1/scenes/000-cold-open/prose/prose.md",
        "domain/anvernish/book1/scenes/000-cold-open/observation.yaml",
        "domain/anvernish/book1/scenes/000-cold-open/worldstate.yaml",
        "domain/anvernish/book1/scenes/100-ordinary-life/scene.yaml",
        "domain/anvernish/book1/scenes/100-ordinary-life/beats.yaml",
        "domain/anvernish/book1/scenes/100-ordinary-life/heatmap.yaml",
        "domain/anvernish/book1/scenes/100-ordinary-life/prose/prose.md",
        "domain/anvernish/book1/scenes/100-ordinary-life/observation.yaml",
        "domain/anvernish/book1/scenes/100-ordinary-life/worldstate.yaml",
    ):
        source = ROOT / relative
        destination = root / relative
        if source.is_dir():
            shutil.copytree(source, destination, dirs_exist_ok=True)
        else:
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, destination)
    destination = root / "domain/anvernish/book1/scenes/110-tavern-fixture"
    destination.mkdir(parents=True, exist_ok=True)
    for name in ("scene.yaml", "beats.yaml", "heatmap.yaml"):
        shutil.copy2(ROOT / "tests/fixtures/context/tavern" / name, destination / name)


def _approve_ordinary(root: Path) -> None:
    approve(INITIAL, reviewer="fixture", root=root)
    approve(ORDINARY, reviewer="fixture", root=root)
    approve(ORDINARY_OBS, reviewer="fixture", root=root)


def _reset_fixture_observation_to_draft(root: Path) -> None:
    observation_path = root / "domain/anvernish/book1/scenes/100-ordinary-life/observation.yaml"
    worldstate_path = root / "domain/anvernish/book1/scenes/100-ordinary-life/worldstate.yaml"
    observation = load_document(observation_path)
    worldstate = load_document(worldstate_path)
    assert isinstance(observation, dict) and isinstance(worldstate, dict)
    observation["status"] = "draft"
    worldstate["status"] = "draft"
    observation_path.write_text(yaml.safe_dump(observation, sort_keys=False, allow_unicode=True), encoding="utf-8")
    worldstate_path.write_text(yaml.safe_dump(worldstate, sort_keys=False, allow_unicode=True), encoding="utf-8")


def _store_tavern_selection(root: Path) -> dict:
    inventory = build_inventory(TAVERN, root=root)
    lookup = {(section["source_id"], section["section_id"]): section for section in inventory["sections"]}
    wanted = [
        ("domain/anvernish/world/bios/kimmi", "1-identity", "character"),
        ("domain/anvernish/world/bios/kaelin", "1-identity", "character"),
        ("domain/anvernish/world/geography", "4-highmere", "location"),
        ("domain/anvernish/world/politics", "2-the-watch", "faction"),
        (ORDINARY_OBS, "events", "continuity"),
        (ORDINARY_OBS, "immediate", "continuity"),
        (ORDINARY_OBS, "unresolved", "continuity"),
        (ORDINARY_OBS, "intentions", "continuity"),
        (ORDINARY_OBS, "temporary", "continuity"),
    ]
    selected = []
    projection = []
    for source_id, section_id, kind in wanted:
        assert (source_id, section_id) in lookup, f"missing {source_id}#{section_id}"
        selected.append(
            {
                "source_id": source_id,
                "section_id": section_id,
                "rationale": f"Relevant {kind} for the tavern fixture.",
            }
        )
        projection.append(
            {
                "kind": kind,
                "text": lookup[(source_id, section_id)]["text"],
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
    record = {
        "input_hash": inventory["input_hash"],
        "selected": selected,
        "projection": projection,
        "unresolved_questions": [
            "What the patrol has been doing is not established.",
            "What someone will want from the captain tonight is not established.",
        ],
        "contradictions": [],
        "temporal_limitations": [],
    }
    store_selection(TAVERN, record, root=root)
    return record


def test_failing_weave_is_reader_only_on_the_road() -> None:
    interlude = "domain/anvernish/book1/scenes/135-failing-weave"
    road = "domain/anvernish/book1/scenes/140-road-to-stonehollow"
    act = load_document(ROOT / "domain/anvernish/book1/spine/act-1.yaml")
    ids = [row.get("scene_id") for row in act["scenes"]]
    assert ids.count(interlude) == 1
    index = ids.index(interlude)
    assert ids[index - 1] == "domain/anvernish/book1/scenes/130-childhood"
    assert ids[index + 1] == road

    selection = load_document(ROOT / road / "context/selection.yaml")
    source = {"source_id": interlude, "section_id": "preceding-events"}
    boundary = [item for item in selection["projection"] if source in item["sources"]]
    assert len(boundary) == 1
    assert boundary[0]["kind"] == "preceding"
    prompt = render_brief(assemble_brief(road, root=ROOT))
    for rule in ("Only the reader saw the lattice", "No member of the Watch witnessed it"):
        assert rule in boundary[0]["text"]
        assert rule in prompt


def test_explicit_approval_and_separation() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _copy_live_continuity(root)
        _reset_fixture_observation_to_draft(root)
        try:
            approve(ORDINARY_OBS, reviewer="fixture", root=root)
        except ApprovalError as exc:
            assert "prose" in str(exc)
        else:
            raise AssertionError("observation approval must wait for prose approval")
        prose = approve(ORDINARY, reviewer="fixture", root=root)
        assert prose["kind"] == "prose"
        observation = load_document(root / "domain/anvernish/book1/scenes/100-ordinary-life/observation.yaml")
        worldstate = load_document(root / "domain/anvernish/book1/scenes/100-ordinary-life/worldstate.yaml")
        assert isinstance(observation, dict) and isinstance(worldstate, dict)
        assert observation["status"] == "draft"
        assert worldstate["status"] == "draft"
        try:
            approve("domain/anvernish/book1/worldstate/100-ordinary-life", reviewer="fixture", root=root)
        except ApprovalError as exc:
            assert "independently" in str(exc)
        else:
            raise AssertionError("derived worldstate must not be approved independently")
        approve(INITIAL, reviewer="fixture", root=root)
        approved = approve(ORDINARY_OBS, reviewer="fixture", root=root)
        assert approved["kind"] == "observation"
        observation = load_document(root / "domain/anvernish/book1/scenes/100-ordinary-life/observation.yaml")
        worldstate = load_document(root / "domain/anvernish/book1/scenes/100-ordinary-life/worldstate.yaml")
        assert observation["status"] == "approved"
        assert worldstate["status"] == "approved"
        live_initial = load_document(ROOT / "domain/anvernish/book1/worldstate/initial.yaml")
        live_observation = load_document(ROOT / "domain/anvernish/book1/scenes/100-ordinary-life/observation.yaml")
        assert live_initial["status"] == "approved"
        assert live_observation["status"] == "approved"
        assert observation_is_approved(ORDINARY, root=ROOT)


def test_rejection_stale_history_and_resolution() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _copy_live_continuity(root)
        _approve_ordinary(root)
        after = resolve_state(TAVERN, when="before", root=root)
        assert after["authoritative"] is True
        assert any(item.get("key") == "borrowed-kit" for item in after["entries"])
        reject(ORDINARY_OBS, reviewer="fixture", root=root)
        rejected = resolve_state(TAVERN, when="before", root=root)
        assert not any(item.get("key") == "borrowed-kit" for item in rejected["entries"])
        history_before = list(
            (root / "domain/anvernish/book1/scenes/100-ordinary-life/observations/history").glob("*-observation.yaml")
        )
        observation = load_document(root / "domain/anvernish/book1/scenes/100-ordinary-life/observation.yaml")
        store_observation(ORDINARY, observation, root=root, include_draft=True)
        history_after = list(
            (root / "domain/anvernish/book1/scenes/100-ordinary-life/observations/history").glob("*-observation.yaml")
        )
        assert len(history_after) == len(history_before) + 1
        current = load_document(root / "domain/anvernish/book1/scenes/100-ordinary-life/observation.yaml")
        assert current["status"] == "draft"
        (root / "domain/anvernish/book1/scenes/100-ordinary-life/prose/prose.md").write_text(
            "The watch walks home.\n",
            encoding="utf-8",
        )
        stale = resolve_state(TAVERN, when="before", root=root)
        assert any("stale" in item for item in stale["gaps"])


def test_scope_baseline_and_selection_invalidation() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _copy_live_continuity(root)
        draft = resolve_state(TAVERN, when="before", root=root)
        assert draft["complete"] is False
        assert draft["authoritative"] is False
        _approve_ordinary(root)
        primordial = resolve_state(COLD_OPEN, when="after", root=root, authoritative_only=False)
        present = resolve_state(TAVERN, when="before", root=root)
        assert primordial["scope"] != present["scope"]
        inventory = build_inventory(TAVERN, root=root)
        continuity = [section for section in inventory["sections"] if section["kind"] == "continuity"]
        assert continuity
        assert all("000-cold-open" not in section["source_id"] for section in continuity)
        _store_tavern_selection(root)
        first = load_current_selection(TAVERN, root=root)
        assert first["fresh"] is True
        observation_path = root / "domain/anvernish/book1/scenes/100-ordinary-life/observation.yaml"
        observation = load_document(observation_path)
        observation["events"][0]["summary"] = "Changed after selection."
        observation_path.write_text(yaml.safe_dump(observation, sort_keys=False), encoding="utf-8")
        stale = load_current_selection(TAVERN, root=root)
        assert stale["fresh"] is False


def test_tavern_projection_is_literary_and_relevant() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _copy_live_continuity(root)
        _approve_ordinary(root)
        approve(COLD_OPEN, reviewer="fixture", root=root)
        approve("domain/anvernish/book1/observations/000-cold-open", reviewer="fixture", root=root)
        _store_tavern_selection(root)
        brief = assemble_brief(TAVERN, root=root)
        prompt = render_brief(brief)
        inspection = render_inspection(brief)
        lowered = prompt.lower()
        assert prompt.startswith("1. Authoring assignment")
        assert NOVELIST_ASSIGNMENT.splitlines()[0] in prompt
        assert "returning" in lowered or "watch comes in" in lowered or "coming in" in lowered
        assert "race" in lowered or "last one through my door" in lowered or "scrubs the pots" in lowered
        assert "pots" in lowered
        assert "kit" in lowered or "pack" in lowered or "shield" in lowered
        assert "wash" in lowered
        assert "tonight" in lowered
        assert "mud" in lowered or "worn" in lowered or "barefoot" in lowered or "rag" in lowered
        assert "not established" in lowered or "unspecified" in lowered
        assert "Do not invent a canonical answer" not in prompt
        assert "These matters are not established. Do not invent a canonical answer." not in prompt
        assert prompt.lower().count("from the immediately preceding scene") <= 1
        assert "should not yet be explicitly revealed to the reader" in prompt
        assert "The superior officer's name is not established." in prompt
        assert "You may invent appropriate details" in prompt
        assert NOVELIST_ASSIGNMENT in prompt
        for leak in (
            "observation.yaml",
            "worldstate.yaml",
            "prose_hash",
            "reconciliation",
            "input_hash",
            "state_identities",
            "approval",
            "disposition:",
            "evidence:",
            "worldstate_changes",
        ):
            assert leak not in prompt
        assert "000-cold-open" not in prompt
        assert "barren stone" not in lowered
        assert "veiled accord" not in lowered
        assert "sylvan" not in lowered
        assert "underhollow" not in lowered
        assert "selection_status:" in inspection
        fixture_live = ROOT / "domain/anvernish/book1/scenes/110-tavern-fixture"
        assert not fixture_live.exists()


def test_observer_brief_omits_unrelated_future_and_duplicate_facts() -> None:
    brief = assemble_observe_brief(ORDINARY, root=ROOT, include_draft=True)
    blob = yaml.safe_dump(brief, sort_keys=False).lower()
    assert "state_identities" in brief
    assert all("fact" not in item for item in brief["state_identities"])
    knowledge = " ".join(str(item.get("text") or "") for item in brief.get("knowledge") or []).lower()
    assert "veiled accord" not in knowledge
    assert "underhollow" not in knowledge
    assert "verdant hollow" not in knowledge
    assert brief["prose"]


def test_ordinary_observation_corrections_are_preserved() -> None:
    observation = load_document(ROOT / "domain/anvernish/book1/scenes/100-ordinary-life/observation.yaml")
    history = load_document(
        ROOT / "domain/anvernish/book1/scenes/100-ordinary-life/observations/history/001-observation.yaml"
    )
    assert isinstance(observation, dict) and isinstance(history, dict)
    assert observation["status"] == "approved"
    assert observation_is_approved(ORDINARY, root=ROOT)
    assert history["status"] == "superseded"
    historical_questions = {item["id"]: item["question"] for item in history["unresolved"]}
    assert "different shield" in historical_questions["borrowed-kit-damage"].lower()
    current_text = str(observation).lower()
    assert "different shield" not in current_text
    partnership = next(
        item
        for item in observation["reconciliations"]
        if item.get("key") == "kaelin-partnership"
    )
    assert partnership["disposition"] == "no_recorded_update"
    knowledge_ids = {item["id"] for item in observation["character_knowledge"]}
    assert "fair-haired-soldier-assists" not in knowledge_ids
    event_ids = {item["id"] for item in observation["events"]}
    assert "garrick-assists" in event_ids
    assert "farmers-recognize-captain" in event_ids
    assist = next(item for item in observation["events"] if item["id"] == "garrick-assists")
    assert "not kaelin" in assist["summary"].lower()
    assert resolve("domain/anvernish/book1/observations/history/100-ordinary-life-001").name == "001-observation.yaml"


def test_homeland_compatibility_and_live_unapproved() -> None:
    errors = validate_repo(ROOT)
    assert errors == []
    brief = assemble_brief("references/homeland/design/scenes/house-do-urden")
    rendered = render_brief(brief)
    assert "1. Authoring assignment" not in rendered
    initial = load_document(ROOT / "domain/anvernish/book1/worldstate/initial.yaml")
    ordinary = load_document(ROOT / "domain/anvernish/book1/scenes/100-ordinary-life/observation.yaml")
    cold = load_document(ROOT / "domain/anvernish/book1/scenes/000-cold-open/observation.yaml")
    assert initial["status"] == "approved"
    assert ordinary["status"] == "approved"
    assert cold["status"] == "approved"
    assert observation_is_approved(ORDINARY, root=ROOT)
    assert observation_is_approved(COLD_OPEN, root=ROOT)


if __name__ == "__main__":
    test_explicit_approval_and_separation()
    test_rejection_stale_history_and_resolution()
    test_scope_baseline_and_selection_invalidation()
    test_tavern_projection_is_literary_and_relevant()
    test_observer_brief_omits_unrelated_future_and_duplicate_facts()
    test_ordinary_observation_corrections_are_preserved()
    test_homeland_compatibility_and_live_unapproved()
    print("7 passed")
