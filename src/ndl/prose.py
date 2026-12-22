"""Persist scene prose without returning the previous body."""

from __future__ import annotations

import re
from pathlib import Path

from ndl.history import archive_prose
from ndl.repo import repo_root, split_front_matter, split_raw_front_matter
from ndl.resolve import ResolveError, normalize_prose, prose_path, prose_word_count, read_scene, scene_layout

WORD_COUNT_LINE = re.compile(r"(?m)^word_count:[ \t]*\d+[ \t]*$")


def replace_scene_prose(
    scene_id: str,
    prose: str,
    *,
    root: Path | None = None,
) -> dict[str, object]:
    root = root or repo_root()
    try:
        _scene, scene_file = read_scene(scene_id, root=root)
        layout = scene_layout(scene_id, root=root)
        destination = prose_path(scene_id, root=root)
    except ResolveError as exc:
        raise FileNotFoundError(str(exc)) from exc
    body = normalize_prose(prose)
    if not body:
        raise ValueError("prose is empty")
    word_count = prose_word_count(body)
    if layout == "scene-centric":
        if destination.is_file() and destination.read_text(encoding="utf-8").strip():
            archive_prose(scene_id, root=root)
        destination.write_text(body + "\n", encoding="utf-8")
        return {
            "scene_id": scene_id,
            "path": destination.relative_to(root).as_posix(),
            "word_count": word_count,
            "front_matter_preserved": True,
            "previous_prose_returned": False,
        }
    text = scene_file.read_text(encoding="utf-8")
    meta, _body = split_front_matter(text)
    if not isinstance(meta, dict) or meta.get("type") != "scene":
        raise ValueError(f"{scene_id} is not a scene")
    raw_front, _old_body = split_raw_front_matter(text)
    if "word_count" in meta:
        raw_front = WORD_COUNT_LINE.sub(f"word_count: {word_count}", raw_front)
    scene_file.write_text(f"---{raw_front}---\n\n{body}\n", encoding="utf-8")
    return {
        "scene_id": scene_id,
        "path": scene_file.relative_to(root).as_posix(),
        "word_count": word_count,
        "front_matter_preserved": True,
        "previous_prose_returned": False,
    }


def render_write_result(result: dict[str, object]) -> str:
    return (
        f"wrote: {result['path']}\n"
        f"word_count: {result['word_count']}\n"
        "front_matter_preserved: true\n"
        "previous_prose_returned: false\n"
    )
