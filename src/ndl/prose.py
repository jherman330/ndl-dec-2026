"""Persist scene prose without returning the previous body."""

from __future__ import annotations

import re
from pathlib import Path

import yaml

from ndl.approve import observation_content_hash
from ndl.history import archive_prose, next_prose_revision_number
from ndl.repo import load_document, posix_rel, repo_root, split_front_matter, split_raw_front_matter
from ndl.resolve import (
    PROSE_REVISION_NAME,
    ResolveError,
    canonical_prose_path,
    existing_canonical_prose,
    is_scene_directory,
    legacy_prose_path,
    normalize_prose,
    prose_hash,
    prose_revisions_dir,
    prose_word_count,
    read_prose,
    read_scene,
    scene_layout,
)

WORD_COUNT_LINE = re.compile(r"(?m)^word_count:[ \t]*\d+[ \t]*$")
HISTORY_NAME = re.compile(r"^(\d+)-prose\.md$")
ROOT_REVISION_NAME = re.compile(r"^prose-v(\d+)\.md$")


class ProseError(Exception):
    """A prose write, candidate, or promotion could not be completed."""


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
    except ResolveError as exc:
        raise FileNotFoundError(str(exc)) from exc
    body = normalize_prose(prose)
    if not body:
        raise ValueError("prose is empty")
    word_count = prose_word_count(body)
    if layout == "scene-centric":
        destination = _ensure_canonical_location(scene_file.parent)
        if destination.is_file() and destination.read_text(encoding="utf-8").strip():
            archive_prose(scene_id, root=root)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(body + "\n", encoding="utf-8")
        return {
            "scene_id": scene_id,
            "path": destination.relative_to(root).as_posix(),
            "word_count": word_count,
            "front_matter_preserved": True,
            "previous_prose_returned": False,
            "candidate": False,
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
        "candidate": False,
    }


def write_prose_candidate(
    scene_id: str,
    prose: str,
    *,
    root: Path | None = None,
) -> dict[str, object]:
    root = root or repo_root()
    try:
        _scene, scene_file = read_scene(scene_id, root=root)
        layout = scene_layout(scene_id, root=root)
    except ResolveError as exc:
        raise FileNotFoundError(str(exc)) from exc
    if layout != "scene-centric":
        raise ProseError("candidate prose is available only for scene-centric scenes")
    body = normalize_prose(prose)
    if not body:
        raise ValueError("prose is empty")
    folder = prose_revisions_dir(scene_file.parent)
    folder.mkdir(parents=True, exist_ok=True)
    number = next_prose_revision_number(folder)
    destination = folder / f"prose-v{number}.md"
    if destination.exists():
        raise ProseError(f"refusing to overwrite prose revision {destination}")
    destination.write_text(body + "\n", encoding="utf-8")
    return {
        "scene_id": scene_id,
        "path": destination.relative_to(root).as_posix(),
        "word_count": prose_word_count(body),
        "front_matter_preserved": True,
        "previous_prose_returned": False,
        "candidate": True,
        "revision": f"prose-v{number}",
    }


def list_prose_revisions(scene_id: str, *, root: Path | None = None) -> dict[str, object]:
    root = root or repo_root()
    try:
        _scene, scene_file = read_scene(scene_id, root=root)
    except ResolveError as exc:
        raise FileNotFoundError(str(exc)) from exc
    canonical = existing_canonical_prose(scene_file.parent)
    revisions = []
    folder = prose_revisions_dir(scene_file.parent)
    if folder.is_dir():
        for path in sorted(folder.glob("prose-v*.md"), key=_revision_sort_key):
            text = path.read_text(encoding="utf-8")
            revisions.append(
                {
                    "revision": path.stem,
                    "path": posix_rel(path, root),
                    "prose_hash": prose_hash(text),
                    "word_count": prose_word_count(text),
                }
            )
    result: dict[str, object] = {
        "scene_id": scene_id,
        "canonical": None,
        "revisions": revisions,
    }
    if canonical is not None and canonical.is_file():
        text = canonical.read_text(encoding="utf-8")
        result["canonical"] = {
            "path": posix_rel(canonical, root),
            "prose_hash": prose_hash(text),
            "word_count": prose_word_count(text),
        }
    return result


