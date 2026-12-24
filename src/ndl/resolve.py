"""Resolve logical artifact ids across artifact-centric and scene-centric layouts."""

from __future__ import annotations

import hashlib
import re
from pathlib import Path

from ndl.repo import artifact_id, repo_root

SCENE_FILES = {
    "scene.yaml",
    "prose.md",
    "beats.yaml",
    "heatmap.yaml",
    "heatmap.observed.yaml",
    "worldstate.yaml",
    "observation.yaml",
}
HISTORICAL_OBSERVED = re.compile(r"^heatmap\.observed\.[A-Za-z0-9._-]+\.yaml$")
RUN_PREFIX = re.compile(r"^(\d+)-")
PROSE_REVISION_NAME = re.compile(r"^prose-v(\d+)\.md$")


class ResolveError(Exception):
    """A logical id could not be resolved to one authoritative file."""


def normalize_prose(text: str) -> str:
    """Normalize prose for hashing and word count.

    Line endings become LF. Leading and trailing whitespace are stripped.
    Internal spacing and wording are otherwise preserved.
    """
    return text.replace("\r\n", "\n").replace("\r", "\n").strip()


def prose_hash(text: str) -> str:
    """SHA-256 of normalized prose. Empty prose hashes as the empty string."""
    return hashlib.sha256(normalize_prose(text).encode("utf-8")).hexdigest()


def prose_word_count(text: str) -> int:
    body = normalize_prose(text)
    return len(body.split()) if body else 0


def is_archive(path: Path) -> bool:
    return "archive" in path.parts


def is_scene_directory(path: Path) -> bool:
    return path.is_dir() and (path / "scene.yaml").is_file() and not is_archive(path)


def is_canonical_prose_path(path: Path) -> bool:
    if path.name != "prose.md":
        return False
    if (path.parent / "scene.yaml").is_file():
        return True
    return path.parent.name == "prose" and (path.parent.parent / "scene.yaml").is_file()


def is_editorial_prose_path(path: Path) -> bool:
    if path.parent.name == "history" and path.parent.parent.name == "prose":
        return True
    return (
        path.parent.name == "revisions"
        and path.parent.parent.name == "prose"
        and PROSE_REVISION_NAME.match(path.name) is not None
    )


def is_scene_centric_path(path: Path) -> bool:
    if is_archive(path):
        return False
    if is_canonical_prose_path(path):
        return True
    if path.name in SCENE_FILES and (path.parent / "scene.yaml").is_file():
        return True
    if HISTORICAL_OBSERVED.match(path.name) and (path.parent / "scene.yaml").is_file():
        return True
    if path.parent.name in {"evaluations", "runs"} and (path.parent.parent / "scene.yaml").is_file():
        return True
    if (
        path.parent.name == "history"
        and path.parent.parent.name == "observations"
        and (path.parent.parent.parent / "scene.yaml").is_file()
    ):
        return True
    if is_editorial_prose_path(path):
        return False
    if path.name == "manifest.yaml" and path.parent.parent.name == "revisions":
        return True
    return False


def logical_id(path: Path, root: Path | None = None) -> str:
    root = root or repo_root()
    path = path.resolve()
    if is_canonical_prose_path(path) or is_editorial_prose_path(path):
        raise ResolveError(f"{path} is literary content, not an artifact")
    if is_scene_centric_path(path):
        return _scene_centric_id(path, root)
    if path.name == "spine.yaml" and path.parent.name == "spine" and not is_archive(path):
        return path.parent.relative_to(root).as_posix()
    return artifact_id(path, root)


def resolve(identifier: str, *, root: Path | None = None) -> Path:
    root = root or repo_root()
    candidates = _candidates(root, identifier)
    unique = _unique_paths(candidates)
    if len(unique) > 1:
        listed = ", ".join(path.relative_to(root).as_posix() for path in unique)
        raise ResolveError(f"{identifier} is ambiguous: {listed}")
    if not unique:
        raise ResolveError(f"{identifier} does not resolve")
    return unique[0]


def resolve_optional(identifier: str, *, root: Path | None = None) -> Path | None:
    try:
        return resolve(identifier, root=root)
    except ResolveError as exc:
        if "does not resolve" in str(exc):
            return None
        raise


def scene_layout(scene_id: str, *, root: Path | None = None) -> str:
    path = resolve(scene_id, root=root)
    if path.name == "scene.yaml":
        return "scene-centric"
    return "artifact-centric"


def canonical_prose_path(scene_dir: Path) -> Path:
    return scene_dir / "prose" / "prose.md"


def legacy_prose_path(scene_dir: Path) -> Path:
    return scene_dir / "prose.md"


def prose_revisions_dir(scene_dir: Path) -> Path:
    return scene_dir / "prose" / "revisions"


