"""Architectural checks for observation-journal contributions, history, and supersession."""

from __future__ import annotations

import hashlib
import shutil
import sys
import tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from ndl.approve import approve  # noqa: E402
from ndl.brief import assemble_brief, render_brief  # noqa: E402
from ndl.contributions import accepted_contributions, contribution_id, orphaned_identities  # noqa: E402
from ndl.enrich import decide_enrichment  # noqa: E402
from ndl.history import inspect_scene_revision  # noqa: E402
from ndl.inventory import build_inventory  # noqa: E402
from ndl.observe import ObservationError, store_observation, validate_observation  # noqa: E402
from ndl.prose import replace_scene_prose  # noqa: E402
from ndl.repo import load_document  # noqa: E402
from ndl.resolve import prose_hash, resolve  # noqa: E402
from ndl.selection import load_current_selection, store_selection  # noqa: E402
from ndl.supersede import apply_supersede, preview_supersede  # noqa: E402
from ndl.validate import validate_repo  # noqa: E402
from ndl.worldstate import resolve_state  # noqa: E402

KIMMI = "domain/demo/world/bios/kimmi"
SHOP = "domain/demo/world/locations/watch-shop"
START = "domain/demo/book1/scenes/100-start"
NEXT = "domain/demo/book1/scenes/110-next"
LATER = "domain/demo/book1/scenes/120-later"
CHILD = "domain/demo/book1/scenes/130-childhood"
CHILD_LATER = "domain/demo/book1/scenes/140-childhood-later"
PRESENT_AFTER = "domain/demo/book1/scenes/150-present-after"

PROSE = {
    START: "Kimmi takes the oak staff from the watch shop.\n",
    NEXT: "Kimmi still carries the oak staff past the watch shop.\n",
    LATER: "Kimmi walks on with the oak staff.\n",
    CHILD: "Young Kimmi hides a wooden practice sword under the bed.\n",
    CHILD_LATER: "Young Kimmi checks that the practice sword is still hidden.\n",
    PRESENT_AFTER: "Kimmi returns to Highmere after the childhood memory.\n",
}


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _scene(slug: str, scope: str, order: int, extra: str = "") -> str:
    return (
        f"id: domain/demo/book1/scenes/{slug}\n"
        "type: scene\n"
        "work: domain/demo/book1/work\n"
        "status: draft\n"
        "origin: authored\n"
        f"order: {order}\n"
        f"temporal_scope: {scope}\n"
        "literary_intent: Fixture scene for contribution history.\n"
        "cast:\n  appearing: []\n  impacting: []\n"
        "dependencies:\n  characters: []\n  locations: []\n  factions: []\n  entities: []\n  artifacts: []\n"
        f"{extra}"
    )


def _empty_enrichment() -> dict:
    return {
        "undeclared_established": [],
        "new_named": [],
        "new_unnamed_candidates": [],
        "character_information": [],
        "proposed_canon": [],
    }


