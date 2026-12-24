"""Scene-centric layout, resolution, and isolation checks."""

from __future__ import annotations

import hashlib
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from ndl.brief import assemble_brief  # noqa: E402
from ndl.prose import replace_scene_prose  # noqa: E402
from ndl.resolve import ResolveError, discover_runs, prose_word_count, read_prose, resolve, run_number  # noqa: E402
from ndl.validate import _scene_centric_schema_doc, validate_repo  # noqa: E402


def test_resolve_homeland_and_anvernish() -> None:
    homeland = resolve("references/homeland/design/scenes/house-do-urden")
    assert homeland == ROOT / "references/homeland/design/scenes/house-do-urden.md"
    scene = resolve("domain/anvernish/book1/scenes/000-cold-open")
    assert scene == ROOT / "domain/anvernish/book1/scenes/000-cold-open/scene.yaml"
    beats = resolve("domain/anvernish/book1/beats/000-cold-open")
    assert beats == ROOT / "domain/anvernish/book1/scenes/000-cold-open/beats.yaml"
    heatmap = resolve("domain/anvernish/book1/heatmaps/000-cold-open")
    assert heatmap == ROOT / "domain/anvernish/book1/scenes/000-cold-open/heatmap.yaml"


def test_homeland_brief_keeps_observed_heatmap() -> None:
    brief = assemble_brief("references/homeland/design/scenes/house-do-urden")
    assert brief["heatmap"]["intent"] == "observed"
    assert brief["heatmap"]["rubric"] == "fantasy.v1"
    assert len(brief["heatmap"]["scores"]) == 11
    assert brief["previous_prose_included"] is False


def test_fresh_brief_does_not_need_prose_file() -> None:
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
        brief = assemble_brief("domain/anvernish/book1/scenes/000-cold-open", root=root)
        assert brief["previous_prose_included"] is False
        assert "previous_prose" not in brief
        assert not (root / "domain/anvernish/book1/scenes/000-cold-open/prose.md").exists()


def test_conflict_when_both_layouts_exist() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        scene_dir = root / "domain/anvernish/book1/scenes/000-cold-open"
        scene_dir.mkdir(parents=True)
        shutil.copy2(ROOT / "domain/anvernish/book1/scenes/000-cold-open/scene.yaml", scene_dir / "scene.yaml")
        (root / "domain/anvernish/book1/scenes/000-cold-open.md").write_text(
            "---\nid: domain/anvernish/book1/scenes/000-cold-open\ntype: scene\nwork: domain/anvernish/book1/work\nstatus: draft\norigin: authored\nliterary_intent: x\n---\n\nBody.\n",
            encoding="utf-8",
        )
        try:
            resolve("domain/anvernish/book1/scenes/000-cold-open", root=root)
        except ResolveError as exc:
            assert "ambiguous" in str(exc)
        else:
            raise AssertionError("expected a layout conflict")


def test_prose_md_is_not_a_validated_artifact() -> None:
    errors = validate_repo(ROOT)
    assert errors == []
    assert not any("prose.md" in error for error in errors)


def test_scene_centric_write_leaves_card_unchanged() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for relative in (
            "domain/anvernish/book1/scenes/000-cold-open/scene.yaml",
            "domain/anvernish/book1/scenes/000-cold-open/prose/prose.md",
        ):
            destination = root / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / relative, destination)
        card = (root / "domain/anvernish/book1/scenes/000-cold-open/scene.yaml").read_text(encoding="utf-8")
        replace_scene_prose(
            "domain/anvernish/book1/scenes/000-cold-open",
            "He existed before time and space knew which direction to go.",
            root=root,
        )
        assert (root / "domain/anvernish/book1/scenes/000-cold-open/scene.yaml").read_text(encoding="utf-8") == card
        assert "word_count" not in card


def test_run_discovery_keeps_book_order() -> None:
    runs = discover_runs(ROOT / "domain/anvernish/book1")
    numbers = [run_number(path) for path in runs]
    assert numbers
    assert all(isinstance(number, int) for number in numbers)
    assert numbers == sorted(numbers)
    assert len(numbers) == len(set(numbers))


def test_evaluation_hash_mismatch_is_not_a_validation_error() -> None:
    evaluation = (ROOT / "domain/anvernish/book1/scenes/000-cold-open/evaluations/000-cold-open-blind-reader.md").read_text(
        encoding="utf-8"
    )
    prose = read_prose("domain/anvernish/book1/scenes/000-cold-open")
    current = hashlib.sha256(prose.encode("utf-8")).hexdigest()
    assert "c1bb20c29305b1dbe1f55e404725608311d2d8b06aadb911485d8768498145f4" in evaluation
    assert current != "c1bb20c29305b1dbe1f55e404725608311d2d8b06aadb911485d8768498145f4"
    errors = validate_repo(ROOT)
    assert errors == []


def test_approved_scene_centric_derives_word_count() -> None:
    path = ROOT / "domain/anvernish/book1/scenes/000-cold-open/scene.yaml"
    prose = read_prose("domain/anvernish/book1/scenes/000-cold-open")
    doc = {"status": "approved"}
    schema_doc = _scene_centric_schema_doc(path, doc)
    assert schema_doc["word_count"] == prose_word_count(prose)
    assert schema_doc["word_count"] > 0
    assert "word_count" not in path.read_text(encoding="utf-8")


def test_fresh_ordinary_life_brief_omits_existing_prose() -> None:
    prose = read_prose("domain/anvernish/book1/scenes/100-ordinary-life")
    brief = assemble_brief("domain/anvernish/book1/scenes/100-ordinary-life")
    assert prose
    assert "previous_prose" not in brief
    assert brief.get("previous_prose_included") is False
    assert prose not in str(brief.get("literary_intent"))


if __name__ == "__main__":
    test_resolve_homeland_and_anvernish()
    test_homeland_brief_keeps_observed_heatmap()
    test_fresh_brief_does_not_need_prose_file()
    test_conflict_when_both_layouts_exist()
    test_prose_md_is_not_a_validated_artifact()
    test_scene_centric_write_leaves_card_unchanged()
    test_run_discovery_keeps_book_order()
    test_evaluation_hash_mismatch_is_not_a_validation_error()
    test_approved_scene_centric_derives_word_count()
    test_fresh_ordinary_life_brief_omits_existing_prose()
    print("10 passed")
