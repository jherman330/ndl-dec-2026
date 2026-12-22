"""Deterministic resolution of scene dependency identifiers.

Logical artifact ids resolve through the artifact resolver. Stable slugs resolve
against an index built from existing headings, biography names, and named
entities already present in world files. Ambiguous slugs are reported. Broad
lexical matching is not used as a substitute for this resolution.
"""

from __future__ import annotations

import re
from pathlib import Path

from ndl.repo import artifact_id, load_document, posix_rel, split_front_matter
from ndl.resolve import ResolveError, is_archive, resolve, resolve_optional

HEADING = re.compile(r"^(#{1,6})\s+(.*)$")
LEAD_NAME = re.compile(
    r"^(?:The\s+)?([A-Za-z][A-Za-z]+(?:\s+[A-Za-z][A-Za-z]+)*)\."
)
SKIP_HEADINGS = {
    "clear up",
    "opening",
    "overview",
    "places",
    "hierarchy",
    "layout",
    "open",
    "catalog",
    "constraints",
    "left out for now",
    "left undeveloped",
    "working institutions",
}
DEPENDENCY_KINDS = ("characters", "locations", "factions", "entities", "artifacts")
CAST_KINDS = ("appearing", "impacting")
FAMILIARITY_VALUES = ("personal", "sight", "reputation", "stranger")


class DependencyError(Exception):
    """A dependency identifier could not be resolved unambiguously."""


def slugify(text: str) -> str:
    cleaned = re.sub(r"^\d+\.\s*", "", text).strip().lower()
    cleaned = cleaned.replace("'", "")
    cleaned = re.sub(r"[^a-z0-9]+", "-", cleaned).strip("-")
    return cleaned


def section_slug(text: str) -> str:
    cleaned = text.strip().lower().replace("'", "")
    cleaned = re.sub(r"[^a-z0-9]+", "-", cleaned).strip("-")
    return cleaned


def slug_keys(text: str) -> set[str]:
    slug = slugify(text)
    keys = {slug} if slug else set()
    if slug.startswith("the-") and len(slug) > 4:
        keys.add(slug[4:])
    return keys


def empty_dependencies() -> dict[str, list[str]]:
    return {kind: [] for kind in DEPENDENCY_KINDS}


def scene_dependencies(scene: dict) -> dict[str, list[str]]:
    raw = scene.get("dependencies")
    result = empty_dependencies()
    if not isinstance(raw, dict):
        return result
    for kind in DEPENDENCY_KINDS:
        values = raw.get(kind) or []
        if isinstance(values, list):
            result[kind] = [str(item) for item in values if str(item).strip()]
    return result


def empty_cast() -> dict[str, list[dict]]:
    return {kind: [] for kind in CAST_KINDS}


def scene_cast(scene: dict) -> dict[str, list[dict]]:
    raw = scene.get("cast")
    result = empty_cast()
    if not isinstance(raw, dict):
        return result
    for kind in CAST_KINDS:
        values = raw.get(kind) or []
        if not isinstance(values, list):
            continue
        entries = []
        for item in values:
            if isinstance(item, dict) and str(item.get("name") or "").strip():
                entries.append(dict(item))
        result[kind] = entries
    return result


def resolve_cast_identifier(identifier: str, *, index: dict, root: Path) -> dict:
    identifier = identifier.strip()
    if "/" in identifier:
        return _resolve_artifact("cast", identifier, root=root)
    last_error = None
    for kind in ("characters", "entities", "locations", "factions"):
        try:
            resolved = resolve_dependency(kind, identifier, index=index, root=root)
            resolved["kind"] = "cast"
            return resolved
        except DependencyError as exc:
            last_error = exc
    raise DependencyError(str(last_error) if last_error else f"cast id {identifier!r} does not resolve")