def existing_canonical_prose(scene_dir: Path) -> Path | None:
    current = canonical_prose_path(scene_dir)
    if current.is_file():
        return current
    legacy = legacy_prose_path(scene_dir)
    if legacy.is_file():
        return legacy
    return None


def scene_dir_from_prose(path: Path) -> Path:
    if path.name == "prose.md" and path.parent.name == "prose":
        return path.parent.parent
    return path.parent


def prose_path(scene_id: str, *, root: Path | None = None) -> Path:
    root = root or repo_root()
    scene = resolve(scene_id, root=root)
    if scene.name == "scene.yaml":
        existing = existing_canonical_prose(scene.parent)
        return existing or canonical_prose_path(scene.parent)
    return scene


def read_scene(scene_id: str, *, root: Path | None = None) -> tuple[dict, Path]:
    from ndl.repo import load_document, split_front_matter

    root = root or repo_root()
    path = resolve(scene_id, root=root)
    if path.name == "scene.yaml":
        loaded = load_document(path)
    else:
        loaded, _body = split_front_matter(path.read_text(encoding="utf-8"))
    if not isinstance(loaded, dict) or loaded.get("type") != "scene":
        raise ResolveError(f"{scene_id} is not a scene")
    return loaded, path


def read_prose(scene_id: str, *, root: Path | None = None) -> str:
    from ndl.repo import split_front_matter

    root = root or repo_root()
    scene = resolve(scene_id, root=root)
    if scene.name == "scene.yaml":
        path = existing_canonical_prose(scene.parent)
        if path is None:
            return ""
        return normalize_prose(path.read_text(encoding="utf-8"))
    _meta, body = split_front_matter(scene.read_text(encoding="utf-8"))
    return normalize_prose(body)


def prescribed_heatmap_path(scene_id: str, *, root: Path | None = None) -> Path | None:
    root = root or repo_root()
    if scene_layout(scene_id, root=root) == "scene-centric":
        path = resolve(scene_id, root=root).parent / "heatmap.yaml"
        return path if path.is_file() else None
    heatmap_id = scene_id.replace("/scenes/", "/heatmaps/")
    return resolve_optional(heatmap_id, root=root)


def book_dir_for(identifier: str, root: Path | None = None) -> Path | None:
    root = root or repo_root()
    parts = identifier.split("/")
    if len(parts) >= 3 and parts[0] in {"domain", "references"}:
        return root / parts[0] / parts[1] / parts[2] if parts[0] == "domain" else root / parts[0] / parts[1]
    return None


def discover_runs(book_dir: Path) -> list[Path]:
    found: list[Path] = []
    runs_dir = book_dir / "runs"
    if runs_dir.is_dir():
        found.extend(
            path
            for path in runs_dir.glob("*.yaml")
            if path.is_file() and not is_archive(path)
        )
    scenes = book_dir / "scenes"
    if scenes.is_dir():
        for scene_dir in sorted(scenes.iterdir()):
            if not is_scene_directory(scene_dir):
                continue
            run_dir = scene_dir / "runs"
            if run_dir.is_dir():
                found.extend(path for path in run_dir.glob("*.yaml") if path.is_file())
    return sorted(found, key=_run_sort_key)


def run_number(path: Path) -> int | None:
    match = RUN_PREFIX.match(path.name)
    return int(match.group(1)) if match else None


def render_resolve(identifier: str, *, root: Path | None = None) -> str:
    root = root or repo_root()
    path = resolve(identifier, root=root)
    return path.relative_to(root).as_posix() + "\n"


def _candidates(root: Path, identifier: str) -> list[Path]:
    found: list[Path] = []
    for suffix in (".md", ".yaml", ".yml"):
        path = root / f"{identifier}{suffix}"
        if path.is_file() and not is_archive(path):
            found.append(path)
    found.extend(_scene_centric_candidates(root, identifier))
    found.extend(_spine_folder_candidates(root, identifier))
    return found


def _spine_folder_candidates(root: Path, identifier: str) -> list[Path]:
    parts = identifier.split("/")
    if len(parts) < 3 or parts[-1] != "spine":
        return []
    path = root.joinpath(*parts) / "spine.yaml"
    if path.is_file() and not is_archive(path):
        return [path]
    return []


