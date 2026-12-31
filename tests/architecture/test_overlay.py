"""Read-only journey overlay generation checks."""

from __future__ import annotations

import hashlib
import json
import sys
import tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tests" / "architecture"))

from ndl.journeys import project_journeys  # noqa: E402
from ndl.overlay import overlay_model, render_overlay_html, write_overlay  # noqa: E402
from ndl.worldstate import scene_prose_hash  # noqa: E402
from test_journeys import (  # noqa: E402
    ACT1,
    ARC,
    BEATS,
    CHILDHOOD,
    SCENE,
    WORK,
    _base_repo,
    _write,
)

LIVE_WORK = "domain/anvernish/book1/work"


def _html_payload(html: str) -> dict:
    start = html.index('<script type="application/json" id="overlay-data">') + len(
        '<script type="application/json" id="overlay-data">'
    )
    end = html.index("</script>", start)
    return json.loads(html[start:end])


def _source_fingerprint(root: Path) -> str:
    digest = hashlib.sha256()
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if path.suffix.lower() not in {".yaml", ".yml", ".md"}:
            continue
        digest.update(path.relative_to(root).as_posix().encode("utf-8"))
        digest.update(path.read_bytes())
    return digest.hexdigest()


def test_overlay_orders_primary_plan_and_excludes_alternatives() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _base_repo(root)
        model = overlay_model(WORK, root=root)
        assert [column["plan_id"] for column in model["columns"]] == [
            "slot-opening",
            "slot-aftermath",
            "slot-later",
        ]
        assert "slot-opening-alt" not in {column["plan_id"] for column in model["columns"]}
        assert model["alternatives"][0]["plan_id"] == "slot-opening-alt"
        assert model["counts"]["primary_plan_rows"] == 3
        assert model["counts"]["alternatives"] == 1
        html = render_overlay_html(model)
        payload = _html_payload(html)
        assert [column["plan_id"] for column in payload["columns"]] == [
            "slot-opening",
            "slot-aftermath",
            "slot-later",
        ]
        assert "slot-opening-alt" not in {column["plan_id"] for column in payload["columns"]}
        assert payload["alternatives"][0]["alternative_to"] == "slot-opening"


def test_overlay_keeps_multi_tag_scene_and_multi_scene_track() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _base_repo(root, with_scene=True)
        act2 = yaml.safe_load((root / "domain/demo/book1/spine/act-2.yaml").read_text(encoding="utf-8"))
        act2["scenes"][0]["journey_tags"] = [
            {
                "milestone_ref": f"{ARC}#mastery/first-weave",
                "role": "delta",
                "status": "accepted",
            },
            {
                "track_ref": f"{ARC}#nerve",
                "role": "texture",
                "status": "proposed",
            },
        ]
        _write(root / "domain/demo/book1/spine/act-2.yaml", act2)
        model = overlay_model(WORK, root=root)
        opening_nodes = [node for node in model["nodes"] if node["plan_id"] == "slot-opening"]
        assert len(opening_nodes) == 2
        assert {node["role"] for node in opening_nodes} == {"delta", "reinforce"}
        mastery_nodes = [node for node in model["nodes"] if node["track_ref"] == f"{ARC}#mastery"]
        assert {node["plan_id"] for node in mastery_nodes} == {"slot-opening", "slot-later"}
        html = render_overlay_html(model)
        assert "delta" in html
        assert "reinforce" in html
        assert "texture" in html
        payload = _html_payload(html)
        assert any(node["beat_id"] == f"{BEATS}#1" for node in payload["nodes"])
        assert any(node["scene_level"] for node in payload["nodes"] if node["plan_id"] == "slot-opening")