def resolve_scene_cast(scene_id: str, scene: dict, *, root: Path) -> dict:
    world = _world_name(scene_id)
    index = build_entity_index(root, world) if world else empty_index()
    declared = scene_cast(scene)
    resolved: dict[str, list[dict]] = {kind: [] for kind in CAST_KINDS}
    errors: list[str] = []
    for kind, entries in declared.items():
        for entry in entries:
            record = {
                "name": entry.get("name"),
                "id": entry.get("id"),
                "familiarity": entry.get("familiarity"),
                "name_known": entry.get("name_known"),
                "reason": entry.get("reason"),
                "status": "unestablished",
            }
            identifier = entry.get("id")
            if isinstance(identifier, str) and identifier.strip():
                try:
                    match = resolve_cast_identifier(identifier, index=index, root=root)
                    record.update(
                        {
                            "status": "resolved",
                            "source_id": match.get("source_id"),
                            "section_id": match.get("section_id"),
                            "path": match.get("path"),
                            "target": match.get("target"),
                            "resolved_name": match.get("name"),
                        }
                    )
                except DependencyError as exc:
                    errors.append(str(exc))
                    record["status"] = "unresolved" if "does not resolve" in str(exc) else "ambiguous"
                    record["error"] = str(exc)
            resolved[kind].append(record)
    return {
        "declared": declared,
        "resolved": resolved,
        "errors": errors,
    }


def biography_source_ids(dependencies: dict, cast: dict | None = None) -> set[str]:
    found: set[str] = set()
    resolved = dependencies.get("resolved") or {}
    for kind in ("characters", "entities"):
        for item in resolved.get(kind) or []:
            source_id = item.get("source_id")
            path = str(item.get("path") or "")
            if item.get("status") == "resolved" and isinstance(source_id, str) and "/bios/" in path.replace("\\", "/"):
                found.add(source_id)
            elif item.get("status") == "resolved" and isinstance(source_id, str) and "/bios/" in source_id:
                found.add(source_id)
    if isinstance(cast, dict):
        for kind in CAST_KINDS:
            for item in (cast.get("resolved") or {}).get(kind) or []:
                source_id = item.get("source_id")
                path = str(item.get("path") or "")
                if item.get("status") == "resolved" and isinstance(source_id, str) and (
                    "/bios/" in path.replace("\\", "/") or "/bios/" in source_id
                ):
                    found.add(source_id)
    return found


def resolve_scene_dependencies(scene_id: str, scene: dict, *, root: Path) -> dict:
    world = _world_name(scene_id)
    index = build_entity_index(root, world) if world else empty_index()
    resolved: dict[str, list[dict]] = {kind: [] for kind in DEPENDENCY_KINDS}
    errors: list[str] = []
    deps = scene_dependencies(scene)
    for kind, identifiers in deps.items():
        for identifier in identifiers:
            try:
                resolved[kind].append(resolve_dependency(kind, identifier, index=index, root=root))
            except DependencyError as exc:
                errors.append(str(exc))
                resolved[kind].append(
                    {
                        "identifier": identifier,
                        "kind": kind,
                        "status": "unresolved" if "does not resolve" in str(exc) else "ambiguous",
                        "error": str(exc),
                    }
                )
    return {
        "declared": deps,
        "resolved": resolved,
        "errors": errors,
        "index_size": {kind: len(index.get(kind) or []) for kind in DEPENDENCY_KINDS},
    }


def resolve_dependency(kind: str, identifier: str, *, index: dict, root: Path) -> dict:
    identifier = identifier.strip()
    if kind == "artifacts" or "/" in identifier:
        return _resolve_artifact(kind, identifier, root=root)
    matches = _slug_matches(kind, identifier, index)
    unique = _unique_targets(matches)
    if not unique:
        raise DependencyError(f"{kind} dependency {identifier!r} does not resolve")
    if len(unique) > 1:
        listed = ", ".join(sorted(item["target"] for item in unique))
        raise DependencyError(f"{kind} dependency {identifier!r} is ambiguous: {listed}")
    chosen = unique[0]
    return {
        "identifier": identifier,
        "kind": kind,
        "status": "resolved",
        "name": chosen["name"],
        "source_id": chosen["source_id"],
        "section_id": chosen.get("section_id"),
        "path": chosen.get("path"),
        "target": chosen["target"],
    }


