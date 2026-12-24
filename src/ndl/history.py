"""Local revision history for scene prose, approvals, and coherent scene revisions."""

from __future__ import annotations

import shutil
from pathlib import Path

import yaml

from ndl.repo import load_document, posix_rel
from ndl.resolve import (
    PROSE_REVISION_NAME,
    prose_hash,
    prose_path,
    prose_revisions_dir,
    read_prose,
    read_scene,
    scene_dir_from_prose,
)


def next_history_number(folder: Path, pattern: str) -> int:
    if not folder.is_dir():
        return 1
    existing = sorted(folder.glob(pattern))
    return len(existing) + 1


def next_prose_revision_number(folder: Path) -> int:
    highest = 0
    if folder.is_dir():
        for path in folder.glob("prose-v*.md"):
            match = PROSE_REVISION_NAME.match(path.name)
            if match:
                highest = max(highest, int(match.group(1)))
    return highest + 1


def archive_prose(scene_id: str, *, root: Path) -> Path | None:
    current = prose_path(scene_id, root=root)
    if not current.is_file():
        return None
    body = current.read_bytes()
    if not body.decode("utf-8").strip():
        return None
    scene_dir = scene_dir_from_prose(current)
    folder = prose_revisions_dir(scene_dir)
    folder.mkdir(parents=True, exist_ok=True)
    number = next_prose_revision_number(folder)
    destination = folder / f"prose-v{number}.md"
    if destination.exists():
        raise FileExistsError(f"refusing to overwrite prose revision {destination}")
    destination.write_bytes(body)
    return destination


def archive_approval(approval_id: str, *, root: Path) -> Path | None:
    current = root / f"{approval_id}.yaml"
    if not current.is_file():
        return None
    loaded = load_document(current)
    if not isinstance(loaded, dict):
        loaded = {"raw": current.read_text(encoding="utf-8")}
    folder = current.parent / "history"
    folder.mkdir(parents=True, exist_ok=True)
    number = next_history_number(folder, f"{current.stem}-*.yaml")
    destination = folder / f"{current.stem}-{number:03d}.yaml"
    loaded["historical"] = True
    loaded["revision"] = number
    loaded["id"] = f"{approval_id.rsplit('/', 1)[0]}/history/{current.stem}-{number:03d}"
    destination.write_text(
        yaml.safe_dump(loaded, sort_keys=False, allow_unicode=True, width=10000),
        encoding="utf-8",
    )
    return destination


def snapshot_scene_revision(scene_id: str, *, root: Path, notes: str | None = None) -> dict:
    scene, scene_path = read_scene(scene_id, root=root)
    scene_dir = scene_path.parent
    folder = scene_dir / "revisions"
    folder.mkdir(parents=True, exist_ok=True)
    number = next_history_number(folder, "[0-9][0-9][0-9]")
    destination = folder / f"{number:03d}"
    destination.mkdir(parents=True, exist_ok=True)
    files: dict[str, str] = {}
    copies = {
        "scene": scene_dir / "scene.yaml",
        "beats": scene_dir / "beats.yaml",
        "heatmap": scene_dir / "heatmap.yaml",
        "prose": prose_path(scene_id, root=root),
        "observation": scene_dir / "observation.yaml",
        "worldstate": scene_dir / "worldstate.yaml",
        "selection": scene_dir / "context" / "selection.yaml",
    }
    for key, source in copies.items():
        if source.is_file():
            target = destination / source.name if key != "selection" else destination / "selection.yaml"
            shutil.copy2(source, target)
            files[key] = posix_rel(target, root)
    book_id = str(scene.get("work") or "").rsplit("/", 1)[0] or scene_id.rsplit("/scenes/", 1)[0]
    slug = scene_id.rsplit("/", 1)[-1]
    approval_ids = []
    for approval_name in (f"{slug}-prose", f"{slug}-observation"):
        source = root / book_id / "approvals" / f"{approval_name}.yaml"
        if source.is_file():
            target = destination / f"{approval_name}.yaml"
            shutil.copy2(source, target)
            approval_ids.append(posix_rel(target, root))
    prose = read_prose(scene_id, root=root)
    observation = None
    observation_path = scene_dir / "observation.yaml"
    if observation_path.is_file():
        loaded = load_document(observation_path)
        if isinstance(loaded, dict):
            observation = loaded
    manifest = {
        "id": f"{book_id}/revisions/{slug}-{number:03d}",
        "type": "scene-revision",
        "work": scene.get("work"),
        "scene_id": scene_id,
        "revision": number,
        "status": "historical",
        "files": files,
        "approvals": approval_ids,
        "notes": notes or "Historical coherent scene revision. It does not contribute to active narrative context.",
    }
    if prose:
        manifest["prose_hash"] = prose_hash(prose)
    if observation:
        manifest["observation_id"] = observation.get("id")
        if isinstance(observation.get("revision"), int):
            manifest["observation_revision"] = observation["revision"]
    manifest_path = destination / "manifest.yaml"
    manifest_path.write_text(
        yaml.safe_dump(manifest, sort_keys=False, allow_unicode=True, width=10000),
        encoding="utf-8",
    )
    return {
        "revision": number,
        "path": posix_rel(destination, root),
        "manifest": posix_rel(manifest_path, root),
        "id": manifest["id"],
    }


def inspect_scene_revision(scene_id: str, revision: int, *, root: Path) -> dict:
    scene, scene_path = read_scene(scene_id, root=root)
    folder = scene_path.parent / "revisions" / f"{revision:03d}"
    manifest_path = folder / "manifest.yaml"
    if not manifest_path.is_file():
        raise FileNotFoundError(f"{scene_id} has no historical revision {revision:03d}")
    manifest = load_document(manifest_path)
    if not isinstance(manifest, dict):
        raise ValueError(f"{scene_id} revision {revision:03d} manifest is not a mapping")
    files = {}
    for key, rel in (manifest.get("files") or {}).items():
        path = root / str(rel)
        if path.is_file():
            files[key] = path.read_text(encoding="utf-8")
    approvals = {}
    for rel in manifest.get("approvals") or []:
        path = root / str(rel)
        if path.is_file():
            approvals[path.name] = path.read_text(encoding="utf-8")
    return {
        "scene_id": scene_id,
        "work": scene.get("work"),
        "revision": revision,
        "manifest": manifest,
        "files": files,
        "approvals": approvals,
        "path": posix_rel(folder, root),
        "contributes_to_active_context": False,
    }
