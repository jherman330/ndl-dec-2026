"""Temporal biography facts stay applicable to the scene's fictional time."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from ndl.brief import assemble_brief, render_brief  # noqa: E402
from ndl.inventory import build_inventory  # noqa: E402
from ndl.selection import load_current_selection  # noqa: E402

CHILDHOOD = "domain/anvernish/book1/scenes/130-childhood"
TAVERN = "domain/anvernish/book1/scenes/110-tavern"
ORDINARY = "domain/anvernish/book1/scenes/100-ordinary-life"


def _facts(scene_id: str) -> dict[str, str]:
    inventory = build_inventory(scene_id, root=ROOT)
    return {
        str(section.get("text")): str(section.get("temporal"))
        for section in inventory["sections"]
        if section.get("kind") == "character-fact"
    }


def test_childhood_facts_distinguish_opening_scene_and_future() -> None:
    facts = _facts(CHILDHOOD)
    assert facts["Kimmi is eight years old."] == "opening"
    assert facts["Kaelin is twelve years old."] == "opening"
    assert facts["Kaelin has never previously experienced weaving or magical perception."] == "opening"
    assert facts["Kimmi's and Kaelin's families are killed in the childhood attack."] == "scene"
    assert facts["Kaelin discovers Power at the Sanctum of Embers."] == "future"
    assert facts["Yigoryl gives Kimmi the staff."] == "future"
    assert facts["Kimmi is five feet seven inches and about one hundred forty-five pounds, with green eyes and black hair cut short."] == "future"
    assert facts["Kimmi is a captain in the military watch."] == "future"


def test_tavern_facts_keep_opening_state_and_exclude_later_developments() -> None:
    facts = _facts(TAVERN)
    assert facts["Kimmi is twenty at the beginning of Book One."] == "opening"
    assert facts["Kimmi is a captain in the military watch."] == "opening"
    assert facts["Kimmi does not own the watch tavern."] == "opening"
    assert facts["Kaelin has weave-sight and practical Time."] == "opening"
    assert facts["Kimmi is eight years old."] == "prior"
    assert facts["The panther mortally wounds Kimmi, and her inner weave awakens."] == "future"
    assert facts["Yigoryl gives Kimmi the staff."] == "future"
    assert facts["Kaelin discovers Power at the Sanctum of Embers."] == "future"


def test_novelist_projection_excludes_future_facts_without_warnings() -> None:
    for scene_id in (CHILDHOOD, TAVERN, ORDINARY):
        selection = load_current_selection(scene_id, root=ROOT)
        assert selection["fresh"] is True
        prompt = render_brief(assemble_brief(scene_id, root=ROOT)).lower()
        assert "not current" not in prompt
        assert "pre-panther" not in prompt
        assert "discovers power" not in prompt
        assert "yigoryl gives" not in prompt
    childhood = render_brief(assemble_brief(CHILDHOOD, root=ROOT)).lower()
    assert "eight years old" in childhood or "kimmi is 8" in childhood or "kimmi is eight" in childhood
    assert "five feet seven" not in childhood
    assert "one hundred forty-five" not in childhood
    tavern = render_brief(assemble_brief(TAVERN, root=ROOT)).lower()
    assert "does not own" in tavern
    assert "owns the tavern" not in tavern
    assert "owns the watch tavern" not in tavern


if __name__ == "__main__":
    test_childhood_facts_distinguish_opening_scene_and_future()
    test_tavern_facts_keep_opening_state_and_exclude_later_developments()
    test_novelist_projection_excludes_future_facts_without_warnings()
    print("3 passed")