def build_entity_index(root: Path, world: str | None) -> dict[str, list[dict]]:
    index = empty_index()
    if not world:
        return index
    world_dir = root / "domain" / world / "world"
    _index_bios(index, world_dir / "bios", root)
    _index_headings(index, "locations", world_dir / "geography.md", root, kind_label="location")
    _index_headings(index, "factions", world_dir / "politics.md", root, kind_label="faction")
    _index_institution_table(index, world_dir / "politics.md", root)
    _index_named_world_entities(index, world_dir / "world.md", root)
    _index_artifacts(index, world_dir, root)
    return index


def empty_index() -> dict[str, list[dict]]:
    return {kind: [] for kind in DEPENDENCY_KINDS}


def _resolve_artifact(kind: str, identifier: str, *, root: Path) -> dict:
    try:
        path = resolve(identifier, root=root)
    except ResolveError as exc:
        raise DependencyError(f"{kind} dependency {identifier!r} does not resolve: {exc}") from exc
    loaded = None
    try:
        loaded = load_document(path)
    except (OSError, ValueError):
        loaded = None
    name = identifier
    if isinstance(loaded, dict):
        name = str(loaded.get("name") or loaded.get("title") or identifier)
    source_id = identifier if "/" in identifier else artifact_id(path, root)
    return {
        "identifier": identifier,
        "kind": kind,
        "status": "resolved",
        "name": name,
        "source_id": source_id,
        "section_id": None,
        "path": posix_rel(path, root),
        "target": source_id,
    }


def _slug_matches(kind: str, identifier: str, index: dict) -> list[dict]:
    keys = slug_keys(identifier)
    keys.add(slugify(identifier))
    found = []
    for entry in index.get(kind) or []:
        entry_keys = set(entry.get("keys") or [])
        if keys & entry_keys:
            found.append(entry)
    if kind == "entities":
        for extra_kind in ("characters", "locations", "factions"):
            for entry in index.get(extra_kind) or []:
                entry_keys = set(entry.get("keys") or [])
                if keys & entry_keys:
                    found.append(entry)
    if kind == "characters":
        for entry in index.get("characters") or []:
            if identifier == entry.get("source_id"):
                found.append(entry)
    return found


def _unique_targets(matches: list[dict]) -> list[dict]:
    unique: dict[str, dict] = {}
    for item in matches:
        unique[item["target"]] = item
    return list(unique.values())


def _index_bios(index: dict, bios: Path, root: Path) -> None:
    if not bios.exists():
        return
    for path in sorted(bios.rglob("*")):
        if path.suffix.lower() not in {".md", ".yaml", ".yml"} or not path.is_file() or is_archive(path):
            continue
        try:
            loaded = load_document(path)
        except (OSError, ValueError):
            continue
        if not isinstance(loaded, dict) or loaded.get("type") != "bio":
            continue
        name = loaded.get("name")
        if not isinstance(name, str) or not name.strip():
            continue
        source_id = str(loaded.get("id") or artifact_id(path, root))
        entry = {
            "name": name,
            "keys": sorted(slug_keys(name) | {slugify(path.stem)}),
            "source_id": source_id,
            "section_id": None,
            "path": posix_rel(path, root),
            "target": source_id,
        }
        index["characters"].append(entry)
        index["entities"].append(entry)


def _index_headings(index: dict, kind: str, path: Path, root: Path, *, kind_label: str) -> None:
    if not path.is_file():
        return
    source_id = artifact_id(path, root)
    for title, _text in _markdown_sections(path):
        key = re.sub(r"^\d+\.\s*", "", title).strip().lower()
        if key in SKIP_HEADINGS or title.lower() in SKIP_HEADINGS:
            continue
        name = re.sub(r"^\d+\.\s*", "", title).strip()
        if not name or not name[0].isupper():
            continue
        section = section_slug(title)
        entry = {
            "name": name,
            "keys": sorted(slug_keys(name)),
            "source_id": source_id,
            "section_id": section,
            "path": posix_rel(path, root),
            "target": f"{source_id}#{section}",
            "label": kind_label,
        }
        index[kind].append(entry)


