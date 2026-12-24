"""Canonical prose layout, editorial revisions, and restoration."""

from __future__ import annotations

import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from ndl.brief import assemble_brief  # noqa: E402
from ndl.prose import (  # noqa: E402
    migrate_prose_layout,
    promote_prose_revision,
    replace_scene_prose,
    write_prose_candidate,
)
from ndl.resolve import prose_hash, prose_path, read_prose  # noqa: E402
from ndl.validate import validate_repo  # noqa: E402
from ndl.worldstate import scene_prose_hash  # noqa: E402

SCENE = "domain/demo/book1/scenes/100-start"
CHILDHOOD = "domain/anvernish/book1/scenes/130-childhood"
CHILDHOOD_HASH = "495a042f160af5fad940fec66287d88b11123c639fa003fbfb769b9ea640e6e2"
LIVE_HASHES = {
    "domain/anvernish/book1/scenes/000-cold-open/prose/prose.md": "d17ed1683d3a396b042f762f637fa9971baf62570dbc97ca51de2bfb8012cd8f",
    "domain/anvernish/book1/scenes/100-ordinary-life/prose/prose.md": "e638716433b5f0b83d3744ece4045f4c4199201cad05de03b5477769abfec293",
    "domain/anvernish/book1/scenes/110-tavern/prose/prose.md": "c5b7a30fb56c90c865843108a74a0e75738a05407e43636d2da68f04f4b381d1",
    "domain/anvernish/book1/scenes/110-tavern/prose/revisions/prose-v1.md": "2717d1bbfc215aac0839994bbaa73ef40e0d643760be9eb9cacfe1ce5a502ae3",
    "domain/anvernish/book1/scenes/110-tavern/prose/revisions/prose-v2.md": "8dd8078a3a2d5b90d3c9bb0e20df4efae441889d4a7dc28181960ca522461d1b",
    "domain/anvernish/book1/scenes/120-outside-tavern/prose/prose.md": "1c0515792b484d7224149b2d6db4d33a100d8ed21cb2eb01410a7467cfd00a00",
    "domain/anvernish/book1/scenes/120-outside-tavern/prose/revisions/prose-v1.md": "95c4a017cef2ab56a2cb74a938550bde409fb384441aa1f2fd68d1401d20ebc0",
    "domain/anvernish/book1/scenes/130-childhood/prose/prose.md": CHILDHOOD_HASH,
    "domain/anvernish/book1/scenes/140-road-to-stonehollow/prose/prose.md": "a1673094fd463185320cdb6afc79bffd37e581cab3463d5ce418e1e18aeacad0",
    "domain/anvernish/book1/scenes/140-road-to-stonehollow/prose/revisions/prose-v1.md": "a1673094fd463185320cdb6afc79bffd37e581cab3463d5ce418e1e18aeacad0",
    "domain/anvernish/book1/scenes/140-road-to-stonehollow/prose/revisions/prose-v2.md": "165590186d271ff21edbc23172095b064336df1d56004c7cc4a45071c22846d3",
    "domain/anvernish/book1/scenes/150-stonehollow-approach/prose/prose.md": "7c6d4e9fd9194de63308c7f16a94aee839348075782874b6765c0a56c0294e71",
    "domain/anvernish/book1/scenes/160-stonehollow-investigation/prose/prose.md": "3218dc8b90a5e76042d4188cc0f6a0985bf0988ee4c9935ab865bbe1687d5755",
    "domain/anvernish/book1/scenes/170-stonehollow-mine-encounter/prose/prose.md": "5540516a7d53ab43cd43b46fbc96c35223421e0e5a54795fa57f6a9cb3fa07f0",
    "domain/anvernish/book1/scenes/170-stonehollow-mine-encounter/prose/revisions/prose-v1.md": "608c8da3cef8f044c8b9eb972d73b7a454532bdf62de4ee4b4a87b0397afbce6",
}


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _install_scene(root: Path, *, prose: str | None = "Kimmi waits at the gate.\n") -> Path:
    scene_dir = root / "domain/demo/book1/scenes/100-start"
    _write(
        scene_dir / "scene.yaml",
        "id: domain/demo/book1/scenes/100-start\n"
        "type: scene\n"
        "work: domain/demo/book1/work\n"
        "status: draft\n"
        "origin: authored\n"
        "literary_intent: Wait.\n",
    )
    if prose is not None:
        _write(scene_dir / "prose.md", prose)
    return scene_dir


def test_live_canonical_and_historical_prose_hashes() -> None:
    for relative, expected in LIVE_HASHES.items():
        path = ROOT / relative
        assert path.is_file(), relative
        assert prose_hash(path.read_text(encoding="utf-8")) == expected
    assert not (ROOT / "domain/anvernish/book1/scenes/110-tavern/prose.md").exists()
    assert not (ROOT / "domain/anvernish/book1/scenes/170-stonehollow-mine-encounter/prose-v1.md").exists()
    assert (ROOT / "domain/anvernish/book1/scenes/110-tavern/revisions/001/prose.md").is_file()
    assert scene_prose_hash(CHILDHOOD, root=ROOT) == CHILDHOOD_HASH
    errors = validate_repo(ROOT)
    assert errors == []


