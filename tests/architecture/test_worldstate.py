"""Architectural checks for worldstate identity, resolution, and compatibility."""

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
from ndl.brief import assemble_brief, render_brief  # noqa: E402
from ndl.inventory import build_inventory  # noqa: E402
from ndl.observe import derive_worldstate  # noqa: E402
from ndl.repo import load_document  # noqa: E402
from ndl.resolve import prose_hash, read_prose, resolve  # noqa: E402
from ndl.validate import validate_repo  # noqa: E402
from ndl.worldstate import canonical_subject, resolve_state, resolve_worldstate  # noqa: E402

COLD_OPEN = "domain/anvernish/book1/scenes/000-cold-open"
ORDINARY = "domain/anvernish/book1/scenes/100-ordinary-life"
KIMMI = "domain/anvernish/world/bios/kimmi"
KAELIN = "domain/anvernish/world/bios/kaelin"


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _scene(slug: str, scope: str, order: int | None) -> str:
    order_line = f"order: {order}\n" if order is not None else ""
    return (
        f"id: domain/demo/book1/scenes/{slug}\n"
        "type: scene\n"
        "work: domain/demo/book1/work\n"
        "status: draft\n"
        "origin: authored\n"
        f"{order_line}"
        f"temporal_scope: {scope}\n"
        "literary_intent: Fixture scene for worldstate resolution.\n"
        "cast:\n  appearing: []\n  impacting: []\n"
        "dependencies:\n  characters: []\n  locations: []\n  factions: []\n  entities: []\n  artifacts: []\n"
    )


def _hash(text: str) -> str:
    return prose_hash(text)


def _install_fixture(root: Path) -> None:
    _write(
        root / "domain/demo/book1/work.yaml",
        "id: domain/demo/book1/work\ntype: book\nrole: original\ntitle: Demo\nstatus: draft\ncast_policy: original-cast\n",
    )
    scenes = {
        "000-history": ("primordial", None, "A barren world waits."),
        "100-start": ("book-present", 100, "Kimmi carries a sword and a shield."),
        "110-next": ("book-present", 110, "Kimmi keeps the sword and loses the shield."),
        "120-gap": ("book-present", 120, "The watch continues toward town."),
        "130-conflict": ("book-present", 130, "Two records disagree about the sword."),
    }
    for slug, (scope, order, prose) in scenes.items():
        scene_dir = root / f"domain/demo/book1/scenes/{slug}"
        _write(scene_dir / "scene.yaml", _scene(slug, scope, order))
        _write(scene_dir / "prose.md", prose + "\n")

    _write(
        root / "domain/demo/book1/worldstate/initial.yaml",
        yaml.safe_dump(_initial_doc("approved"), sort_keys=False),
    )
    start_prose = "Kimmi carries a sword and a shield."
    _write(
        root / "domain/demo/book1/scenes/100-start/worldstate.yaml",
        yaml.safe_dump(_start_worldstate(start_prose), sort_keys=False),
    )
    next_prose = "Kimmi keeps the sword and loses the shield."
    _write(
        root / "domain/demo/book1/scenes/110-next/worldstate.yaml",
        yaml.safe_dump(
            {
                "id": "domain/demo/book1/worldstate/110-next",
                "type": "world-state",
                "work": "domain/demo/book1/work",
                "kind": "scene",
                "after": "domain/demo/book1/scenes/110-next",
                "scope": "book-present",
                "prose_hash": _hash(next_prose),
                "status": "approved",
                "changes": [
                    {
                        "id": "lose-dagger",
                        "subject": KIMMI,
                        "dimension": "possessions",
                        "key": "dagger",
                        "before": "Kimmi now carries a dagger.",
                        "fact": "Kimmi no longer carries a dagger.",
                        "effect": "end",
                        "duration": "enduring",
                        "confidence": "observed",
                        "stance": "fact",
                        "sources": ["fixture"],
                    }
                ],
            },
            sort_keys=False,
        ),
    )
    history_prose = "A barren world waits."
    _write(
        root / "domain/demo/book1/scenes/000-history/worldstate.yaml",
        yaml.safe_dump(
            {
                "id": "domain/demo/book1/worldstate/000-history",
                "type": "world-state",
                "work": "domain/demo/book1/work",
                "kind": "scene",
                "after": "domain/demo/book1/scenes/000-history",
                "scope": "primordial",
                "prose_hash": _hash(history_prose),
                "status": "approved",
                "changes": [
                    {
                        "id": "history-sword",
                        "subject": KIMMI,
                        "dimension": "possessions",
                        "key": "sword",
                        "fact": "A historical sword exists.",
                        "effect": "establish",
                        "confidence": "observed",
                        "stance": "fact",
                        "sources": ["fixture"],
                    }
                ],
            },
            sort_keys=False,
        ),
    )
    _authorize_fixture(root)


