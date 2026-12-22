"""Authoring-boundary checks for the novelist creative prompt."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from ndl.brief import assemble_brief, render_brief, render_inspection  # noqa: E402
from ndl.resolve import read_prose  # noqa: E402

COLD_OPEN = "domain/anvernish/book1/scenes/000-cold-open"
ORDINARY = "domain/anvernish/book1/scenes/100-ordinary-life"
OPENING = "He existed before time and space knew which direction to go."


def test_cold_open_creative_prompt_is_literary_and_isolated() -> None:
    brief = assemble_brief(COLD_OPEN)
    prompt = render_brief(brief)
    inspection = render_inspection(brief)
    prose = read_prose(COLD_OPEN).lower()
    lowered = prompt.lower()

    assert prompt.startswith("1. Authoring assignment")
    assert "You may invent appropriate details" in prompt
    assert "Do not add canon" not in prompt
    assert "Do not invent canon" not in prompt
    assert "observable manifestations" in prompt
    assert "literary guidance" in prompt
    assert "not numerical quotas" in prompt
    assert OPENING in prompt
    assert "# Inspection" not in prompt
    assert "voice_loaded" not in prompt
    assert "previous_prose_included" not in prompt
    assert "write-prose" not in prompt
    assert prose not in lowered
    assert "The specific reason the planet caught his attention." in prompt
    assert "should not yet be explicitly revealed to the reader" in prompt
    assert "Do not invent a canonical answer" not in prompt
    assert "500" not in prompt
    assert "physical form should remain ambiguous" not in lowered
    assert "included:" in inspection
    assert "limitations:" in inspection
    assert brief["previous_prose_included"] is False
    assert "previous_prose" not in brief


def test_ordinary_life_prompt_gathers_reusable_context() -> None:
    brief = assemble_brief(ORDINARY)
    prompt = render_brief(brief)
    inspection = render_inspection(brief)
    prose = read_prose(ORDINARY)

    assert "Kimmi" in prompt
    assert "Highmere" in prompt
    assert "agricultural outskirts" in prompt.lower()
    assert "What has the patrol been doing?" in prompt
    assert prose not in prompt
    assert "# Inspection" not in prompt
    assert "000-cold-open" not in (ROOT / "src/ndl/context.py").read_text(encoding="utf-8")
    assert "000-cold-open" not in (ROOT / "src/ndl/inventory.py").read_text(encoding="utf-8")
    assert "selection_status:" in inspection
    assert brief["previous_prose_included"] is False


def test_revision_prompt_includes_current_prose_only_when_asked() -> None:
    fresh = render_brief(assemble_brief(COLD_OPEN))
    revision = assemble_brief(COLD_OPEN, revision=True)
    revised = render_brief(revision)
    prose = read_prose(COLD_OPEN)
    assert prose not in fresh
    assert prose in revised
    assert revision["previous_prose_included"] is True
    assert "Current prose for revision" in revised


def test_homeland_brief_render_stays_legacy() -> None:
    brief = assemble_brief("references/homeland/design/scenes/house-do-urden")
    rendered = render_brief(brief)
    assert brief["heatmap"]["intent"] == "observed"
    assert "# Inspection" in rendered
    assert "1. Authoring assignment" not in rendered


def test_context_module_has_no_scene_specific_ids() -> None:
    text = (ROOT / "src/ndl/context.py").read_text(encoding="utf-8")
    assert "000-cold-open" not in text
    assert "100-ordinary-life" not in text
    inventory = (ROOT / "src/ndl/inventory.py").read_text(encoding="utf-8")
    assert "000-cold-open" not in inventory
    assert "100-ordinary-life" not in inventory


if __name__ == "__main__":
    test_cold_open_creative_prompt_is_literary_and_isolated()
    test_ordinary_life_prompt_gathers_reusable_context()
    test_revision_prompt_includes_current_prose_only_when_asked()
    test_homeland_brief_render_stays_legacy()
    test_context_module_has_no_scene_specific_ids()
    print("5 passed")