def _index_institution_table(index: dict, path: Path, root: Path) -> None:
    if not path.is_file():
        return
    source_id = artifact_id(path, root)
    body = _markdown_body(path.read_text(encoding="utf-8"))
    watch_section = None
    for title, _text in _markdown_sections(path):
        if slugify(title) == "the-watch":
            watch_section = section_slug(title)
    for line in body.splitlines():
        if "|" not in line:
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) < 2 or set(cells[0]) <= {"-", ":"}:
            continue
        working = cells[1]
        if not working or working.lower() in {"working name", "proposed name"}:
            continue
        keys = slug_keys(working)
        target_section = None
        if "watch" in keys or "military-watch" in keys:
            target_section = watch_section
        if target_section is None:
            matches = [
                entry
                for entry in index["factions"]
                if keys & set(entry.get("keys") or [])
            ]
            unique = _unique_targets(matches)
            if len(unique) == 1:
                target_section = unique[0].get("section_id")
        if not target_section:
            continue
        index["factions"].append(
            {
                "name": working,
                "keys": sorted(keys),
                "source_id": source_id,
                "section_id": target_section,
                "path": posix_rel(path, root),
                "target": f"{source_id}#{target_section}",
            }
        )


def _index_named_world_entities(index: dict, path: Path, root: Path) -> None:
    if not path.is_file():
        return
    source_id = artifact_id(path, root)
    for title, text in _markdown_sections(path):
        key = title.lower()
        if "ancient powers" not in key and "factions" not in key:
            continue
        section = section_slug(title)
        for paragraph in re.split(r"\n\s*\n", text):
            lead = paragraph.strip().splitlines()[0] if paragraph.strip() else ""
            match = LEAD_NAME.match(lead)
            if not match:
                continue
            name = match.group(1).strip()
            if name.lower() in {"the", "a"}:
                continue
            bio_targets = [
                entry
                for entry in index["characters"]
                if slug_keys(name) & set(entry.get("keys") or [])
            ]
            unique_bios = _unique_targets(bio_targets)
            if len(unique_bios) == 1:
                continue
            index["entities"].append(
                {
                    "name": name,
                    "keys": sorted(slug_keys(name) | slug_keys(lead.split(".")[0])),
                    "source_id": source_id,
                    "section_id": section,
                    "path": posix_rel(path, root),
                    "target": f"{source_id}#{section}#{slugify(name)}",
                }
            )


def _index_artifacts(index: dict, world_dir: Path, root: Path) -> None:
    if not world_dir.exists():
        return
    for path in sorted(world_dir.rglob("*")):
        if path.suffix.lower() not in {".md", ".yaml", ".yml"} or not path.is_file() or is_archive(path):
            continue
        source_id = artifact_id(path, root)
        index["artifacts"].append(
            {
                "name": path.stem,
                "keys": [slugify(path.stem)],
                "source_id": source_id,
                "section_id": None,
                "path": posix_rel(path, root),
                "target": source_id,
            }
        )


def _markdown_sections(path: Path) -> list[tuple[str, str]]:
    return _sections(_markdown_body(path.read_text(encoding="utf-8")))


def _markdown_body(text: str) -> str:
    if text.startswith("---"):
        try:
            _meta, body = split_front_matter(text)
            return body
        except ValueError:
            return text
    return text


def _sections(body: str) -> list[tuple[str, str]]:
    sections: list[tuple[str, str]] = []
    title = "Opening"
    lines: list[str] = []
    for line in body.splitlines():
        heading = HEADING.match(line)
        if heading:
            if lines:
                sections.append((title, "\n".join(lines).strip()))
            title = heading.group(2).strip()
            lines = []
            continue
        lines.append(line)
    if lines:
        sections.append((title, "\n".join(lines).strip()))
    return sections


def _world_name(scene_id: str) -> str | None:
    parts = scene_id.split("/")
    if len(parts) >= 2 and parts[0] == "domain":
        return parts[1]
    return None


def optional_artifact(identifier: str, *, root: Path) -> Path | None:
    return resolve_optional(identifier, root=root)
