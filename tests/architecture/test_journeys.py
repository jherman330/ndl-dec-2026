"""Journey tracks, plan tags, and read-only projection checks."""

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

from ndl.approve import prose_is_approved  # noqa: E402
from ndl.journeys import (  # noqa: E402
    journey_errors,
    load_documents,
    parse_milestone_ref,
    parse_track_ref,
    project_journeys,
)
from ndl.repo import load_document  # noqa: E402
from ndl.validate import validate_repo  # noqa: E402
from ndl.worldstate import scene_prose_hash  # noqa: E402

WORK = "domain/demo/book1/work"
ARC = "domain/demo/book1/spine/hero-arc"
ACT1 = "domain/demo/book1/spine/act-1"
ACT2 = "domain/demo/book1/spine/act-2"
SCENE = "domain/demo/book1/scenes/opening"
BEATS = "domain/demo/book1/beats/opening"
OTHER_SCENE = "domain/demo/book1/scenes/later"
OTHER_BEATS = "domain/demo/book1/beats/later"
BIO = "domain/demo/world/bios/hero"
CHILDHOOD = "domain/anvernish/book1/scenes/130-childhood"
BASELINE_VALIDATE: list[str] = []


def load_schema(name: str) -> dict:
    return json.loads((ROOT / "schemas" / name).read_text(encoding="utf-8"))


def _write(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True), encoding="utf-8")


def _legacy_arc() -> dict:
    return {
        "id": ARC,
        "type": "arc",
        "work": WORK,
        "title": "Hero",
        "status": "draft",
        "scenes": [
            {
                "order": 1,
                "title": "Start",
                "happens": "The hero begins.",
                "learn": "The work has started.",
                "wonder": "What follows.",
                "intent": "Open the line.",
            }
        ],
    }


def _legacy_act(identifier: str, order: int, scenes: list[dict]) -> dict:
    return {
        "id": identifier,
        "type": "act",
        "work": WORK,
        "status": "draft",
        "origin": "authored",
        "confidence": "inferred",
        "order": order,
        "label": f"Act {order}",
        "scenes": scenes,
    }


def _book() -> dict:
    return {
        "id": WORK,
        "type": "book",
        "role": "original",
        "title": "Demo",
        "status": "draft",
        "cast_policy": "original-cast",
    }


def _scene(identifier: str, beats_id: str, act_id: str) -> dict:
    return {
        "id": identifier,
        "type": "scene",
        "work": WORK,
        "status": "draft",
        "origin": "extracted",
        "act_id": act_id,
        "beats_id": beats_id,
        "literary_intent": "Hold the opening.",
        "summary": "A linked card.",
    }


def _beats(identifier: str, scene_id: str, beat_ids: list[str]) -> dict:
    return {
        "id": identifier,
        "type": "beats",
        "work": WORK,
        "scene_id": scene_id,
        "status": "draft",
        "beats": [
            {
                "id": beat_id,
                "order": index,
                "beat_type": "arrival",
                "action": f"Beat {index} happens.",
            }
            for index, beat_id in enumerate(beat_ids, start=1)
        ],
    }


def _tracks() -> list[dict]:
    return [
        {
            "id": "mastery",
            "title": "Mastery",
            "kind": "capability",
            "participants": [BIO],
            "milestones": [
                {
                    "id": "awakens",
                    "title": "Awakens",
                    "delta": "A locked capability becomes usable.",
                },
                {
                    "id": "first-weave",
                    "title": "First weave",
                    "delta": "The capability is used deliberately.",
                },
            ],
        },
        {
            "id": "nerve",
            "title": "Nerve",
            "kind": "internal",
            "milestones": [
                {
                    "id": "holds",
                    "title": "Holds",
                    "delta": "The hero stays with the danger.",
                }
            ],
        },
    ]