def _authorize_fixture(root: Path) -> None:
    initial = root / "domain/demo/book1/worldstate/initial.yaml"
    if initial.is_file():
        loaded = load_document(initial)
        if isinstance(loaded, dict) and loaded.get("status") == "approved":
            approve("domain/demo/book1/worldstate/initial", reviewer="fixture", root=root)
    scenes = root / "domain/demo/book1/scenes"
    if not scenes.is_dir():
        return
    for scene_dir in scenes.iterdir():
        worldstate_path = scene_dir / "worldstate.yaml"
        if not worldstate_path.is_file():
            continue
        scene_id = f"domain/demo/book1/scenes/{scene_dir.name}"
        worldstate = load_document(worldstate_path)
        approved = isinstance(worldstate, dict) and worldstate.get("status") == "approved"
        _write_observation_from_worldstate(root, scene_id)
        if approved:
            approve(scene_id, reviewer="fixture", root=root)
            approve(f"domain/demo/book1/observations/{scene_dir.name}", reviewer="fixture", root=root)


def _write_observation_from_worldstate(root: Path, scene_id: str) -> None:
    slug = scene_id.rsplit("/", 1)[-1]
    worldstate = load_document(root / f"domain/demo/book1/scenes/{slug}/worldstate.yaml")
    if not isinstance(worldstate, dict):
        return
    prose = read_prose(scene_id, root=root)
    excerpt = prose.strip() or "fixture"
    changes = []
    for change in worldstate.get("changes") or []:
        if not isinstance(change, dict):
            continue
        item = dict(change)
        item.setdefault("evidence", [{"excerpt": excerpt[:80], "basis": "explicit"}])
        item.setdefault("confidence", "observed")
        item.setdefault("stance", "fact")
        item.setdefault("sources", [scene_id])
        changes.append(item)
    observation = {
        "id": f"domain/demo/book1/observations/{slug}",
        "type": "narrative-observation",
        "work": "domain/demo/book1/work",
        "scene_id": scene_id,
        "status": "draft",
        "scope": worldstate.get("scope"),
        "prose_ref": f"domain/demo/book1/scenes/{slug}/prose.md",
        "prose_hash": worldstate.get("prose_hash") or prose_hash(prose),
        "prior_state": {
            "authoritative": True,
            "initial_baseline": "approved",
            "complete": True,
            "include_draft": False,
        },
        "events": [],
        "worldstate_changes": changes,
        "immediate_continuity": [],
        "new_facts": [],
        "character_knowledge": [],
        "reader_revelations": [],
        "unresolved": [],
        "conflicts": [],
        "reconciliations": [],
        "freshness": "current",
    }
    path = root / f"domain/demo/book1/scenes/{slug}/observation.yaml"
    path.write_text(yaml.safe_dump(observation, sort_keys=False), encoding="utf-8")
    derived = derive_worldstate(observation, scene_id, root=root)
    (root / f"domain/demo/book1/scenes/{slug}/worldstate.yaml").write_text(
        yaml.safe_dump(derived, sort_keys=False),
        encoding="utf-8",
    )