def _install_fixture(root: Path) -> None:
    shutil.copytree(ROOT / "schemas", root / "schemas", dirs_exist_ok=True)
    _write(
        root / "domain/demo/book1/work.yaml",
        "id: domain/demo/book1/work\ntype: book\nrole: original\ntitle: Demo\nstatus: draft\ncast_policy: original-cast\n",
    )
    _write(
        root / "domain/demo/world/bios/kimmi.md",
        "---\n"
        "id: domain/demo/world/bios/kimmi\n"
        "type: bio\n"
        "work: domain/demo/book1/work\n"
        "name: Kimmi\n"
        "kind: character\n"
        "status: draft\n"
        "facts:\n"
        "  - statement: Kimmi is a watch captain.\n"
        "    confidence: observed\n"
        "    stance: fact\n"
        "---\n\n"
        "Kimmi is a fixture watch captain.\n",
    )
    _write(
        root / "domain/demo/world/locations/watch-shop.md",
        "---\n"
        "id: domain/demo/world/locations/watch-shop\n"
        "type: article\n"
        "work: domain/demo/book1/work\n"
        "subtype: location\n"
        "status: draft\n"
        "title: Watch shop\n"
        "---\n\n"
        "The watch shop stands on the Highmere square.\n",
    )
    scenes = {
        "100-start": ("book-present", 100),
        "110-next": ("book-present", 110),
        "120-later": ("book-present", 120),
        "130-childhood": ("childhood", 130),
        "140-childhood-later": ("childhood", 140),
        "150-present-after": ("book-present", 150),
    }
    for slug, (scope, order) in scenes.items():
        scene_dir = root / f"domain/demo/book1/scenes/{slug}"
        extra = "beats_id: domain/demo/book1/beats/100-start\n" if slug == "100-start" else ""
        _write(scene_dir / "scene.yaml", _scene(slug, scope, order, extra))
        _write(scene_dir / "prose.md", PROSE[f"domain/demo/book1/scenes/{slug}"])
    _write(
        root / "domain/demo/book1/scenes/100-start/beats.yaml",
        yaml.safe_dump(
            {
                "id": "domain/demo/book1/beats/100-start",
                "type": "beats",
                "work": "domain/demo/book1/work",
                "scene_id": START,
                "status": "draft",
                "beats": [
                    {
                        "id": "take-staff",
                        "order": 1,
                        "beat_type": "gain",
                        "action": "Kimmi acquires the oak staff.",
                    }
                ],
            },
            sort_keys=False,
        ),
    )
    _write(
        root / "domain/demo/book1/scenes/100-start/heatmap.yaml",
        yaml.safe_dump(
            {
                "id": "domain/demo/book1/heatmaps/100-start",
                "type": "heatmap",
                "work": "domain/demo/book1/work",
                "scene_id": START,
                "intent": "prescribed",
                "rubric": "fantasy.v2",
                "status": "draft",
                "scores": [
                    {
                        "dimension": "pacing",
                        "value": 3,
                        "rationale": "Fixture pace.",
                        "locator": "scene",
                        "confidence": "high",
                    }
                ],
            },
            sort_keys=False,
        ),
    )
    _write(
        root / "domain/demo/book1/worldstate/initial.yaml",
        yaml.safe_dump(
            {
                "id": "domain/demo/book1/worldstate/initial",
                "type": "world-state",
                "work": "domain/demo/book1/work",
                "kind": "initial",
                "status": "approved",
                "scopes": [
                    {
                        "id": "childhood",
                        "entries": [
                            {
                                "subject": KIMMI,
                                "dimension": "location",
                                "key": "current",
                                "fact": "Kimmi is at home.",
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
                                "subject": SHOP,
                                "dimension": "location",
                                "key": "square",
                                "fact": "The watch shop stands on the Highmere square.",
                                "presence": "known",
                                "duration": "enduring",
                                "sources": ["fixture"],
                            },
                        ],
                    },
                ],
            },
            sort_keys=False,
        ),
    )
    approve("domain/demo/book1/worldstate/initial", reviewer="fixture", root=root)


def _reconcile(scene_id: str, root: Path) -> list[dict]:
    prior = resolve_state(scene_id, when="before", root=root)
    found = []
    for entry in prior.get("entries") or []:
        found.append(
            {
                "subject": entry.get("subject"),
                "dimension": entry.get("dimension"),
                "key": entry.get("key"),
                "disposition": "no_recorded_update",
            }
        )
    return found


