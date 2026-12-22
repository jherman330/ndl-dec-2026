"""Move Anvernish Book One live scenes into scene-centric directories."""

from __future__ import annotations

import hashlib
import shutil
from pathlib import Path

from ndl.repo import repo_root, split_front_matter, split_raw_front_matter
from ndl.resolve import normalize_prose

BOOK = Path("domain/anvernish/book1")
SCENES = (
    {
        "slug": "000-cold-open",
        "runs": tuple(range(1, 18)),
        "evaluation": "000-cold-open-blind-reader.md",
    },
    {
        "slug": "100-ordinary-life",
        "runs": (18, 19),
        "evaluation": None,
    },
)
OBSOLETE_DIRS = ("beats", "heatmaps", "runs", "evaluations")


def migrate_scene_layout(*, dry_run: bool = False, root: Path | None = None) -> dict[str, object]:
    root = root or repo_root()
    book = root / BOOK
    plan = _plan(book)
    if dry_run:
        return {"dry_run": True, "actions": plan}
    _assert_ready(book, plan)
    created: list[str] = []
    moved: list[dict[str, str]] = []
    for item in plan:
        source = root / item["source"]
        destination = root / item["destination"]
        destination.parent.mkdir(parents=True, exist_ok=True)
        if item["action"] == "split-card":
            _write_scene_card(source, destination)
            created.append(item["destination"])
        elif item["action"] == "split-prose":
            _write_prose(source, destination)
            created.append(item["destination"])
        elif item["action"] == "move":
            shutil.copy2(source, destination)
            if _sha(source) != _sha(destination):
                raise RuntimeError(f"move was not byte-identical: {item['source']}")
            moved.append({"source": item["source"], "destination": item["destination"]})
        else:
            raise RuntimeError(f"unknown action {item['action']}")
    _verify_staged(root, plan)
    for item in plan:
        source = root / item["source"]
        if item["action"] in {"split-card", "split-prose", "move"} and source.exists():
            if item["action"] == "split-prose":
                continue
            source.unlink()
    for slug in (scene["slug"] for scene in SCENES):
        original = book / "scenes" / f"{slug}.md"
        if original.exists():
            original.unlink()
    removed = _remove_obsolete(book)
    return {
        "dry_run": False,
        "created": created,
        "moved": moved,
        "removed": removed,
    }


def _plan(book: Path) -> list[dict[str, str]]:
    actions: list[dict[str, str]] = []
    for scene in SCENES:
        slug = str(scene["slug"])
        scene_md = f"{BOOK.as_posix()}/scenes/{slug}.md"
        scene_dir = f"{BOOK.as_posix()}/scenes/{slug}"
        actions.append({"action": "split-card", "source": scene_md, "destination": f"{scene_dir}/scene.yaml"})
        actions.append({"action": "split-prose", "source": scene_md, "destination": f"{scene_dir}/prose.md"})
        actions.append(
            {
                "action": "move",
                "source": f"{BOOK.as_posix()}/beats/{slug}.yaml",
                "destination": f"{scene_dir}/beats.yaml",
            }
        )
        actions.append(
            {
                "action": "move",
                "source": f"{BOOK.as_posix()}/heatmaps/{slug}.yaml",
                "destination": f"{scene_dir}/heatmap.yaml",
            }
        )
        evaluation = scene["evaluation"]
        if isinstance(evaluation, str):
            actions.append(
                {
                    "action": "move",
                    "source": f"{BOOK.as_posix()}/evaluations/{evaluation}",
                    "destination": f"{scene_dir}/evaluations/{evaluation}",
                }
            )
        for path in sorted((book / "runs").glob("*.yaml")):
            number = _run_number(path.name)
            if number in scene["runs"]:
                actions.append(
                    {
                        "action": "move",
                        "source": f"{BOOK.as_posix()}/runs/{path.name}",
                        "destination": f"{scene_dir}/runs/{path.name}",
                    }
                )
    return actions


def _assert_ready(book: Path, plan: list[dict[str, str]]) -> None:
    root = book.parents[2]
    missing = [item["source"] for item in plan if not (root / item["source"]).is_file()]
    if missing:
        raise FileNotFoundError("missing sources: " + ", ".join(missing))
    existing = [item["destination"] for item in plan if (root / item["destination"]).exists()]
    if existing:
        raise FileExistsError("destinations already exist: " + ", ".join(existing))
    run_files = sorted((book / "runs").glob("*.yaml"))
    planned_runs = {item["source"] for item in plan if item["source"].startswith(f"{BOOK.as_posix()}/runs/")}
    unexpected = [path.name for path in run_files if f"{BOOK.as_posix()}/runs/{path.name}" not in planned_runs]
    if unexpected:
        raise RuntimeError("unexpected run files: " + ", ".join(unexpected))


def _write_scene_card(source: Path, destination: Path) -> None:
    text = source.read_text(encoding="utf-8")
    raw_front, _body = split_raw_front_matter(text)
    lines = []
    for line in raw_front.replace("\r\n", "\n").replace("\r", "\n").split("\n"):
        if line.startswith("word_count:"):
            continue
        lines.append(line)
    body = "\n".join(lines).strip() + "\n"
    destination.write_text(body, encoding="utf-8")
    meta, _ = split_front_matter(text)
    if not isinstance(meta, dict) or meta.get("type") != "scene":
        raise RuntimeError(f"{source} is not a scene")


def _write_prose(source: Path, destination: Path) -> None:
    _meta, body = split_front_matter(source.read_text(encoding="utf-8"))
    destination.write_text(normalize_prose(body) + "\n", encoding="utf-8")


def _verify_staged(root: Path, plan: list[dict[str, str]]) -> None:
    for item in plan:
        destination = root / item["destination"]
        if not destination.is_file():
            raise RuntimeError(f"missing staged file {item['destination']}")
        if item["action"] == "move" and _sha(root / item["source"]) != _sha(destination):
            raise RuntimeError(f"staged move drifted: {item['destination']}")
        if item["action"] == "split-prose":
            _meta, body = split_front_matter((root / item["source"]).read_text(encoding="utf-8"))
            if normalize_prose(destination.read_text(encoding="utf-8")) != normalize_prose(body):
                raise RuntimeError(f"staged prose drifted: {item['destination']}")
        if item["action"] == "split-card":
            meta, _body = split_front_matter((root / item["source"]).read_text(encoding="utf-8"))
            loaded = __import__("yaml").safe_load(destination.read_text(encoding="utf-8"))
            if not isinstance(meta, dict) or not isinstance(loaded, dict):
                raise RuntimeError(f"staged card is not a mapping: {item['destination']}")
            expected = dict(meta)
            expected.pop("word_count", None)
            if loaded != expected:
                raise RuntimeError(f"staged card drifted: {item['destination']}")


def _remove_obsolete(book: Path) -> list[str]:
    removed: list[str] = []
    gitkeep = book / "scenes" / ".gitkeep"
    if gitkeep.exists():
        gitkeep.unlink()
        removed.append(gitkeep.relative_to(book.parents[2]).as_posix())
    for name in OBSOLETE_DIRS:
        folder = book / name
        if not folder.exists():
            continue
        leftovers = [path for path in folder.rglob("*") if path.is_file() and path.name != ".gitkeep"]
        if leftovers:
            raise RuntimeError(f"{name} still has live files: " + ", ".join(path.name for path in leftovers))
        shutil.rmtree(folder)
        removed.append(folder.relative_to(book.parents[2]).as_posix())
    return removed


def _run_number(name: str) -> int | None:
    prefix = name.split("-", 1)[0]
    return int(prefix) if prefix.isdigit() else None


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()
