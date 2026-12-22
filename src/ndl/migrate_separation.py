"""Deterministic migration to the separated scene, beat, and spine contracts."""

from __future__ import annotations

from pathlib import Path

import yaml

from ndl.repo import repo_root, split_front_matter

SCENE_DROP = {
    "description",
    "narrative_intent",
    "scene_objective",
    "reader_knowledge",
    "reader_inference",
    "reader_questions",
    "reader_emotion",
    "reader_emotion_entering",
    "reader_emotion_leaving",
    "reader_emotion_transition",
}
BEAT_DROP = {"function", "reader_change", "tension_change"}
OBSERVED_KEYS = (
    "reader_emotion",
    "reader_emotion_entering",
    "reader_emotion_leaving",
    "reader_emotion_transition",
)


def migrate_repo(root: Path | None = None) -> dict[str, int]:
    root = root or repo_root()
    counts = {"scenes": 0, "beats": 0, "spines": 0}
    for path in _live_paths(root, {".md"}):
        if _migrate_scene(path):
            counts["scenes"] += 1
    for path in _live_paths(root, {".yaml", ".yml"}):
        loaded = yaml.safe_load(path.read_text(encoding="utf-8"))
        if not isinstance(loaded, dict):
            continue
        if loaded.get("type") == "beats" and _migrate_beats(path, loaded):
            counts["beats"] += 1
        if loaded.get("type") == "spine" and _migrate_spine(path, loaded):
            counts["spines"] += 1
    return counts


def _in_scene_centric_tree(path: Path) -> bool:
    for parent in path.parents:
        if (parent / "scene.yaml").is_file():
            return True
    return False


def _live_paths(root: Path, suffixes: set[str]) -> list[Path]:
    found: list[Path] = []
    for name in ("references", "domain"):
        base = root / name
        if not base.exists():
            continue
        for path in base.rglob("*"):
            if path.suffix.lower() in suffixes and path.is_file() and "archive" not in path.parts:
                if _in_scene_centric_tree(path):
                    continue
                found.append(path)
    return sorted(found)


def _migrate_scene(path: Path) -> bool:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return False
    meta, body = split_front_matter(text)
    if not isinstance(meta, dict) or meta.get("type") != "scene":
        return False
    if "literary_intent" in meta and "narrative_intent" not in meta and "description" not in meta:
        return False
    updated = _scene_meta(meta)
    path.write_text(_dump_markdown(updated, body), encoding="utf-8")
    return True


def _scene_meta(meta: dict) -> dict:
    updated: dict = {}
    for key, value in meta.items():
        if key in SCENE_DROP:
            continue
        updated[key] = value
    if "summary" not in updated and isinstance(meta.get("description"), str):
        updated["summary"] = meta["description"]
    if "literary_intent" not in updated and isinstance(meta.get("narrative_intent"), str):
        updated["literary_intent"] = meta["narrative_intent"]
    learning = _unique(
        list(meta.get("reader_learning") or [])
        + list(meta.get("reader_knowledge") or [])
        + list(meta.get("reader_inference") or [])
    )
    if learning:
        updated["reader_learning"] = learning
    wonder = meta.get("reader_wonder") or meta.get("reader_questions")
    if wonder:
        updated["reader_wonder"] = wonder
    observed = dict(meta.get("observed") or {})
    for key in OBSERVED_KEYS:
        if key in meta and key not in observed:
            observed[key] = meta[key]
    if observed:
        updated["observed"] = observed
    return updated


def _migrate_beats(path: Path, loaded: dict) -> bool:
    changed = False
    beats = loaded.get("beats")
    if not isinstance(beats, list):
        return False
    for beat in beats:
        if not isinstance(beat, dict):
            continue
        for key in BEAT_DROP:
            if key in beat:
                del beat[key]
                changed = True
        if "action" not in beat or not str(beat.get("action") or "").strip():
            beat["action"] = "The event is recorded in the archived beat file."
            changed = True
    if not changed:
        return False
    path.write_text(yaml.safe_dump(loaded, sort_keys=False, allow_unicode=True, width=10000), encoding="utf-8")
    return True


def _migrate_spine(path: Path, loaded: dict) -> bool:
    changed = False
    for point in loaded.get("points") or []:
        if not isinstance(point, dict):
            continue
        for key in ("narrative_intent", "reader_knowledge", "reader_questions"):
            if key in point:
                del point[key]
                changed = True
    if not changed:
        return False
    path.write_text(yaml.safe_dump(loaded, sort_keys=False, allow_unicode=True, width=10000), encoding="utf-8")
    return True


def _unique(items: list) -> list[str]:
    seen: set[str] = set()
    kept: list[str] = []
    for item in items:
        if not isinstance(item, str):
            continue
        text = item.strip()
        if not text or text in seen:
            continue
        seen.add(text)
        kept.append(text)
    return kept


def _dump_markdown(meta: dict, body: str) -> str:
    dumped = yaml.safe_dump(meta, sort_keys=False, allow_unicode=True, width=10000).rstrip()
    body = body if body.startswith("\n") else "\n" + body
    if not body.endswith("\n"):
        body += "\n"
    return f"---\n{dumped}\n---{body}"


if __name__ == "__main__":
    print(migrate_repo())