def _observation(
    scene_id: str,
    root: Path,
    *,
    changes: list[dict] | None = None,
    enrichment: dict | None = None,
) -> dict:
    prose = (root / scene_id.replace("domain/demo/book1/scenes/", "domain/demo/book1/scenes/") / "prose.md")
    # scene_id is domain/demo/book1/scenes/<slug>
    prose_path = root / "domain/demo/book1/scenes" / scene_id.rsplit("/", 1)[-1] / "prose.md"
    body = prose_path.read_text(encoding="utf-8")
    excerpt = body.strip().split(".")[0]
    record = {
        "id": f"domain/demo/book1/observations/{scene_id.rsplit('/', 1)[-1]}",
        "type": "narrative-observation",
        "work": "domain/demo/book1/work",
        "scene_id": scene_id,
        "status": "draft",
        "scope": "book-present",
        "prose_ref": f"domain/demo/book1/scenes/{scene_id.rsplit('/', 1)[-1]}/prose.md",
        "prose_hash": prose_hash(body),
        "prior_state": {
            "authoritative": True,
            "initial_baseline": "approved",
            "complete": True,
            "include_draft": False,
        },
        "events": [
            {
                "id": "page-event",
                "summary": excerpt,
                "basis": "explicit",
                "evidence": [{"excerpt": excerpt, "basis": "explicit"}],
            }
        ],
        "worldstate_changes": changes or [],
        "immediate_continuity": [],
        "new_facts": [],
        "character_knowledge": [],
        "reader_revelations": [],
        "unresolved": [],
        "conflicts": [],
        "reconciliations": _reconcile(scene_id, root),
        "enrichment": enrichment or _empty_enrichment(),
    }
    return record


def _staff_change(scene_id: str, excerpt: str, *, support: str = "establish", depends_on: list[str] | None = None) -> dict:
    change = {
        "id": "staff-possession",
        "subject": KIMMI,
        "dimension": "possessions",
        "key": "oak-staff",
        "fact": "Kimmi carries the oak staff.",
        "effect": "establish",
        "duration": "enduring",
        "confidence": "observed",
        "stance": "fact",
        "sources": [scene_id],
        "support": support,
        "claim_id": "kimmi-oak-staff",
        "evidence": [{"excerpt": excerpt, "basis": "explicit"}],
    }
    if depends_on:
        change["depends_on"] = depends_on
    return change


def _approve_scene(scene_id: str, root: Path) -> None:
    approve(scene_id, reviewer="fixture", root=root)
    approve(f"domain/demo/book1/observations/{scene_id.rsplit('/', 1)[-1]}", reviewer="fixture", root=root)


def _store_and_approve(scene_id: str, root: Path, record: dict, *, accept: list[str] | None = None, reject: list[str] | None = None) -> None:
    store_observation(scene_id, record, root=root)
    if accept or reject:
        decide_enrichment(scene_id, accept=accept or [], reject=reject or [], reviewer="fixture", root=root)
    _approve_scene(scene_id, root)


def _fact(resolved: dict, key: str) -> str | None:
    for entry in resolved.get("entries") or []:
        if entry.get("key") == key:
            return str(entry.get("fact") or "")
    return None


def test_provenance_and_foundational_survival() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _install_fixture(root)
        record = _observation(
            START,
            root,
            changes=[_staff_change(START, "oak staff")],
        )
        _store_and_approve(START, root, record)
        later = resolve_state(NEXT, when="before", root=root)
        staff = next(item for item in later["entries"] if item.get("key") == "oak-staff")
        assert staff["origin"] == START
        assert staff["observation_id"] == "domain/demo/book1/observations/100-start"
        assert staff["prose_hash"] == prose_hash(PROSE[START])
        assert staff["observation_revision"] == 1
        apply_supersede(scene=START, reviewer="fixture", root=root)
        after = resolve_state(NEXT, when="before", root=root)
        assert _fact(after, "oak-staff") is None
        assert _fact(after, "sword") == "Kimmi carries a sword."
        earlier = resolve_state(START, when="before", root=root)
        assert _fact(earlier, "sword") == "Kimmi carries a sword."
        assert _fact(earlier, "oak-staff") is None