def _initial_doc(status: str) -> dict:
    return {
        "id": "domain/demo/book1/worldstate/initial",
        "type": "world-state",
        "work": "domain/demo/book1/work",
        "kind": "initial",
        "status": status,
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
                        "dimension": "capabilities",
                        "key": "physical-strength",
                        "fact": "Kimmi is extraordinarily strong.",
                        "presence": "known",
                        "duration": "enduring",
                        "sources": ["fixture"],
                    },
                    {
                        "subject": KIMMI,
                        "dimension": "capabilities",
                        "key": "healing",
                        "fact": "Kimmi heals faster than most people.",
                        "presence": "known",
                        "duration": "enduring",
                        "sources": ["fixture"],
                    },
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
                        "dimension": "possessions",
                        "key": "shield",
                        "fact": "Kimmi carries a shield.",
                        "presence": "known",
                        "duration": "enduring",
                        "sources": ["fixture"],
                    },
                    {
                        "subject": KIMMI,
                        "dimension": "condition",
                        "key": "tired",
                        "fact": "Kimmi is tired.",
                        "presence": "known",
                        "duration": "temporary",
                        "sources": ["fixture"],
                    },
                    {
                        "subject": KIMMI,
                        "dimension": "condition",
                        "key": "armed",
                        "fact": "Kimmi is armed.",
                        "presence": "known",
                        "duration": "temporary",
                        "sources": ["fixture"],
                    },
                    {
                        "subject": KIMMI,
                        "dimension": "relationship",
                        "key": "kaelin-partnership",
                        "fact": "Kimmi and Kaelin already work as partners.",
                        "presence": "known",
                        "duration": "enduring",
                        "sources": ["fixture"],
                    },
                    {
                        "subject": KAELIN,
                        "dimension": "capabilities",
                        "key": "power",
                        "fact": "Kaelin has not yet discovered Power.",
                        "presence": "absent",
                        "duration": "enduring",
                        "sources": ["fixture"],
                    },
                    {
                        "subject": "the-watch",
                        "dimension": "authority",
                        "key": "superior-name",
                        "fact": "The superior officer's name is not established.",
                        "presence": "unknown",
                        "duration": "enduring",
                        "sources": ["fixture"],
                    },
                ],
            },
        ],
    }


def _start_worldstate(prose: str) -> dict:
    return {
        "id": "domain/demo/book1/worldstate/100-start",
        "type": "world-state",
        "work": "domain/demo/book1/work",
        "kind": "scene",
        "after": "domain/demo/book1/scenes/100-start",
        "scope": "book-present",
        "prose_hash": _hash(prose),
        "status": "approved",
        "changes": [
            {
                "id": "lose-shield",
                "subject": KIMMI,
                "dimension": "possessions",
                "key": "shield",
                "before": "Kimmi carries a shield.",
                "fact": "Kimmi no longer carries a shield.",
                "presence": "absent",
                "effect": "end",
                "duration": "enduring",
                "event": "Kimmi sets the shield down.",
                "status": "approved",
                "confidence": "observed",
                "stance": "fact",
                "sources": ["fixture"],
            },
            {
                "id": "gain-dagger",
                "subject": KIMMI,
                "dimension": "possessions",
                "key": "dagger",
                "fact": "Kimmi now carries a dagger.",
                "effect": "establish",
                "duration": "enduring",
                "confidence": "observed",
                "stance": "fact",
                "sources": ["fixture"],
            },
            {
                "id": "strength-change",
                "subject": KIMMI,
                "dimension": "capabilities",
                "key": "physical-strength",
                "before": "Kimmi is extraordinarily strong.",
                "fact": "Kimmi is stronger after the fight.",
                "effect": "change",
                "duration": "enduring",
                "confidence": "observed",
                "stance": "fact",
                "sources": ["fixture"],
            },
            {
                "id": "end-tired",
                "subject": KIMMI,
                "dimension": "condition",
                "key": "tired",
                "before": "Kimmi is tired.",
                "fact": "Kimmi is no longer tired.",
                "effect": "end",
                "duration": "temporary",
                "confidence": "observed",
                "stance": "fact",
                "sources": ["fixture"],
            },
            {
                "id": "rejected-healing",
                "subject": KIMMI,
                "dimension": "capabilities",
                "key": "healing",
                "fact": "Kimmi can heal others.",
                "effect": "change",
                "status": "rejected",
                "confidence": "inferred",
                "stance": "speculation",
                "sources": ["fixture"],
            },
        ],
    }