def _base_repo(root: Path, *, with_tracks: bool = True, with_scene: bool = False) -> None:
    shutil.copytree(ROOT / "schemas", root / "schemas")
    (root / "references").mkdir()
    (root / "patterns").mkdir()
    _write(root / "domain/demo/book1/work.yaml", _book())
    arc = _legacy_arc()
    if with_tracks:
        arc["tracks"] = _tracks()
    _write(root / "domain/demo/book1/spine/hero-arc.yaml", arc)
    bio_path = root / "domain/demo/world/bios/hero.md"
    bio_path.parent.mkdir(parents=True, exist_ok=True)
    bio_path.write_text(
        "---\n"
        + yaml.safe_dump(
            {
                "id": BIO,
                "type": "bio",
                "work": WORK,
                "name": "Hero",
                "kind": "character",
                "status": "draft",
            },
            sort_keys=False,
        )
        + "---\n",
        encoding="utf-8",
    )
    act1_scenes = [
        {
            "order": 1,
            "title": "Opening",
            "status": "proposed",
            "plan_id": "slot-opening",
            "journey_tags": [
                {
                    "milestone_ref": f"{ARC}#mastery/awakens",
                    "role": "delta",
                    "status": "proposed",
                },
                {
                    "track_ref": f"{ARC}#mastery",
                    "role": "reinforce",
                    "status": "proposed",
                    "note": "Show existing strength.",
                },
            ],
        },
        {
            "order": 2,
            "title": "Aftermath",
            "status": "maybe",
            "plan_id": "slot-aftermath",
        },
    ]
    if with_scene:
        act1_scenes[0]["status"] = "written"
        act1_scenes[0]["scene_id"] = SCENE
        act1_scenes[0]["journey_tags"][0]["beat_id"] = f"{BEATS}#1"
        act1_scenes[0]["journey_tags"][0]["alignment"] = "planned"
        _write(root / "domain/demo/book1/scenes/opening/scene.yaml", _scene(SCENE, BEATS, ACT1))
        _write(
            root / "domain/demo/book1/scenes/opening/beats.yaml",
            _beats(BEATS, SCENE, [f"{BEATS}#1", f"{BEATS}#2"]),
        )
        _write(
            root / "domain/demo/book1/scenes/later/scene.yaml",
            _scene(OTHER_SCENE, OTHER_BEATS, ACT2),
        )
        _write(
            root / "domain/demo/book1/scenes/later/beats.yaml",
            _beats(OTHER_BEATS, OTHER_SCENE, [f"{OTHER_BEATS}#1"]),
        )
    _write(root / "domain/demo/book1/spine/act-1.yaml", _legacy_act(ACT1, 1, act1_scenes))
    _write(
        root / "domain/demo/book1/spine/act-2.yaml",
        _legacy_act(
            ACT2,
            2,
            [
                {
                    "order": 1,
                    "title": "Later",
                    "status": "proposed",
                    "plan_id": "slot-later",
                    **({"scene_id": OTHER_SCENE, "status": "written"} if with_scene else {}),
                },
                {
                    "order": 2,
                    "title": "Alternate opening",
                    "status": "maybe",
                    "plan_id": "slot-opening-alt",
                    "alternative_to": "slot-opening",
                    "note": "Alternate placement only.",
                },
            ],
        ),
    )


def test_legacy_arc_and_act_schemas_still_accept_old_records() -> None:
    arc = _legacy_arc()
    act = {
        "id": "domain/demo/book1/spine/act-1",
        "type": "act",
        "work": WORK,
        "status": "draft",
        "origin": "authored",
        "confidence": "inferred",
        "order": 1,
        "label": "Act 1",
        "scenes": [{"order": 1, "title": "Cold open", "status": "written", "scene_id": SCENE}],
    }
    assert list(Draft202012Validator(load_schema("arc.schema.json")).iter_errors(arc)) == []
    assert "tracks" not in arc
    assert list(Draft202012Validator(load_schema("act.schema.json")).iter_errors(act)) == []
    live_kaelin = load_document(ROOT / "domain/anvernish/book1/spine/kaelin-arc.yaml")
    assert list(Draft202012Validator(load_schema("arc.schema.json")).iter_errors(live_kaelin)) == []
    assert live_kaelin.get("tracks")


def test_zero_and_multiple_tracks_are_valid() -> None:
    schema = Draft202012Validator(load_schema("arc.schema.json"))
    zero = _legacy_arc()
    zero["tracks"] = []
    many = _legacy_arc()
    many["tracks"] = _tracks()
    assert list(schema.iter_errors(zero)) == []
    assert list(schema.iter_errors(many)) == []
    scored = _legacy_arc()
    scored["tracks"] = _tracks()
    scored["tracks"][0]["score"] = 4
    assert list(schema.iter_errors(scored))


def test_compound_refs_parse() -> None:
    assert parse_track_ref(f"{ARC}#mastery") == (ARC, "mastery")
    assert parse_milestone_ref(f"{ARC}#mastery/awakens") == (ARC, "mastery", "awakens")
    assert parse_track_ref(f"{ARC}#mastery/awakens") is None
    assert parse_milestone_ref(f"{ARC}#mastery") is None
    assert parse_milestone_ref("not-a-ref") is None