def test_independent_support_and_repeat_is_not_support() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _install_fixture(root)
        first = _observation(
            START,
            root,
            changes=[_staff_change(START, "oak staff")],
            enrichment={
                **_empty_enrichment(),
                "proposed_canon": [
                    {
                        "id": "shop-square",
                        "summary": "The watch shop stands on the Highmere square.",
                        "basis": "explicit",
                        "support": "establish",
                        "claim_id": "shop-square",
                        "evidence": [{"excerpt": "watch shop", "basis": "explicit"}],
                    }
                ],
            },
        )
        _store_and_approve(START, root, first, accept=["shop-square"])
        second = _observation(
            NEXT,
            root,
            changes=[
                _staff_change(
                    NEXT,
                    "oak staff",
                    support="repeat",
                    depends_on=["domain/demo/book1/observations/100-start@1#staff-possession"],
                )
            ],
            enrichment={
                **_empty_enrichment(),
                "proposed_canon": [
                    {
                        "id": "shop-square-confirm",
                        "summary": "The watch shop stands on the Highmere square.",
                        "basis": "explicit",
                        "support": "confirm",
                        "claim_id": "shop-square",
                        "depends_on": ["shop-square"],
                        "evidence": [{"excerpt": "watch shop", "basis": "explicit"}],
                    }
                ],
            },
        )
        _store_and_approve(NEXT, root, second, accept=["shop-square-confirm"])
        apply_supersede(scene=START, reviewer="fixture", root=root)
        later = resolve_state(LATER, when="before", root=root)
        assert _fact(later, "square") == "The watch shop stands on the Highmere square."
        assert _fact(later, "oak-staff") is None
        later_text = " ".join(item.get("summary") or "" for item in accepted_contributions(LATER, root=root))
        assert "The watch shop stands on the Highmere square." in later_text


def test_planned_events_do_not_establish_realized_state() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _install_fixture(root)
        record = _observation(START, root, changes=[_staff_change(START, "oak staff")])
        _store_and_approve(START, root, record)
        apply_supersede(scene=START, reviewer="fixture", root=root)
        beats = load_document(root / "domain/demo/book1/scenes/100-start/beats.yaml")
        assert isinstance(beats, dict)
        assert beats["beats"][0]["action"] == "Kimmi acquires the oak staff."
        later = resolve_state(NEXT, when="before", root=root)
        assert _fact(later, "oak-staff") is None


def test_enrichment_lifecycle_rejection_and_no_canon_mutation() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _install_fixture(root)
        bio_before = (root / "domain/demo/world/bios/kimmi.md").read_text(encoding="utf-8")
        shop_before = (root / "domain/demo/world/locations/watch-shop.md").read_text(encoding="utf-8")
        enrichment = _empty_enrichment()
        enrichment["character_information"] = [
            {
                "id": "kimmi-staff-habit",
                "summary": "Kimmi keeps the oak staff within reach.",
                "subject": KIMMI,
                "basis": "explicit",
                "support": "establish",
                "claim_id": "kimmi-staff-habit",
                "evidence": [{"excerpt": "oak staff", "basis": "explicit"}],
            }
        ]
        enrichment["proposed_canon"] = [
            {
                "id": "rejected-shop-claim",
                "summary": "The watch shop sells ceremonial cloaks.",
                "basis": "inferred",
                "evidence": [{"excerpt": "watch shop", "basis": "inferred"}],
            }
        ]
        enrichment["new_named"] = [
            {
                "id": "named-harl",
                "summary": "A watch soldier named Harl appears.",
                "name": "Harl",
                "basis": "explicit",
                "evidence": [{"excerpt": "Kimmi takes the oak staff", "basis": "explicit"}],
            }
        ]
        record = _observation(START, root, enrichment=enrichment)
        store_observation(START, record, root=root)
        decide_enrichment(
            START,
            accept=["kimmi-staff-habit", "named-harl"],
            reject=["rejected-shop-claim"],
            reviewer="fixture",
            root=root,
        )
        _approve_scene(START, root)
        assert (root / "domain/demo/world/bios/kimmi.md").read_text(encoding="utf-8") == bio_before
        assert (root / "domain/demo/world/locations/watch-shop.md").read_text(encoding="utf-8") == shop_before
        stub = load_document(root / "domain/demo/world/bios/harl.md")
        assert isinstance(stub, dict)
        assert stub["scene_derived"] is True
        assert stub["origin_scene"] == START
        later_inventory = build_inventory(NEXT, root=root)
        texts = " ".join(section.get("text") or "" for section in later_inventory["sections"])
        assert "Kimmi keeps the oak staff within reach." in texts
        assert "ceremonial cloaks" not in texts
        contributions = accepted_contributions(NEXT, root=root)
        habit = next(item for item in contributions if item["item_id"] == "kimmi-staff-habit")
        assert habit["id"] == contribution_id(
            load_document(root / "domain/demo/book1/scenes/100-start/observation.yaml"),
            "kimmi-staff-habit",
        )
        assert habit["approval"]["reviewer"] == "fixture"
        earlier = accepted_contributions(START, root=root)
        assert earlier == []