def _entry(resolved: dict, subject: str, dimension: str, key: str) -> dict | None:
    for collection in (resolved.get("entries") or [], resolved.get("ended") or []):
        for item in collection:
            if item.get("subject") == subject and item.get("dimension") == dimension and item.get("key") == key:
                return item
    return None


def _copy_schemas(root: Path) -> None:
    shutil.copytree(ROOT / "schemas", root / "schemas", dirs_exist_ok=True)


def test_keyed_conditions_are_independently_addressable() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _install_fixture(root)
        before = resolve_state("domain/demo/book1/scenes/100-start", when="before", root=root)
        assert _entry(before, KIMMI, "capabilities", "physical-strength")
        assert _entry(before, KIMMI, "capabilities", "healing")
        assert _entry(before, KIMMI, "possessions", "sword")
        assert _entry(before, KIMMI, "possessions", "shield")
        after = resolve_state(
            "domain/demo/book1/scenes/100-start",
            when="after",
            entity=KIMMI,
            root=root,
        )
        assert _entry(after, KIMMI, "capabilities", "physical-strength")["fact"] == "Kimmi is stronger after the fight."
        assert _entry(after, KIMMI, "capabilities", "healing")["fact"] == "Kimmi heals faster than most people."
        assert _entry(after, KIMMI, "possessions", "sword")["fact"] == "Kimmi carries a sword."
        assert _entry(after, KIMMI, "possessions", "dagger")["fact"] == "Kimmi now carries a dagger."
        ended_shield = _entry(after, KIMMI, "possessions", "shield")
        assert ended_shield and ended_shield["presence"] == "ended"
        assert _entry(after, KIMMI, "condition", "tired")["presence"] == "ended"
        assert _entry(after, KIMMI, "condition", "armed")["fact"] == "Kimmi is armed."
        later = resolve_state("domain/demo/book1/scenes/110-next", when="after", root=root)
        assert _entry(later, KIMMI, "possessions", "sword")["fact"] == "Kimmi carries a sword."
        assert _entry(later, KIMMI, "possessions", "dagger")["presence"] == "ended"
        assert later["conflicts"] == []
        assert later["complete"] is True


def test_temporal_scope_resolves_before_sidecar_exists() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _install_fixture(root)
        (root / "domain/demo/book1/scenes/100-start/worldstate.yaml").unlink()
        observation = root / "domain/demo/book1/scenes/100-start/observation.yaml"
        if observation.is_file():
            observation.unlink()
        resolved = resolve_state("domain/demo/book1/scenes/100-start", when="before", root=root)
        assert resolved["scope"] == "book-present"
        assert _entry(resolved, KIMMI, "capabilities", "physical-strength")
        live_cold = load_document(ROOT / "domain/anvernish/book1/scenes/000-cold-open/scene.yaml")
        live_ordinary = load_document(ROOT / "domain/anvernish/book1/scenes/100-ordinary-life/scene.yaml")
        assert isinstance(live_cold, dict) and isinstance(live_ordinary, dict)
        assert live_cold.get("temporal_scope")
        assert live_ordinary.get("temporal_scope")
        primordial = resolve_state(COLD_OPEN, when="before", root=ROOT, authoritative_only=False)
        present = resolve_state(ORDINARY, when="before", root=ROOT, authoritative_only=False)
        assert primordial["scope"] == live_cold["temporal_scope"]
        assert present["scope"] == live_ordinary["temporal_scope"]
        assert primordial["scope"] != present["scope"]
        childhood = resolve_state(
            "domain/anvernish/book1/scenes/130-childhood",
            when="before",
            root=ROOT,
            authoritative_only=False,
        )
        assert childhood["scope"] == "childhood"
        assert childhood["scope"] != present["scope"]
        kimmi_age = _entry(childhood, "domain/anvernish/world/bios/kimmi", "identity", "age")
        weave_sight = _entry(childhood, "domain/anvernish/world/bios/kaelin", "capabilities", "weave-sight")
        assert kimmi_age is not None and kimmi_age["fact"].startswith("Kimmi is eight")
        assert weave_sight is not None and weave_sight["presence"] == "absent"
        assert _entry(childhood, "domain/anvernish/world/bios/kaelin", "capabilities", "power") is None
        assert _entry(childhood, "domain/anvernish/world/bios/kimmi", "possessions", "staff") is None
        assert _entry(childhood, "domain/anvernish/world/bios/kimmi", "role", "tavern-owner") is None