def test_legacy_fixture_without_tracks_or_plan_ids_validates() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _base_repo(root, with_tracks=False)
        act = load_document(root / "domain/demo/book1/spine/act-1.yaml")
        for row in act["scenes"]:
            row.pop("plan_id", None)
            row.pop("journey_tags", None)
        _write(root / "domain/demo/book1/spine/act-1.yaml", act)
        act2 = load_document(root / "domain/demo/book1/spine/act-2.yaml")
        for row in act2["scenes"]:
            row.pop("plan_id", None)
            row.pop("alternative_to", None)
        _write(root / "domain/demo/book1/spine/act-2.yaml", act2)
        errors = journey_errors(load_documents(root), root)
        assert errors == []
        projection = project_journeys(WORK, root=root)
        assert [row["title"] for row in projection["plan"]] == [
            "Opening",
            "Aftermath",
            "Later",
            "Alternate opening",
        ]
        assert projection["tracks"] == []


def test_planned_row_can_be_tagged_without_scene_id() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _base_repo(root)
        projection = project_journeys(WORK, root=root)
        opening = projection["plan"][0]
        assert opening["plan_id"] == "slot-opening"
        assert opening["scene_id"] is None
        assert opening["journey_tags"][0]["role"] == "delta"
        assert opening["journey_tags"][1]["role"] == "reinforce"
        assert opening["journey_tags"][1]["is_delta"] is False
        assert journey_errors(load_documents(root), root) == []


def test_unmapped_milestones_and_act_order_projection() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _base_repo(root)
        act2 = load_document(root / "domain/demo/book1/spine/act-2.yaml")
        act2["order"] = 1
        act1 = load_document(root / "domain/demo/book1/spine/act-1.yaml")
        act1["order"] = 2
        _write(root / "domain/demo/book1/spine/act-2.yaml", act2)
        _write(root / "domain/demo/book1/spine/act-1.yaml", act1)
        projection = project_journeys(WORK, root=root)
        assert [row["plan_id"] for row in projection["plan"]] == [
            "slot-later",
            "slot-opening",
            "slot-aftermath",
        ]
        unmapped = {item["ref"] for item in projection["unmapped_milestones"]}
        assert f"{ARC}#mastery/first-weave" in unmapped
        assert f"{ARC}#nerve/holds" in unmapped
        assert f"{ARC}#mastery/awakens" not in unmapped
        assert projection["alternatives"][0]["plan_id"] == "slot-opening-alt"
        assert "slot-opening-alt" not in {row["plan_id"] for row in projection["plan"]}
        untitled = {row["plan_id"] for row in projection["untagged_scenes"]}
        assert "slot-aftermath" in untitled
        assert "slot-opening" not in untitled


def test_reorder_rename_move_and_bind_preserve_plan_id_and_tags() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _base_repo(root, with_scene=True)
        act1 = load_document(root / "domain/demo/book1/spine/act-1.yaml")
        opening = act1["scenes"].pop(0)
        opening["title"] = "Renamed opening"
        opening["order"] = 2
        act1["scenes"][0]["order"] = 1
        act1["scenes"].append(opening)
        _write(root / "domain/demo/book1/spine/act-1.yaml", act1)
        moved = load_document(root / "domain/demo/book1/spine/act-1.yaml")
        row = moved["scenes"].pop()
        _write(root / "domain/demo/book1/spine/act-1.yaml", moved)
        act2 = load_document(root / "domain/demo/book1/spine/act-2.yaml")
        row["order"] = 3
        act2["scenes"].append(row)
        _write(root / "domain/demo/book1/spine/act-2.yaml", act2)
        projection = project_journeys(WORK, root=root)
        found = next(item for item in projection["plan"] if item["plan_id"] == "slot-opening")
        assert found["title"] == "Renamed opening"
        assert found["act_id"] == ACT2
        assert found["scene_id"] == SCENE
        assert found["journey_tags"][0]["milestone_ref"] == f"{ARC}#mastery/awakens"
        assert found["journey_tags"][0]["beat_id"] == f"{BEATS}#1"
        assert journey_errors(load_documents(root), root) == []


