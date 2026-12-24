"""Temporal applicability for biography facts and scene projection.

Facts use the existing biography claim fields. A fact may name the scene or
temporal scope in which it becomes true. Presentation order is not fictional
chronology: a childhood flashback can sit after a book-present scene.
"""

from __future__ import annotations

import re
from pathlib import Path

from ndl.repo import load_document
from ndl.resolve import is_scene_directory

SCOPE_RANK = {
    "primordial": 0,
    "childhood": 1,
    "youth": 2,
    "book-present": 3,
}

WARNING_MARKERS = (
    "not current",
    "not yet true",
    "later development",
    "later-book",
    "book-present facts",
    "are later",
    "not current childhood",
)

SENTENCE = re.compile(r"(?<=[.!?])\s+")


def scene_documents(root: Path, work: str | None) -> dict[str, dict]:
    found: dict[str, dict] = {}
    if not isinstance(work, str):
        return found
    book_dir = root / Path(work).parent
    scenes = book_dir / "scenes"
    if not scenes.is_dir():
        return found
    for scene_dir in scenes.iterdir():
        if not is_scene_directory(scene_dir):
            continue
        path = scene_dir / "scene.yaml"
        try:
            loaded = load_document(path)
        except (OSError, ValueError):
            continue
        if isinstance(loaded, dict) and isinstance(loaded.get("id"), str):
            found[loaded["id"]] = loaded
    return found


def known_scopes(scenes: dict[str, dict]) -> set[str]:
    return {
        str(scene.get("temporal_scope"))
        for scene in scenes.values()
        if isinstance(scene.get("temporal_scope"), str) and scene.get("temporal_scope")
    }


def scene_rank(scene: dict) -> tuple[int, int]:
    scope = scene.get("temporal_scope") if isinstance(scene.get("temporal_scope"), str) else None
    order = scene.get("order") if isinstance(scene.get("order"), int) else 0
    return (SCOPE_RANK.get(scope or "", 50), order)


def claim_applicability(claim: dict, scene: dict, scenes: dict[str, dict]) -> str:
    true_in = claim.get("true_in")
    if not isinstance(true_in, str) or not true_in.strip():
        return "opening"
    true_in = true_in.strip()
    current_id = scene.get("id")
    current_scope = scene.get("temporal_scope") if isinstance(scene.get("temporal_scope"), str) else None
    if true_in == current_scope:
        return "opening"
    if true_in in SCOPE_RANK and current_scope in SCOPE_RANK:
        if SCOPE_RANK[true_in] > SCOPE_RANK[current_scope]:
            return "future"
        if SCOPE_RANK[true_in] < SCOPE_RANK[current_scope]:
            return "prior"
        return "opening"
    if true_in == current_id:
        return "scene"
    target = scenes.get(true_in)
    if not isinstance(target, dict):
        return "future"
    if scene_rank(target) > scene_rank(scene):
        return "future"
    return "opening"


def future_needles(sections: list[dict]) -> list[str]:
    needles: list[str] = []
    for section in sections:
        if section.get("temporal") != "future":
            continue
        text = str(section.get("text") or "").strip()
        if text:
            needles.append(text.lower())
        for token in _distinctive_tokens(text):
            needles.append(token)
    return needles


def filter_projection_text(text: str, needles: list[str]) -> str:
    kept: list[str] = []
    for sentence in _sentences(text):
        lowered = sentence.lower()
        if any(marker in lowered for marker in WARNING_MARKERS):
            continue
        if any(_needle_matches(needle, lowered) for needle in needles):
            continue
        kept.append(sentence)
    return " ".join(kept).strip()


def _sentences(text: str) -> list[str]:
    found: list[str] = []
    for block in text.splitlines():
        cleaned = block.strip()
        if not cleaned:
            continue
        parts = SENTENCE.split(cleaned) if cleaned else []
        found.extend(part.strip() for part in parts if part.strip())
    return found or ([text.strip()] if text.strip() else [])


def _needle_matches(needle: str, lowered: str) -> bool:
    if not needle:
        return False
    if " " in needle or any(char.isdigit() for char in needle):
        return needle in lowered
    return re.search(rf"\b{re.escape(needle)}\b", lowered) is not None


def _distinctive_tokens(text: str) -> list[str]:
    lowered = text.lower()
    tokens = []
    for token in (
        "power",
        "panther",
        "sanctum",
        "multi-weaver",
        "5 feet 7",
        "five feet seven",
        "145 pounds",
        "one hundred forty-five",
        "stubble",
        "captain",
    ):
        if _needle_matches(token, lowered):
            tokens.append(token)
    return tokens