def test_historical_scope_does_not_overwrite_present_state() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _install_fixture(root)
        present = resolve_state("domain/demo/book1/scenes/100-start", when="before", root=root)
        sword = _entry(present, KIMMI, "possessions", "sword")
        assert sword and sword["fact"] == "Kimmi carries a sword."
        history = resolve_state("domain/demo/book1/scenes/000-history", when="after", root=root)
        assert history["scope"] == "primordial"
        assert _entry(history, "world", "condition", "barren")["fact"] == "The world is barren."
        assert _entry(history, KIMMI, "possessions", "sword")["fact"] == "A historical sword exists."


def test_conflicts_gaps_unknowns_and_stale_observations() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _install_fixture(root)
        gap = resolve_state("domain/demo/book1/scenes/120-gap", when="after", root=root)
        assert _entry(gap, KIMMI, "possessions", "sword")["fact"] == "Kimmi carries a sword."
        assert _entry(gap, KIMMI, "possessions", "dagger")["presence"] == "ended"
        assert any("120-gap" in item for item in gap["gaps"])
        assert gap["complete"] is False
        unknown = _entry(gap, "the-watch", "authority", "superior-name")
        absent = _entry(gap, KAELIN, "capabilities", "power")
        assert unknown and unknown["presence"] == "unknown"
        assert absent and absent["presence"] == "absent"
        healing = _entry(gap, KIMMI, "capabilities", "healing")
        assert healing and healing["fact"] == "Kimmi heals faster than most people."

        conflict_path = root / "domain/demo/book1/scenes/130-conflict/worldstate.yaml"
        prose = "Two records disagree about the sword."
        _write(
            conflict_path,
            yaml.safe_dump(
                {
                    "id": "domain/demo/book1/worldstate/130-conflict",
                    "type": "world-state",
                    "work": "domain/demo/book1/work",
                    "kind": "scene",
                    "after": "domain/demo/book1/scenes/130-conflict",
                    "scope": "book-present",
                    "prose_hash": _hash(prose),
                    "status": "approved",
                    "changes": [
                        {
                            "id": "bad-before",
                            "subject": KIMMI,
                            "dimension": "possessions",
                            "key": "sword",
                            "before": "Kimmi carries a spear.",
                            "fact": "Kimmi carries a different sword.",
                            "effect": "change",
                            "confidence": "observed",
                            "stance": "fact",
                            "sources": ["fixture"],
                        }
                    ],
                },
                sort_keys=False,
            ),
        )
        _write_observation_from_worldstate(root, "domain/demo/book1/scenes/130-conflict")
        approve("domain/demo/book1/scenes/130-conflict", reviewer="fixture", root=root)
        approve("domain/demo/book1/observations/130-conflict", reviewer="fixture", root=root)
        conflicted = resolve_state("domain/demo/book1/scenes/130-conflict", when="after", root=root)
        assert conflicted["conflicts"]
        assert _entry(conflicted, KIMMI, "possessions", "sword")["fact"] == "Kimmi carries a sword."

        start_path = root / "domain/demo/book1/scenes/100-start/worldstate.yaml"
        record = load_document(start_path)
        assert isinstance(record, dict)
        record["prose_hash"] = "0" * 64
        start_path.write_text(yaml.safe_dump(record, sort_keys=False), encoding="utf-8")
        observation_path = root / "domain/demo/book1/scenes/100-start/observation.yaml"
        observation = load_document(observation_path)
        assert isinstance(observation, dict)
        observation["prose_hash"] = "0" * 64
        observation_path.write_text(yaml.safe_dump(observation, sort_keys=False), encoding="utf-8")
        stale = resolve_state("domain/demo/book1/scenes/110-next", when="before", root=root)
        assert any("stale" in item for item in stale["gaps"])
        assert _entry(stale, KIMMI, "capabilities", "physical-strength")["fact"] == "Kimmi is extraordinarily strong."
        assert _entry(stale, KIMMI, "possessions", "dagger") is None