def test_overlay_escapes_author_text_and_keeps_non_ascii() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _base_repo(root)
        act1 = yaml.safe_load((root / "domain/demo/book1/spine/act-1.yaml").read_text(encoding="utf-8"))
        act1["scenes"][0]["title"] = 'Open <script>alert("x")</script> & café'
        act1["scenes"][0]["note"] = "Keep </script> out of executable JS."
        _write(root / "domain/demo/book1/spine/act-1.yaml", act1)
        html = write_overlay(WORK, root=root)
        assert "<script>alert" not in html
        assert "café" in html
        payload = _html_payload(html)
        assert payload["plan"][0]["title"] == 'Open <script>alert("x")</script> & café'
        assert "\\u003cscript>" in html or "\\u003c/script>" in html
        executable = html.split("<script>", 1)[1]
        assert "alert(" not in executable
        assert 'Open <script>' not in html


def test_unplaced_milestones_remain_visible() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _base_repo(root)
        model = overlay_model(WORK, root=root)
        unmapped = {item["ref"] for item in model["unmapped_milestones"]}
        assert f"{ARC}#mastery/first-weave" in unmapped
        assert f"{ARC}#nerve/holds" in unmapped
        html = render_overlay_html(model)
        payload = _html_payload(html)
        assert any(item["ref"] == f"{ARC}#mastery/first-weave" for item in payload["unmapped_milestones"])
        nerve = next(track for track in payload["tracks"] if track["id"] == "nerve")
        assert nerve["milestones"][0]["placed"] is False


def test_reorder_changes_overlay_order_without_changing_journey_identity() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _base_repo(root, with_scene=True)
        before = overlay_model(WORK, root=root)
        opening_before = next(node for node in before["nodes"] if node["plan_id"] == "slot-opening")
        act1 = yaml.safe_load((root / "domain/demo/book1/spine/act-1.yaml").read_text(encoding="utf-8"))
        opening = act1["scenes"].pop(0)
        opening["order"] = 2
        act1["scenes"][0]["order"] = 1
        act1["scenes"].append(opening)
        _write(root / "domain/demo/book1/spine/act-1.yaml", act1)
        after = overlay_model(WORK, root=root)
        assert [column["plan_id"] for column in after["columns"][:2]] == ["slot-aftermath", "slot-opening"]
        opening_after = next(node for node in after["nodes"] if node["plan_id"] == "slot-opening")
        assert opening_after["milestone_ref"] == opening_before["milestone_ref"]
        mastery = next(track for track in after["tracks"] if track["id"] == "mastery")
        assert [item["id"] for item in mastery["milestones"]] == ["awakens", "first-weave"]


def test_linked_card_uses_authoritative_literary_fields() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _base_repo(root, with_scene=True)
        scene_path = root / "domain/demo/book1/scenes/opening/scene.yaml"
        scene = yaml.safe_load(scene_path.read_text(encoding="utf-8"))
        scene["summary"] = "Authoritative linked summary."
        scene["literary_intent"] = "Authoritative intent."
        scene["reader_learning"] = ["The card is linked."]
        scene["reader_wonder"] = ["What follows from the card?"]
        scene["reader_withhold"] = ["Later mastery stays hidden."]
        _write(scene_path, scene)
        model = overlay_model(WORK, root=root)
        opening = next(row for row in model["plan"] if row["plan_id"] == "slot-opening")
        assert opening["literary_source"] == "scene"
        assert opening["summary"] == "Authoritative linked summary."
        assert opening["literary_intent"] == "Authoritative intent."
        assert opening["scene_path"]
        html = render_overlay_html(model)
        payload = _html_payload(html)
        linked = next(row for row in payload["plan"] if row["plan_id"] == "slot-opening")
        assert linked["reader_withhold"] == ["Later mastery stays hidden."]
        lightweight = next(row for row in payload["plan"] if row["plan_id"] == "slot-aftermath")
        assert lightweight["literary_source"] == "plan"
        assert lightweight["scene_id"] is None


def test_overlay_generation_is_read_only() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _base_repo(root, with_scene=True)
        before = _source_fingerprint(root)
        out = root / "overlay.html"
        write_overlay(WORK, out=out, root=root)
        after = _source_fingerprint(root)
        assert before == after
        assert out.is_file()
        projection = project_journeys(WORK, root=root)
        assert projection["plan"][0]["journey_tags"][0]["milestone_ref"] == f"{ARC}#mastery/awakens"