def promote_prose_revision(
    scene_id: str,
    revision: str,
    *,
    root: Path | None = None,
) -> dict[str, object]:
    root = root or repo_root()
    try:
        _scene, scene_file = read_scene(scene_id, root=root)
        layout = scene_layout(scene_id, root=root)
    except ResolveError as exc:
        raise FileNotFoundError(str(exc)) from exc
    if layout != "scene-centric":
        raise ProseError("prose promotion is available only for scene-centric scenes")
    source = _revision_path(scene_file.parent, revision)
    if not source.is_file():
        raise ProseError(f"{scene_id} has no prose revision {revision}")
    body = normalize_prose(source.read_text(encoding="utf-8"))
    if not body:
        raise ProseError(f"{revision} is empty")
    destination = _ensure_canonical_location(scene_file.parent)
    current = read_prose(scene_id, root=root)
    archived = None
    if current and current != body:
        archived_path = archive_prose(scene_id, root=root)
        archived = posix_rel(archived_path, root) if archived_path else None
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(body + "\n", encoding="utf-8")
    return {
        "scene_id": scene_id,
        "path": posix_rel(destination, root),
        "revision": source.stem,
        "archived": archived,
        "prose_hash": prose_hash(body),
        "word_count": prose_word_count(body),
        "approved": False,
    }


def migrate_prose_layout(*, root: Path | None = None, dry_run: bool = False) -> dict[str, object]:
    root = root or repo_root()
    moved: list[dict[str, str]] = []
    refs: list[str] = []
    for scenes in _scene_roots(root):
        for scene_dir in sorted(path for path in scenes.iterdir() if is_scene_directory(path)):
            moved.extend(_migrate_scene_prose(scene_dir, root=root, dry_run=dry_run))
            if not dry_run:
                updated = _update_current_prose_ref(scene_dir, root=root)
                if updated:
                    refs.append(updated)
    return {"dry_run": dry_run, "moved": moved, "prose_refs": refs}


def render_write_result(result: dict[str, object]) -> str:
    lines = [
        f"wrote: {result['path']}",
        f"word_count: {result['word_count']}",
        "front_matter_preserved: true",
        "previous_prose_returned: false",
    ]
    if result.get("candidate"):
        lines.append("candidate: true")
        lines.append(f"revision: {result['revision']}")
    return "\n".join(lines) + "\n"


def render_revision_list(result: dict[str, object]) -> str:
    return yaml.safe_dump(result, sort_keys=False, allow_unicode=True, width=10000)


def render_promote_result(result: dict[str, object]) -> str:
    archived = result.get("archived") or "none"
    return (
        f"promoted: {result['revision']}\n"
        f"wrote: {result['path']}\n"
        f"archived: {archived}\n"
        f"prose_hash: {result['prose_hash']}\n"
        f"word_count: {result['word_count']}\n"
        "approved: false\n"
    )


def _ensure_canonical_location(scene_dir: Path) -> Path:
    destination = canonical_prose_path(scene_dir)
    legacy = legacy_prose_path(scene_dir)
    if destination.is_file() and legacy.is_file():
        if destination.read_bytes() != legacy.read_bytes():
            raise ProseError(f"{scene_dir} has two different canonical prose files")
        legacy.unlink()
        return destination
    if legacy.is_file() and not destination.is_file():
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(legacy.read_bytes())
        legacy.unlink()
    return destination


def _revision_path(scene_dir: Path, revision: str) -> Path:
    name = revision if revision.endswith(".md") else f"{revision}.md"
    if not name.startswith("prose-v"):
        name = f"prose-v{revision}.md" if revision.isdigit() else name
    if PROSE_REVISION_NAME.match(name) is None:
        raise ProseError(f"revision must be prose-vN, got {revision}")
    return prose_revisions_dir(scene_dir) / name


def _revision_sort_key(path: Path) -> tuple[int, str]:
    match = PROSE_REVISION_NAME.match(path.name)
    return (int(match.group(1)) if match else 0, path.name)


def _scene_roots(root: Path) -> list[Path]:
    found: list[Path] = []
    for base_name in ("domain", "references"):
        base = root / base_name
        if not base.exists():
            continue
        found.extend(path for path in base.rglob("scenes") if path.is_dir())
    return found