def test_duplicate_malformed_unknown_cross_work_and_dangling_diagnostics() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _base_repo(root, with_scene=True)
        arc = load_document(root / "domain/demo/book1/spine/hero-arc.yaml")
        arc["tracks"].append(
            {
                "id": "mastery",
                "title": "Copy",
                "kind": "capability",
                "milestones": [{"id": "awakens", "title": "Again", "delta": "Repeat."}],
            }
        )
        _write(root / "domain/demo/book1/spine/hero-arc.yaml", arc)
        act1 = load_document(root / "domain/demo/book1/spine/act-1.yaml")
        act1["scenes"][1]["plan_id"] = "slot-opening"
        act1["scenes"][0]["journey_tags"].extend(
            [
                {"milestone_ref": "broken", "role": "delta", "status": "proposed"},
                {
                    "milestone_ref": f"{ARC}#mastery/missing",
                    "role": "delta",
                    "status": "proposed",
                },
                {
                    "track_ref": "domain/other/book1/spine/hero-arc#mastery",
                    "role": "texture",
                    "status": "proposed",
                },
            ]
        )
        act1["scenes"][0]["scene_id"] = "domain/demo/book1/scenes/missing-card"
        _write(root / "domain/demo/book1/spine/act-1.yaml", act1)
        _write(
            root / "domain/other/book1/work.yaml",
            {
                "id": "domain/other/book1/work",
                "type": "book",
                "role": "original",
                "title": "Other",
                "status": "draft",
                "cast_policy": "original-cast",
            },
        )
        other_arc = _legacy_arc()
        other_arc["id"] = "domain/other/book1/spine/hero-arc"
        other_arc["work"] = "domain/other/book1/work"
        other_arc["tracks"] = [
            {
                "id": "mastery",
                "title": "Mastery",
                "kind": "capability",
                "milestones": [{"id": "awakens", "title": "Awakens", "delta": "Other work."}],
            }
        ]
        _write(root / "domain/other/book1/spine/hero-arc.yaml", other_arc)
        errors = journey_errors(load_documents(root), root)
        blob = "\n".join(errors)
        assert "duplicate track id mastery" in blob
        assert "duplicate plan_id slot-opening" in blob
        assert "malformed milestone_ref broken" in blob
        assert "unknown milestone missing" in blob
        assert "cross-work link" in blob
        repo_errors = validate_repo(root)
        assert any("does not resolve" in error for error in repo_errors)


def test_beat_id_same_scene_success_and_foreign_or_imaginary_fail() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _base_repo(root, with_scene=True)
        assert journey_errors(load_documents(root), root) == []
        projection = project_journeys(WORK, root=root)
        tag = projection["plan"][0]["journey_tags"][0]
        assert tag["beat"]["id"] == f"{BEATS}#1"
        act1 = load_document(root / "domain/demo/book1/spine/act-1.yaml")
        act1["scenes"][0]["journey_tags"][0]["beat_id"] = f"{OTHER_BEATS}#1"
        _write(root / "domain/demo/book1/spine/act-1.yaml", act1)
        errors = journey_errors(load_documents(root), root)
        assert any("belongs to" in error and OTHER_SCENE in error for error in errors)
        act1["scenes"][0]["journey_tags"][0]["beat_id"] = f"{BEATS}#99"
        _write(root / "domain/demo/book1/spine/act-1.yaml", act1)
        errors = journey_errors(load_documents(root), root)
        assert any("does not resolve" in error for error in errors)
        act1["scenes"][0].pop("scene_id")
        act1["scenes"][0]["status"] = "proposed"
        act1["scenes"][0]["journey_tags"][0]["beat_id"] = f"{BEATS}#1"
        _write(root / "domain/demo/book1/spine/act-1.yaml", act1)
        errors = journey_errors(load_documents(root), root)
        assert any("requires a linked scene_id" in error for error in errors)


def test_stale_historical_beat_is_diagnosed_not_retargeted() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _base_repo(root, with_scene=True)
        historical_id = f"{BEATS}#old"
        revision = root / "domain/demo/book1/scenes/opening/revisions/001/beats.yaml"
        _write(revision, _beats(BEATS, SCENE, [historical_id]))
        act1 = load_document(root / "domain/demo/book1/spine/act-1.yaml")
        act1["scenes"][0]["journey_tags"][0]["beat_id"] = historical_id
        _write(root / "domain/demo/book1/spine/act-1.yaml", act1)
        errors = journey_errors(load_documents(root), root)
        assert any("stale historical target" in error for error in errors)
        projection = project_journeys(WORK, root=root)
        tag = projection["plan"][0]["journey_tags"][0]
        assert tag["beat_id"] == historical_id
        assert tag["beat"]["missing"] is True