def test_provenance_and_prose_hash_normalization() -> None:
    left = "Kimmi waits.\r\n"
    right = "Kimmi waits.\n"
    assert prose_hash(left) == prose_hash(right)
    assert prose_hash("  Kimmi waits.  ") == prose_hash("Kimmi waits.")
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _install_fixture(root)
        resolved = resolve_state("domain/demo/book1/scenes/100-start", when="after", root=root)
        strength = _entry(resolved, KIMMI, "capabilities", "physical-strength")
        assert strength
        assert strength["origin"] == "domain/demo/book1/scenes/100-start"
        assert strength["source"] == "domain/demo/book1/scenes/100-start/worldstate.yaml"
        assert strength["sources"] == ["fixture"]
        initial = _entry(
            resolve_state("domain/demo/book1/scenes/100-start", when="before", root=root),
            KIMMI,
            "possessions",
            "sword",
        )
        assert initial and initial["origin"] == "initial"
        assert initial["source"] == "domain/demo/book1/worldstate/initial.yaml"


def test_approved_speculation_is_excluded_from_factual_state() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _install_fixture(root)
        path = root / "domain/demo/book1/scenes/100-start/worldstate.yaml"
        record = load_document(path)
        assert isinstance(record, dict)
        record["changes"].append(
            {
                "id": "speculative-aura",
                "subject": KIMMI,
                "dimension": "capabilities",
                "key": "aura",
                "fact": "Kimmi may have a strengthening aura.",
                "effect": "establish",
                "confidence": "inferred",
                "stance": "speculation",
                "sources": ["fixture"],
            }
        )
        path.write_text(yaml.safe_dump(record, sort_keys=False), encoding="utf-8")
        _write_observation_from_worldstate(root, "domain/demo/book1/scenes/100-start")
        approve("domain/demo/book1/scenes/100-start", reviewer="fixture", root=root)
        approve("domain/demo/book1/observations/100-start", reviewer="fixture", root=root)
        resolved = resolve_state("domain/demo/book1/scenes/100-start", when="after", root=root)
        assert _entry(resolved, KIMMI, "capabilities", "aura") is None
        assert any(item.get("stance") == "speculation" for item in resolved["excluded"])


def test_missing_approved_initial_baseline_is_incomplete() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _install_fixture(root)
        initial_path = root / "domain/demo/book1/worldstate/initial.yaml"
        initial_path.write_text(yaml.safe_dump(_initial_doc("draft"), sort_keys=False), encoding="utf-8")
        resolved = resolve_state("domain/demo/book1/scenes/110-next", when="after", root=root)
        assert resolved["initial_baseline"] == "draft"
        assert resolved["complete"] is False
        assert resolved["authoritative"] is False
        assert any("initial baseline" in item.lower() or "not approved" in item.lower() for item in resolved["gaps"] + resolved["limitations"])
        assert _entry(resolved, KIMMI, "possessions", "dagger")["presence"] == "ended"
        context = resolve_worldstate("domain/demo/book1/scenes/110-next", root=root)
        assert context["available"] is False
        assert context["complete"] is False
        assert context["knowledge_complete"] is False


def test_unkeyed_original_fiction_changes_are_excluded() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _install_fixture(root)
        path = root / "domain/demo/book1/scenes/100-start/worldstate.yaml"
        record = load_document(path)
        assert isinstance(record, dict)
        record["changes"].append(
            {
                "id": "unkeyed",
                "subject": KIMMI,
                "fact": "Kimmi is ready.",
                "effect": "establish",
                "confidence": "observed",
                "stance": "fact",
                "sources": ["fixture"],
            }
        )
        path.write_text(yaml.safe_dump(record, sort_keys=False), encoding="utf-8")
        resolved = resolve_state("domain/demo/book1/scenes/100-start", when="after", root=root)
        assert not any(str(item.get("key") or "").startswith("legacy-") for item in resolved["entries"])
        assert any(
            "independently" in item or "inconsistent" in item or "addressable identity" in item
            for item in resolved["gaps"] + resolved["limitations"]
        )