def _migrate_scene_prose(scene_dir: Path, *, root: Path, dry_run: bool) -> list[dict[str, str]]:
    moved: list[dict[str, str]] = []
    destination = canonical_prose_path(scene_dir)
    legacy = legacy_prose_path(scene_dir)
    if legacy.is_file():
        moved.append(_place_file(legacy, destination, root=root, dry_run=dry_run, remove_source=True))
    history = scene_dir / "prose" / "history"
    if history.is_dir():
        for path in sorted(history.glob("*-prose.md")):
            match = HISTORY_NAME.match(path.name)
            number = int(match.group(1)) if match else next_prose_revision_number(prose_revisions_dir(scene_dir))
            target = prose_revisions_dir(scene_dir) / f"prose-v{number}.md"
            moved.append(_place_revision(path, target, root=root, dry_run=dry_run))
        if not dry_run and history.is_dir() and not any(history.iterdir()):
            history.rmdir()
    for path in sorted(scene_dir.glob("prose-v*.md")):
        match = ROOT_REVISION_NAME.match(path.name)
        if match is None:
            continue
        target = prose_revisions_dir(scene_dir) / path.name
        moved.append(_place_revision(path, target, root=root, dry_run=dry_run))
    return [item for item in moved if item]


def _place_file(
    source: Path,
    destination: Path,
    *,
    root: Path,
    dry_run: bool,
    remove_source: bool,
) -> dict[str, str]:
    if destination.is_file():
        if destination.read_bytes() == source.read_bytes():
            if not dry_run and remove_source:
                source.unlink()
            return {
                "source": posix_rel(source, root),
                "destination": posix_rel(destination, root),
                "action": "identical",
            }
        raise ProseError(
            f"cannot migrate {posix_rel(source, root)} onto existing {posix_rel(destination, root)}"
        )
    if not dry_run:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(source.read_bytes())
        if destination.read_bytes() != source.read_bytes():
            raise ProseError(f"migration was not byte-identical: {posix_rel(source, root)}")
        if remove_source:
            source.unlink()
    return {
        "source": posix_rel(source, root),
        "destination": posix_rel(destination, root),
        "action": "moved",
    }


def _place_revision(source: Path, preferred: Path, *, root: Path, dry_run: bool) -> dict[str, str]:
    destination = preferred
    if destination.is_file() and destination.read_bytes() != source.read_bytes():
        folder = preferred.parent
        number = next_prose_revision_number(folder)
        destination = folder / f"prose-v{number}.md"
    return _place_file(source, destination, root=root, dry_run=dry_run, remove_source=True)


def _update_current_prose_ref(scene_dir: Path, *, root: Path) -> str | None:
    observation_path = scene_dir / "observation.yaml"
    canonical = canonical_prose_path(scene_dir)
    if not observation_path.is_file() or not canonical.is_file():
        return None
    text = observation_path.read_text(encoding="utf-8")
    old_ref = posix_rel(legacy_prose_path(scene_dir), root)
    new_ref = posix_rel(canonical, root)
    if f"prose_ref: {old_ref}" not in text:
        return None
    observation_path.write_text(text.replace(f"prose_ref: {old_ref}", f"prose_ref: {new_ref}", 1), encoding="utf-8")
    loaded = load_document(observation_path)
    if isinstance(loaded, dict) and loaded.get("status") == "approved":
        _refresh_observation_approval_hash(scene_dir, loaded, root=root)
    return posix_rel(observation_path, root)


def _refresh_observation_approval_hash(scene_dir: Path, observation: dict, *, root: Path) -> None:
    slug = scene_dir.name
    book_id = str(observation.get("work") or "").rsplit("/", 1)[0]
    if not book_id:
        return
    approval_path = root / book_id / "approvals" / f"{slug}-observation.yaml"
    if not approval_path.is_file():
        return
    record = load_document(approval_path)
    if not isinstance(record, dict) or record.get("decision") != "approved":
        return
    hashes = dict(record.get("hashes") or {})
    hashes["observation"] = observation_content_hash(observation)
    record["hashes"] = hashes
    notes = str(record.get("notes") or "").rstrip()
    marker = "Observation content hash restamped after the canonical prose path moved; the approval decision is unchanged."
    if marker not in notes:
        record["notes"] = f"{notes} {marker}".strip()
    approval_path.write_text(
        yaml.safe_dump(record, sort_keys=False, allow_unicode=True, width=10000),
        encoding="utf-8",
    )
