"""Repository paths and small file helpers."""

from __future__ import annotations

from pathlib import Path

import yaml


def repo_root() -> Path:
    here = Path.cwd().resolve()
    for candidate in (here, *here.parents):
        if (candidate / "pyproject.toml").is_file() and (candidate / "references").is_dir():
            return candidate
    return here


def posix_rel(path: Path, root: Path | None = None) -> str:
    root = root or repo_root()
    return path.resolve().relative_to(root).as_posix()


def artifact_id(path: Path, root: Path | None = None) -> str:
    root = root or repo_root()
    return path.resolve().relative_to(root).with_suffix("").as_posix()


def load_yaml(path: Path) -> object:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def dump_yaml(path: Path, data: object, header: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    body = yaml.safe_dump(
        data,
        sort_keys=False,
        allow_unicode=True,
        width=10000,
    )
    path.write_text(header.rstrip() + "\n" + body, encoding="utf-8")


def split_front_matter(text: str) -> tuple[object, str]:
    raw_front, body = split_raw_front_matter(text)
    loaded = yaml.safe_load(raw_front) or {}
    return loaded, body


def split_raw_front_matter(text: str) -> tuple[str, str]:
    if not text.startswith("---"):
        raise ValueError("missing YAML front matter")
    parts = text.split("---", 2)
    if len(parts) < 3:
        raise ValueError("front matter was not closed")
    return parts[1], parts[2]


def load_document(path: Path) -> object:
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".md":
        meta, _body = split_front_matter(text)
        return meta
    if path.suffix.lower() in {".yaml", ".yml"}:
        return load_yaml(path)
    raise ValueError(f"unsupported artifact type: {path.suffix}")