def test_migration_preserves_bytes_and_numbering() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        scene_dir = _install_scene(root, prose="Canonical body.\n")
        _write(scene_dir / "prose" / "history" / "001-prose.md", "First history.\n")
        _write(scene_dir / "prose" / "history" / "002-prose.md", "Second history.\n")
        _write(scene_dir / "prose-v1.md", "Root candidate.\n")
        before = {
            "canonical": (scene_dir / "prose.md").read_bytes(),
            "history1": (scene_dir / "prose" / "history" / "001-prose.md").read_bytes(),
            "history2": (scene_dir / "prose" / "history" / "002-prose.md").read_bytes(),
            "root": (scene_dir / "prose-v1.md").read_bytes(),
        }
        migrate_prose_layout(root=root)
        assert (scene_dir / "prose" / "prose.md").read_bytes() == before["canonical"]
        assert (scene_dir / "prose" / "revisions" / "prose-v1.md").read_bytes() == before["history1"]
        assert (scene_dir / "prose" / "revisions" / "prose-v2.md").read_bytes() == before["history2"]
        collided = (scene_dir / "prose" / "revisions" / "prose-v3.md").read_bytes()
        assert collided == before["root"]
        assert not (scene_dir / "prose.md").exists()
        assert not (scene_dir / "prose-v1.md").exists()
        assert prose_path(SCENE, root=root) == scene_dir / "prose" / "prose.md"
        assert read_prose(SCENE, root=root) == "Canonical body."


def test_new_write_uses_canonical_layout_and_preserves_previous() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        scene_dir = _install_scene(root, prose=None)
        replace_scene_prose(SCENE, "First generated body.", root=root)
        canonical = scene_dir / "prose" / "prose.md"
        assert canonical.read_text(encoding="utf-8").strip() == "First generated body."
        replace_scene_prose(SCENE, "Second generated body.", root=root)
        archived = scene_dir / "prose" / "revisions" / "prose-v1.md"
        assert archived.read_text(encoding="utf-8").strip() == "First generated body."
        assert canonical.read_text(encoding="utf-8").strip() == "Second generated body."
        replace_scene_prose(SCENE, "Third generated body.", root=root)
        assert (scene_dir / "prose" / "revisions" / "prose-v2.md").is_file()
        assert not (scene_dir / "prose" / "revisions" / "prose-v1.md").read_text(encoding="utf-8").startswith("Second")


def test_candidate_does_not_replace_canonical_prose() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        scene_dir = _install_scene(root)
        migrate_prose_layout(root=root)
        before = read_prose(SCENE, root=root)
        result = write_prose_candidate(SCENE, "A quieter revision of the wait.", root=root)
        assert result["candidate"] is True
        assert read_prose(SCENE, root=root) == before
        candidate = scene_dir / "prose" / "revisions" / "prose-v1.md"
        assert "quieter revision" in candidate.read_text(encoding="utf-8")
        assert "quieter revision" not in read_prose(SCENE, root=root)
        assert prose_path(SCENE, root=root) == scene_dir / "prose" / "prose.md"


def test_promotion_archives_current_and_keeps_revision() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        scene_dir = _install_scene(root)
        migrate_prose_layout(root=root)
        write_prose_candidate(SCENE, "Restored earlier wait.", root=root)
        replace_scene_prose(SCENE, "Current canonical wait.", root=root)
        result = promote_prose_revision(SCENE, "prose-v1", root=root)
        assert result["approved"] is False
        assert read_prose(SCENE, root=root) == "Restored earlier wait."
        assert (scene_dir / "prose" / "revisions" / "prose-v1.md").read_text(encoding="utf-8").strip() == (
            "Restored earlier wait."
        )
        archived = [
            path.read_text(encoding="utf-8").strip()
            for path in (scene_dir / "prose" / "revisions").glob("prose-v*.md")
        ]
        assert "Current canonical wait." in archived
        assert "Kimmi waits at the gate." in archived


def test_fresh_live_brief_still_omits_previous_prose() -> None:
    prose = read_prose("domain/anvernish/book1/scenes/100-ordinary-life")
    brief = assemble_brief("domain/anvernish/book1/scenes/100-ordinary-life")
    assert prose
    assert "previous_prose" not in brief
    revision = assemble_brief("domain/anvernish/book1/scenes/100-ordinary-life", revision=True)
    assert revision["previous_prose"] == prose


if __name__ == "__main__":
    test_live_canonical_and_historical_prose_hashes()
    test_migration_preserves_bytes_and_numbering()
    test_new_write_uses_canonical_layout_and_preserves_previous()
    test_candidate_does_not_replace_canonical_prose()
    test_promotion_archives_current_and_keeps_revision()
    test_fresh_live_brief_still_omits_previous_prose()
    print("6 passed")