def test_duplicate_initial_identities_are_reported() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _install_fixture(root)
        initial = _initial_doc("approved")
        initial["scopes"][1]["entries"].append(
            {
                "subject": KIMMI,
                "dimension": "possessions",
                "key": "sword",
                "fact": "Kimmi carries a different sword.",
                "presence": "known",
                "duration": "enduring",
                "sources": ["fixture"],
            }
        )
        (root / "domain/demo/book1/worldstate/initial.yaml").write_text(
            yaml.safe_dump(initial, sort_keys=False),
            encoding="utf-8",
        )
        approve("domain/demo/book1/worldstate/initial", reviewer="fixture", root=root)
        resolved = resolve_state("domain/demo/book1/scenes/100-start", when="before", root=root)
        assert any("duplicate identity" in item for item in resolved["conflicts"])
        assert _entry(resolved, KIMMI, "possessions", "sword")["fact"] == "Kimmi carries a sword."


def test_explicit_scene_order_overrides_filename_order() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _install_fixture(root)
        scene_dir = root / "domain/demo/book1/scenes/200-later-name"
        _write(scene_dir / "scene.yaml", _scene("200-later-name", "book-present", 50))
        _write(scene_dir / "prose.md", "An earlier presentation beat.\n")
        _write(
            scene_dir / "worldstate.yaml",
            yaml.safe_dump(
                {
                    "id": "domain/demo/book1/worldstate/200-later-name",
                    "type": "world-state",
                    "work": "domain/demo/book1/work",
                    "kind": "scene",
                    "after": "domain/demo/book1/scenes/200-later-name",
                    "scope": "book-present",
                    "prose_hash": _hash("An earlier presentation beat."),
                    "status": "approved",
                    "changes": [
                        {
                            "id": "early-order",
                            "subject": KIMMI,
                            "dimension": "condition",
                            "key": "ready",
                            "fact": "Kimmi is ready.",
                            "effect": "establish",
                            "confidence": "observed",
                            "stance": "fact",
                            "sources": ["fixture"],
                        }
                    ],
                },
                sort_keys=False,
            ),
        )
        _write_observation_from_worldstate(root, "domain/demo/book1/scenes/200-later-name")
        approve("domain/demo/book1/scenes/200-later-name", reviewer="fixture", root=root)
        approve("domain/demo/book1/observations/200-later-name", reviewer="fixture", root=root)
        before_start = resolve_state("domain/demo/book1/scenes/100-start", when="before", root=root)
        assert _entry(before_start, KIMMI, "condition", "ready")["fact"] == "Kimmi is ready."
        assert any("conflicts with directory order" in item for item in before_start["conflicts"])


def test_invalid_scene_and_work_references_are_validation_errors() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _copy_schemas(root)
        _install_fixture(root)
        path = root / "domain/demo/book1/scenes/100-start/worldstate.yaml"
        record = load_document(path)
        assert isinstance(record, dict)
        record["after"] = "domain/demo/book1/scenes/missing-scene"
        record["work"] = "domain/demo/book1/missing-work"
        path.write_text(yaml.safe_dump(record, sort_keys=False), encoding="utf-8")
        errors = validate_repo(root)
        assert any("after" in error and "not a scene" in error or "does not match scene" in error for error in errors)
        assert any("work" in error and "does not resolve" in error or "does not match scene work" in error for error in errors)