def test_rejected_and_invalid_evidence() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _install_fixture(root)
        enrichment = _empty_enrichment()
        enrichment["proposed_canon"] = [
            {
                "id": "bad-evidence",
                "summary": "A fact the page does not contain.",
                "basis": "explicit",
                "evidence": [{"excerpt": "the staff was damaged", "basis": "explicit"}],
            }
        ]
        record = _observation(START, root, enrichment=enrichment)
        errors = validate_observation(record, START, root=root)
        assert any("excerpt was not found" in error for error in errors)
        try:
            store_observation(START, record, root=root)
        except ObservationError:
            pass
        else:
            raise AssertionError("invalid enrichment evidence should not store")


def test_temporal_cross_scope_projection() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _install_fixture(root)
        childhood = _observation(
            CHILD,
            root,
            changes=[
                {
                    "id": "hidden-sword",
                    "subject": KIMMI,
                    "dimension": "possessions",
                    "key": "practice-sword",
                    "fact": "Kimmi hides a wooden practice sword under the bed.",
                    "effect": "establish",
                    "duration": "temporary",
                    "confidence": "observed",
                    "stance": "fact",
                    "sources": [CHILD],
                    "evidence": [{"excerpt": "practice sword", "basis": "explicit"}],
                }
            ],
            enrichment={
                **_empty_enrichment(),
                "character_information": [
                    {
                        "id": "childhood-hiding",
                        "summary": "As a child, Kimmi hid things under the bed.",
                        "subject": KIMMI,
                        "basis": "explicit",
                        "true_in": "childhood",
                        "evidence": [{"excerpt": "under the bed", "basis": "explicit"}],
                    },
                    {
                        "id": "enduring-habit",
                        "summary": "Kimmi still hides important things.",
                        "subject": KIMMI,
                        "basis": "inferred",
                        "true_in": "book-present",
                        "evidence": [{"excerpt": "Young Kimmi hides", "basis": "inferred"}],
                    },
                ],
            },
        )
        _store_and_approve(CHILD, root, childhood, accept=["childhood-hiding", "enduring-habit"])
        later_child = " ".join(
            section.get("text") or "" for section in build_inventory(CHILD_LATER, root=root)["sections"]
        )
        assert "As a child, Kimmi hid things under the bed." in later_child
        present = resolve_state(PRESENT_AFTER, when="before", root=root)
        assert _fact(present, "practice-sword") is None
        present_text = " ".join(
            section.get("text") or "" for section in build_inventory(PRESENT_AFTER, root=root)["sections"]
        )
        assert "As a child, Kimmi hid things under the bed." not in present_text
        assert "Kimmi still hides important things." in present_text
        earlier_present = " ".join(
            section.get("text") or "" for section in build_inventory(NEXT, root=root)["sections"]
        )
        assert "Kimmi still hides important things." not in earlier_present