def test_delta_requires_milestone_and_texture_may_use_track() -> None:
    schema = Draft202012Validator(load_schema("act.schema.json"))
    good = _legacy_act(
        ACT1,
        1,
        [
            {
                "order": 1,
                "title": "Opening",
                "status": "proposed",
                "plan_id": "slot-opening",
                "journey_tags": [
                    {
                        "milestone_ref": f"{ARC}#mastery/awakens",
                        "role": "delta",
                        "status": "proposed",
                    },
                    {"track_ref": f"{ARC}#nerve", "role": "texture", "status": "proposed"},
                    {
                        "milestone_ref": f"{ARC}#nerve/holds",
                        "role": "reinforce",
                        "status": "accepted",
                    },
                ],
            }
        ],
    )
    assert list(schema.iter_errors(good)) == []
    bad = _legacy_act(
        ACT1,
        1,
        [
            {
                "order": 1,
                "title": "Opening",
                "status": "proposed",
                "journey_tags": [
                    {"track_ref": f"{ARC}#mastery", "role": "delta", "status": "proposed"}
                ],
            }
        ],
    )
    assert list(schema.iter_errors(bad))
    both = _legacy_act(
        ACT1,
        1,
        [
            {
                "order": 1,
                "title": "Opening",
                "status": "proposed",
                "journey_tags": [
                    {
                        "milestone_ref": f"{ARC}#mastery/awakens",
                        "track_ref": f"{ARC}#mastery",
                        "role": "reinforce",
                        "status": "proposed",
                    }
                ],
            }
        ],
    )
    assert list(schema.iter_errors(both))


def test_live_pilot_projection_and_legacy_arcs() -> None:
    assert prose_is_approved(CHILDHOOD, root=ROOT)
    childhood_before = scene_prose_hash(CHILDHOOD, root=ROOT)
    projection = project_journeys("domain/anvernish/book1/work", root=ROOT)
    assert projection["diagnostics"] == []
    plan_ids = [row["plan_id"] for row in projection["plan"]]
    assert "act1-panther" in plan_ids
    assert "act3-meeting" in plan_ids
    assert "act3-rift" not in plan_ids
    alternatives = {row["plan_id"]: row for row in projection["alternatives"]}
    assert alternatives["act3-rift"]["alternative_to"] == "act1-rift"
    panther = next(row for row in projection["plan"] if row["plan_id"] == "act1-panther")
    assert panther["scene_id"] == "domain/anvernish/book1/scenes/190-panther-encounter"
    assert panther["journey_tags"][0]["role"] == "delta"
    assert panther["journey_tags"][0]["status"] == "proposed"
    mine = next(row for row in projection["plan"] if row["plan_id"] == "act1-mine-fight")
    assert any(tag["role"] == "reinforce" and tag["is_delta"] is False for tag in mine["journey_tags"])
    unmapped = {item["ref"] for item in projection["unmapped_milestones"]}
    assert "domain/anvernish/book1/spine/kimmi-arc#vitality/first-deliberate-weave" in unmapped
    titles = [row["title"] for row in projection["plan"]]
    assert titles.index("The panther") < titles.index("The meeting")
    assert scene_prose_hash(CHILDHOOD, root=ROOT) == childhood_before


def test_book_one_journey_milestones_are_independent_of_scene_positions() -> None:
    tracks = {}
    for name in ("kaelin", "kimmi", "sylvan", "nysera"):
        arc = load_document(ROOT / f"domain/anvernish/book1/spine/{name}-arc.yaml")
        Draft202012Validator(load_schema("arc.schema.json")).validate(arc)
        tracks[name] = {track["id"]: track for track in arc["tracks"]}

    def ids(name: str, track: str) -> list[str]:
        return [m["id"] for m in tracks[name][track]["milestones"]]

    assert tracks["kaelin"]["multi-weaver-identity"]["kind"] == "internal"
    assert tracks["kaelin"]["magical-mastery"]["kind"] == "capability"
    assert "self-acceptance" in ids("kaelin", "multi-weaver-identity")
    assert "stonehollow-becomes-personal" in ids("kaelin", "protection-and-responsibility")
    assert "grieving-as-captain" in ids("kimmi", "courage-and-maturity")
    assert ids("kimmi", "vitality")[-1] == "staff-of-yigoryl"
    for name in ("kaelin", "kimmi"):
        assert "grotto-opening" in ids(name, "romantic-vulnerability")
    sylvan = ids("sylvan", "guilt-and-forgiveness")
    assert "shared-judgment" in sylvan
    assert not {"aldemar-absolution", "self-forgiveness"}.intersection(sylvan)
    trust = ids("nysera", "acknowledged-cooperation")
    assert trust.index("cooperate-without-trust") < trust.index("trusts-kaelin")


def test_live_repository_validation_baseline() -> None:
    assert validate_repo(ROOT) == BASELINE_VALIDATE