def test_rejected_and_superseded_state_are_not_active_draft() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _install_fixture(root)
        initial_path = root / "domain/demo/book1/worldstate/initial.yaml"
        initial_path.write_text(yaml.safe_dump(_initial_doc("rejected"), sort_keys=False), encoding="utf-8")
        rejected_initial = resolve_state(
            "domain/demo/book1/scenes/100-start",
            when="before",
            root=root,
            authoritative_only=False,
        )
        assert rejected_initial["draft_present"] is False
        assert rejected_initial["initial_baseline"] == "rejected"
        assert _entry(rejected_initial, KIMMI, "possessions", "sword") is None

        _install_fixture(root)
        start_path = root / "domain/demo/book1/scenes/100-start/worldstate.yaml"
        record = load_document(start_path)
        assert isinstance(record, dict)
        record["status"] = "superseded"
        start_path.write_text(yaml.safe_dump(record, sort_keys=False), encoding="utf-8")
        observation_path = root / "domain/demo/book1/scenes/100-start/observation.yaml"
        observation = load_document(observation_path)
        assert isinstance(observation, dict)
        observation["status"] = "superseded"
        observation_path.write_text(yaml.safe_dump(observation, sort_keys=False), encoding="utf-8")
        superseded = resolve_state(
            "domain/demo/book1/scenes/110-next",
            when="before",
            root=root,
            authoritative_only=False,
        )
        assert superseded["draft_present"] is False
        assert _entry(superseded, KIMMI, "possessions", "dagger") is None
        assert _entry(superseded, KIMMI, "capabilities", "physical-strength")["fact"] == "Kimmi is extraordinarily strong."


def test_canonical_entity_aliases_match_existing_resolution() -> None:
    dragon, dragon_error = canonical_subject("the-dragon", work="domain/anvernish/book1/work", root=ROOT)
    dragon_alias, alias_error = canonical_subject("dragon", work="domain/anvernish/book1/work", root=ROOT)
    watch, watch_error = canonical_subject("the-watch", work="domain/anvernish/book1/work", root=ROOT)
    watch_alias, watch_alias_error = canonical_subject("watch", work="domain/anvernish/book1/work", root=ROOT)
    kimmi, kimmi_error = canonical_subject("kimmi", work="domain/anvernish/book1/work", root=ROOT)
    assert dragon_error is None and alias_error is None and dragon == dragon_alias
    assert watch_error is None and watch_alias_error is None and watch == watch_alias
    assert kimmi_error is None and kimmi == KIMMI


def test_homeland_journals_remain_compatible_and_unapproved() -> None:
    schema = yaml.safe_load((ROOT / "schemas/world-state.schema.json").read_text(encoding="utf-8"))
    journal = load_document(ROOT / "references/homeland/knowledge/journal/speak-less.yaml")
    assert isinstance(journal, dict)
    Draft202012Validator(schema).validate(journal)
    assert journal["status"] == "draft"
    assert "dimension" not in journal["changes"][0]
    assert "key" not in journal["changes"][0]
    errors = validate_repo(ROOT)
    assert errors == []
    brief = assemble_brief("references/homeland/design/scenes/house-do-urden")
    rendered = render_brief(brief)
    assert brief["heatmap"]["intent"] == "observed"
    assert "1. Authoring assignment" not in rendered
    initial = resolve("domain/anvernish/book1/worldstate/initial")
    assert initial == ROOT / "domain/anvernish/book1/worldstate/initial.yaml"
    live = load_document(initial)
    assert isinstance(live, dict)
    Draft202012Validator(schema).validate(live)
    inventory = build_inventory(ORDINARY, root=ROOT)
    assert inventory["worldstate"]["available"] is False or live.get("status") == "approved"


if __name__ == "__main__":
    test_keyed_conditions_are_independently_addressable()
    test_temporal_scope_resolves_before_sidecar_exists()
    test_historical_scope_does_not_overwrite_present_state()
    test_conflicts_gaps_unknowns_and_stale_observations()
    test_provenance_and_prose_hash_normalization()
    test_approved_speculation_is_excluded_from_factual_state()
    test_missing_approved_initial_baseline_is_incomplete()
    test_unkeyed_original_fiction_changes_are_excluded()
    test_duplicate_initial_identities_are_reported()
    test_explicit_scene_order_overrides_filename_order()
    test_invalid_scene_and_work_references_are_validation_errors()
    test_rejected_and_superseded_state_are_not_active_draft()
    test_canonical_entity_aliases_match_existing_resolution()
    test_homeland_journals_remain_compatible_and_unapproved()
    print("14 passed")