def test_preview_group_supersession_orphans_and_stale_selection() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _install_fixture(root)
        enrichment = _empty_enrichment()
        enrichment["new_named"] = [
            {
                "id": "named-harl",
                "summary": "A watch soldier named Harl appears.",
                "name": "Harl",
                "basis": "explicit",
                "evidence": [{"excerpt": "Kimmi takes the oak staff", "basis": "explicit"}],
            }
        ]
        start = _observation(START, root, changes=[_staff_change(START, "oak staff")], enrichment=enrichment)
        _store_and_approve(START, root, start, accept=["named-harl"])
        later_scene = load_document(root / "domain/demo/book1/scenes/120-later/scene.yaml")
        assert isinstance(later_scene, dict)
        later_scene["cast"] = {
            "appearing": [{"name": "Harl", "id": "domain/demo/world/bios/harl", "familiarity": "stranger"}],
            "impacting": [],
        }
        (root / "domain/demo/book1/scenes/120-later/scene.yaml").write_text(
            yaml.safe_dump(later_scene, sort_keys=False, allow_unicode=True),
            encoding="utf-8",
        )
        nxt = _observation(
            NEXT,
            root,
            changes=[
                _staff_change(
                    NEXT,
                    "oak staff",
                    support="repeat",
                    depends_on=["staff-possession"],
                )
            ],
        )
        _store_and_approve(NEXT, root, nxt)
        later_obs = _observation(LATER, root)
        _store_and_approve(LATER, root, later_obs)
        inventory = build_inventory(LATER, root=root)
        section = inventory["sections"][0]
        store_selection(
            LATER,
            {
                "selected": [
                    {
                        "source_id": section["source_id"],
                        "section_id": section["section_id"],
                        "rationale": "Fixture selection.",
                    }
                ],
                "projection": [
                    {
                        "kind": section.get("kind") or "knowledge",
                        "text": section.get("text") or "Fixture.",
                        "sources": [{"source_id": section["source_id"], "section_id": section["section_id"]}],
                    }
                ],
            },
            root=root,
        )
        before_hashes = {
            path: _sha(path)
            for path in (root / "domain/demo/book1").rglob("*")
            if path.is_file()
        }
        preview = preview_supersede(start=START, end=NEXT, root=root)
        after_hashes = {
            path: _sha(path)
            for path in (root / "domain/demo/book1").rglob("*")
            if path.is_file()
        }
        assert before_hashes == after_hashes
        assert preview["applied"] is False
        assert {item["scene_id"] for item in preview["scenes"]} == {START, NEXT}
        assert any(item["id"] == "domain/demo/world/bios/harl" for item in preview["orphaned_identities"])
        assert LATER in preview["affected_downstream_prose"]
        assert LATER in preview["stale_context_selections"]
        assert any(item["scene_id"] == LATER for item in preview["affected_scene_cards"])
        assert preview["unsupported_downstream_observations"]
        later_prose_before = (root / "domain/demo/book1/scenes/120-later/prose.md").read_text(encoding="utf-8")
        apply_supersede(start=START, end=NEXT, reviewer="fixture", root=root)
        assert (root / "domain/demo/book1/scenes/120-later/prose.md").read_text(encoding="utf-8") == later_prose_before
        start_scene = load_document(root / "domain/demo/book1/scenes/100-start/scene.yaml")
        next_scene = load_document(root / "domain/demo/book1/scenes/110-next/scene.yaml")
        assert start_scene["status"] == "superseded"
        assert next_scene["status"] == "superseded"
        orphans = orphaned_identities(root / "domain/demo/book1", root=root)
        assert any(item["id"] == "domain/demo/world/bios/harl" for item in orphans)
        assert (root / "domain/demo/world/bios/harl.md").is_file()
        later_text = " ".join(section.get("text") or "" for section in build_inventory(LATER, root=root)["sections"])
        assert "Kimmi keeps the oak staff within reach." not in later_text
        selection = load_current_selection(LATER, root=root)
        assert selection["fresh"] is False
        brief = assemble_brief(LATER, root=root)
        assert brief["selection"]["fresh"] is False
        recovered = inspect_scene_revision(START, 1, root=root)
        assert recovered["contributes_to_active_context"] is False
        assert "Kimmi takes the oak staff from the watch shop." in recovered["files"]["prose"]
        assert "take-staff" in recovered["files"]["beats"]
        assert recovered["approvals"]
        historical = list((root / "domain/demo/book1/approvals/history").glob("100-start-*-*.yaml"))
        assert historical
        assert resolve("domain/demo/book1/revisions/100-start-001", root=root).name == "manifest.yaml"
        later_after = resolve_state(LATER, when="before", root=root)
        assert _fact(later_after, "oak-staff") is None
        later_observation = load_document(root / "domain/demo/book1/scenes/120-later/observation.yaml")
        assert isinstance(later_observation, dict)
        assert later_observation["status"] == "approved"