def test_filters_are_encoded_in_overlay_data() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _base_repo(root)
        html = render_overlay_html(overlay_model(WORK, root=root))
        payload = _html_payload(html)
        assert {lane["kind"] for lane in payload["lanes"]} == {"capability", "internal"}
        assert {lane["subject"] for lane in payload["lanes"]} == {"hero"}
        assert any(column["status"] == "maybe" for column in payload["columns"])
        assert any(column["unlinked"] for column in payload["columns"])
        assert 'id="filter-subject"' in html
        assert 'id="filter-kind"' in html
        assert 'id="filter-status"' in html


def test_live_book_overlay_uses_current_projection() -> None:
    childhood_before = scene_prose_hash(CHILDHOOD, root=ROOT)
    projection = project_journeys(LIVE_WORK, root=ROOT)
    model = overlay_model(LIVE_WORK, root=ROOT)
    assert model["counts"]["primary_plan_rows"] == len(projection["plan"]) == 36
    assert model["counts"]["alternatives"] == 1
    assert model["counts"]["tracks"] == 18
    assert model["counts"]["unmapped_milestones"] == len(projection["unmapped_milestones"])
    assert "act3-rift" not in {column["plan_id"] for column in model["columns"]}
    assert {column["act_order"] for column in model["columns"]} == {1, 2, 3, 4, 5}
    ids = [row["plan_id"] for row in projection["plan"]]
    opening = ["act1-ordinary-life", "act1-morning-by-the-water", "act1-commission",
               "act1-training-grounds", "act1-gift", "act1-tavern"]
    assert [key for key in ids if key in opening] == opening
    assert projection["plan"][ids.index("act1-commission")]["scene_id"].endswith("/106-the-commission")
    assert projection["plan"][ids.index("act1-gift")]["scene_id"].endswith("/108-the-gift")
    morning = projection["plan"][ids.index(opening[1])]
    assert morning["scene_id"] == "domain/anvernish/book1/scenes/105-a-morning-by-the-water"
    assert morning["journey_tags"][0]["role"] == "reinforce"
    training = projection["plan"][ids.index("act1-training-grounds")]
    assert training["scene_id"] == "domain/anvernish/book1/scenes/107-the-training-grounds"
    assert training["journey_tags"][0]["milestone_ref"].endswith("/practiced-combat-time")
    assert training["journey_tags"][0]["role"] == "reinforce"
    lions = projection["plan"][ids.index("sanctum-alpine-lions")]
    elder = projection["plan"][ids.index("sanctum-elder")]
    assert lions["scene_id"] == "domain/anvernish/book1/scenes/300-the-alpine-lions"
    assert elder["scene_id"] == "domain/anvernish/book1/scenes/310-how-long-little-one"
    assert elder["journey_tags"][0]["milestone_ref"].endswith("/growing-attachment")
    route = ["act1-panther", "act2-after-the-panther", "first-verdant-hollow",
             "sanctum-alpine-lions", "sanctum-elder",
             "act2-temple", "act3-underhollow", "withdrawal", "act4-yigoryl", "act4-choosing"]
    assert [key for key in ids if key in route] == route
    assert ids[-1] == "act4-choosing"
    assert ids.index("act2-nysera-at-work") < ids.index("act3-meeting")
    assert not {"act2-inside-the-demon", "act3-fully-free", "act4-final-fight"}.intersection(ids)
    html = render_overlay_html(model)
    payload = _html_payload(html)
    assert payload["work"] == LIVE_WORK
    assert any(lane["subject"] == "kaelin" for lane in payload["lanes"])
    mine = next(node for node in payload["nodes"] if node["plan_id"] == "act1-mine-fight")
    assert mine["role"] == "reinforce"
    assert mine["beat_action"]
    panther = next(node for node in payload["nodes"] if node["plan_id"] == "act1-panther")
    assert panther["scene_level"] is True
    assert scene_prose_hash(CHILDHOOD, root=ROOT) == childhood_before
    childhood = next(row for row in payload["plan"] if row["plan_id"] == "act1-childhood")
    assert childhood["literary_source"] == "scene"
    assert childhood["scene_path"]