def _scene_centric_candidates(root: Path, identifier: str) -> list[Path]:
    found: list[Path] = []
    parts = identifier.split("/")
    if len(parts) < 2:
        return found
    kind = parts[-2]
    name = parts[-1]
    parent = root.joinpath(*parts[:-2]) if len(parts) > 2 else root
    if kind == "scenes":
        path = parent / "scenes" / name / "scene.yaml"
        if path.is_file():
            found.append(path)
    elif kind == "beats":
        path = parent / "scenes" / name / "beats.yaml"
        if path.is_file() and (path.parent / "scene.yaml").is_file():
            found.append(path)
    elif kind == "heatmaps":
        if name.endswith("-observed"):
            slug = name[: -len("-observed")]
            path = parent / "scenes" / slug / "heatmap.observed.yaml"
        else:
            path = parent / "scenes" / name / "heatmap.yaml"
        if path.is_file() and (path.parent / "scene.yaml").is_file():
            found.append(path)
    elif kind == "evaluations":
        found.extend(_named_scene_files(parent / "scenes", "evaluations", f"{name}.md"))
    elif kind == "runs":
        found.extend(_named_scene_files(parent / "scenes", "runs", f"{name}.yaml"))
    elif kind == "worldstate":
        path = parent / "scenes" / name / "worldstate.yaml"
        if path.is_file() and (path.parent / "scene.yaml").is_file():
            found.append(path)
    elif kind == "observations":
        path = parent / "scenes" / name / "observation.yaml"
        if path.is_file() and (path.parent / "scene.yaml").is_file():
            found.append(path)
    if len(parts) >= 4 and parts[-3] == "observations" and parts[-2] == "history":
        book = root.joinpath(*parts[:-3])
        token = parts[-1]
        if "-" in token:
            slug, number = token.rsplit("-", 1)
            path = book / "scenes" / slug / "observations" / "history" / f"{number}-observation.yaml"
            if path.is_file() and (path.parent.parent.parent / "scene.yaml").is_file():
                found.append(path)
    if len(parts) >= 3 and parts[-2] == "revisions":
        book = root.joinpath(*parts[:-2])
        token = parts[-1]
        if "-" in token:
            slug, number = token.rsplit("-", 1)
            path = book / "scenes" / slug / "revisions" / number / "manifest.yaml"
            if path.is_file():
                found.append(path)
    if len(parts) >= 4 and parts[-3] == "approvals" and parts[-2] == "history":
        book = root.joinpath(*parts[:-3])
        path = book / "approvals" / "history" / f"{parts[-1]}.yaml"
        if path.is_file():
            found.append(path)
    return found


def _named_scene_files(scenes: Path, folder: str, filename: str) -> list[Path]:
    found: list[Path] = []
    if not scenes.is_dir():
        return found
    for scene_dir in scenes.iterdir():
        if not is_scene_directory(scene_dir):
            continue
        path = scene_dir / folder / filename
        if path.is_file():
            found.append(path)
    return found


def _scene_centric_id(path: Path, root: Path) -> str:
    rel = path.resolve().relative_to(root)
    parts = rel.parts
    if path.name == "scene.yaml":
        return Path(*parts[:-1]).as_posix()
    if path.parent.name == "history" and path.parent.parent.name == "observations":
        scene_dir = path.parent.parent.parent
    elif path.name == "manifest.yaml" and path.parent.parent.name == "revisions":
        scene_dir = path.parent.parent.parent
    elif path.name in SCENE_FILES or HISTORICAL_OBSERVED.match(path.name):
        scene_dir = path.parent
    else:
        scene_dir = path.parent.parent
    book = scene_dir.parent.parent
    slug = scene_dir.name
    book_id = book.relative_to(root).as_posix()
    if path.name == "beats.yaml":
        return f"{book_id}/beats/{slug}"
    if path.name == "heatmap.yaml":
        return f"{book_id}/heatmaps/{slug}"
    if path.name == "worldstate.yaml":
        return f"{book_id}/worldstate/{slug}"
    if path.name == "observation.yaml":
        return f"{book_id}/observations/{slug}"
    if path.parent.name == "history" and path.parent.parent.name == "observations":
        number = path.name.split("-", 1)[0]
        return f"{book_id}/observations/history/{slug}-{number}"
    if path.name == "manifest.yaml" and path.parent.parent.name == "revisions":
        return f"{book_id}/revisions/{slug}-{path.parent.name}"
    if path.name == "heatmap.observed.yaml":
        return f"{book_id}/heatmaps/{slug}-observed"
    if HISTORICAL_OBSERVED.match(path.name):
        token = path.name[len("heatmap.observed.") : -len(".yaml")]
        return f"{book_id}/heatmaps/{slug}-observed-{token}"
    if path.parent.name == "evaluations":
        return f"{book_id}/evaluations/{path.stem}"
    if path.parent.name == "runs":
        return f"{book_id}/runs/{path.stem}"
    raise ResolveError(f"unrecognized scene-centric artifact: {rel.as_posix()}")


def _unique_paths(paths: list[Path]) -> list[Path]:
    seen: set[Path] = set()
    unique: list[Path] = []
    for path in paths:
        resolved = path.resolve()
        if resolved not in seen:
            seen.add(resolved)
            unique.append(resolved)
    return unique


def _run_sort_key(path: Path) -> tuple[int, str]:
    number = run_number(path)
    return (number if number is not None else 10**9, path.name)