def test_group_supersession_rolls_back_on_failure() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _install_fixture(root)
        _store_and_approve(START, root, _observation(START, root, changes=[_staff_change(START, "oak staff")]))
        _store_and_approve(NEXT, root, _observation(NEXT, root))
        import ndl.supersede as supersede_mod

        original = supersede_mod._mark_superseded

        def boom(scene_id: str, *, root: Path) -> None:
            if scene_id == NEXT:
                raise RuntimeError("fixture group failure")
            original(scene_id, root=root)

        supersede_mod._mark_superseded = boom
        try:
            try:
                apply_supersede(start=START, end=NEXT, reviewer="fixture", root=root)
            except RuntimeError:
                pass
            else:
                raise AssertionError("expected group supersession failure")
        finally:
            supersede_mod._mark_superseded = original
        start_scene = load_document(root / "domain/demo/book1/scenes/100-start/scene.yaml")
        next_scene = load_document(root / "domain/demo/book1/scenes/110-next/scene.yaml")
        assert start_scene["status"] == "draft"
        assert next_scene["status"] == "draft"
        later = resolve_state(LATER, when="before", root=root)
        assert _fact(later, "oak-staff") == "Kimmi carries the oak staff."


def test_prose_and_approval_history() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _install_fixture(root)
        replace_scene_prose(START, "Kimmi takes the oak staff from the watch shop and nods.\n", root=root)
        history = list((root / "domain/demo/book1/scenes/100-start/prose/revisions").glob("prose-v*.md"))
        assert len(history) == 1
        assert "from the watch shop." in history[0].read_text(encoding="utf-8")
        approve(START, reviewer="fixture", root=root)
        approve(START, reviewer="second", root=root)
        archived = list((root / "domain/demo/book1/approvals/history").glob("100-start-prose-*.yaml"))
        assert archived
        historical = load_document(archived[0])
        assert isinstance(historical, dict)
        assert historical["historical"] is True
        assert historical["reviewer"] == "fixture"


def test_live_anvernish_untouched_and_repo_valid() -> None:
    live_files = [
        ROOT / "domain/anvernish/book1/scenes/000-cold-open/prose/prose.md",
        ROOT / "domain/anvernish/book1/scenes/100-ordinary-life/prose/prose.md",
        ROOT / "domain/anvernish/book1/scenes/110-tavern/prose/prose.md",
        ROOT / "domain/anvernish/book1/scenes/120-outside-tavern/prose/prose.md",
        ROOT / "domain/anvernish/book1/scenes/130-childhood/prose/prose.md",
        ROOT / "domain/anvernish/book1/worldstate/initial.yaml",
    ]
    before = {path: _sha(path) for path in live_files if path.is_file()}
    errors = validate_repo(ROOT)
    assert errors == [], errors
    after = {path: _sha(path) for path in live_files if path.is_file()}
    assert before == after
    initial = load_document(ROOT / "domain/anvernish/book1/worldstate/initial.yaml")
    assert isinstance(initial, dict)
    assert initial["status"] == "approved"


if __name__ == "__main__":
    test_provenance_and_foundational_survival()
    test_independent_support_and_repeat_is_not_support()
    test_planned_events_do_not_establish_realized_state()
    test_enrichment_lifecycle_rejection_and_no_canon_mutation()
    test_rejected_and_invalid_evidence()
    test_temporal_cross_scope_projection()
    test_preview_group_supersession_orphans_and_stale_selection()
    test_group_supersession_rolls_back_on_failure()
    test_prose_and_approval_history()
    test_live_anvernish_untouched_and_repo_valid()
    print("10 passed")
