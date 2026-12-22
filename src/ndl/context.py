"""Gather relevant fictional context for a novelist prompt.

Selection is deterministic and lexical. It is not a semantic relevance engine.
The gatherer reports that limitation instead of pretending otherwise.
"""

from __future__ import annotations

import re
from pathlib import Path

from ndl.repo import load_document, posix_rel, split_front_matter
from ndl.resolve import is_archive, is_scene_directory, read_scene, resolve, resolve_optional

WORD = re.compile(r"[A-Za-z][A-Za-z'-]{2,}")
HEADING = re.compile(r"^(#{1,6})\s+(.*)$")
SKIP_HEADINGS = {
    "clear up",
    "already decided, listed so the raw notes can be closed",
    "needs resolve",
    "needs more attention",
    "held because a standing lock collides",
}
WEAK_TERMS = {
    "domain",
    "questions",
    "introduced",
    "question",
    "future",
    "become",
    "becomes",
    "specific",
    "reason",
    "power",
    "exist",
    "beings",
    "god",
    "gods",
    "open",
    "opening",
}
GENERIC_RETRIEVAL_TERMS = {
    "existence",
    "passage",
    "attention",
    "continues",
    "journey",
    "creation",
    "creates",
    "created",
    "creating",
    "develop",
    "beside",
    "curious",
}
GENERIC_NAMES = {
    "open",
    "overview",
    "the world",
    "world",
    "clear up",
}
STOPWORDS = {
    "the",
    "and",
    "for",
    "that",
    "with",
    "from",
    "this",
    "then",
    "than",
    "into",
    "onto",
    "over",
    "after",
    "before",
    "about",
    "their",
    "them",
    "they",
    "his",
    "her",
    "him",
    "she",
    "who",
    "what",
    "when",
    "where",
    "which",
    "while",
    "without",
    "through",
    "across",
    "there",
    "here",
    "have",
    "has",
    "had",
    "been",
    "being",
    "are",
    "was",
    "were",
    "will",
    "would",
    "could",
    "should",
    "may",
    "might",
    "must",
    "can",
    "not",
    "nor",
    "but",
    "yet",
    "its",
    "it's",
    "a",
    "an",
    "of",
    "to",
    "in",
    "on",
    "at",
    "by",
    "as",
    "or",
    "if",
    "so",
    "do",
    "does",
    "did",
    "done",
    "scene",
    "reader",
    "page",
    "story",
    "book",
    "life",
    "world",
    "something",
    "between",
    "being",
    "other",
    "more",
    "most",
    "some",
    "such",
    "only",
    "also",
    "just",
    "very",
    "much",
    "many",
    "each",
    "both",
    "same",
    "than",
    "then",
    "them",
    "they",
    "their",
    "there",
    "these",
    "those",
    "what",
    "when",
    "where",
    "which",
    "while",
    "with",
    "from",
    "into",
    "onto",
    "over",
    "after",
    "before",
    "about",
    "through",
    "across",
    "without",
    "because",
    "should",
    "would",
    "could",
    "might",
    "must",
    "shall",
}
BIO_ALWAYS_SECTIONS = ("identity", "place", "appearance")


def gather_fictional_context(
    scene_id: str,
    scene: dict,
    beats: list[dict],
    *,
    root: Path,
) -> dict:
    world = _world_name(scene_id)
    result = {
        "entries": [],
        "conflicts": [],
        "limitations": [
            "Context selection is deterministic and lexical. Existing artifacts do not record a complete relevance map, so this gatherer cannot prove semantic relevance.",
            "Historical raw discussion is excluded from novelist context.",
        ],
        "sources": [],
        "excluded": [
            "raw/: historical discussion is not current fictional knowledge",
            "evaluations: evaluator instructions are not authoring context",
            "observed heatmaps: observed scores are not intended direction",
        ],
    }
    if not world:
        result["limitations"].append("This scene is not under domain/<world>/, so original-fiction world files were not gathered.")
        return result

    query = _scene_query(scene, beats)
    terms = _query_terms(query)
    terms.discard(world.lower())
    world_title = _world_title(root, world)
    if world_title:
        terms.discard(world_title.lower())
    names = _named_entities(root, world)
    names = {
        name
        for name in names
        if name.lower() != world.lower() and (not world_title or name.lower() != world_title.lower())
    }
    matched_names = sorted(name for name in names if _contains_term(query, name))
    place_names = _world_place_names(root, world)
    matched_places = sorted(name for name in matched_names if name.lower() in {place.lower() for place in place_names})
    result["matched_names"] = matched_names
    result["matched_places"] = matched_places
    result["query_terms"] = sorted(terms)

    _add_world_identity(result, root, world, terms)
    _add_named_bios(result, root, world, matched_names, terms)
    _add_article_passages(result, root, world, matched_places, terms)
    _add_preceding_events(result, root, scene_id)
    _add_spine_points(result, root, scene, query)
    _add_questions(result, root, scene_id, scene)
    _note_missing_layers(result, root, world)
    _detect_conflicts(result, scene, query)
    return result


def render_context_entries(entries: list[dict]) -> str:
    if not entries:
        return "No additional established fictional context was selected for this scene."
    blocks: list[str] = []
    current_kind = None
    for entry in entries:
        kind = entry.get("kind") or "context"
        text = _drop_empty_headings(str(entry.get("text") or "").strip())
        if not text:
            continue
        if kind != current_kind:
            blocks.append(_kind_heading(kind))
            current_kind = kind
        blocks.append(text)
    return "\n\n".join(blocks).strip()


def _kind_heading(kind: str) -> str:
    labels = {
        "world": "World",
        "character": "Characters",
        "location": "Places",
        "magic": "Magic and capabilities",
        "history": "History and cosmology",
        "preceding": "Preceding narrative events",
        "spine": "Book direction",
        "question": "Author answers to reader questions",
        "relationship": "Relationships",
        "worldstate": "Current worldstate",
        "continuity": "Continuity",
        "condition": "Current conditions",
        "conflict": "Unresolved distinctions",
    }
    return labels.get(kind, kind.replace("_", " ").title())


def _world_name(scene_id: str) -> str | None:
    parts = scene_id.split("/")
    if len(parts) >= 2 and parts[0] == "domain":
        return parts[1]
    return None


def _world_title(root: Path, world: str) -> str | None:
    path = root / "domain" / world / "world" / "world.md"
    if not path.is_file():
        return None
    try:
        loaded = load_document(path)
    except (OSError, ValueError):
        return None
    if isinstance(loaded, dict) and isinstance(loaded.get("title"), str):
        return loaded["title"]
    return None


def _scene_query(scene: dict, beats: list[dict]) -> str:
    parts: list[str] = []
    for key in (
        "summary",
        "pov",
        "reader_learning",
        "reader_withhold",
        "withhold",
        "author_requirements",
    ):
        value = scene.get(key)
        parts.extend(_flatten_text(value))
    for beat in beats:
        parts.extend(_flatten_text(beat.get("action")))
        parts.extend(_flatten_text(beat.get("participants")))
        parts.extend(_flatten_text(beat.get("information")))
    return "\n".join(part for part in parts if part)


def _flatten_text(value: object) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        found: list[str] = []
        for item in value.values():
            found.extend(_flatten_text(item))
        return found
    if isinstance(value, list):
        found = []
        for item in value:
            found.extend(_flatten_text(item))
        return found
    return []


def _query_terms(query: str) -> set[str]:
    terms = set()
    for match in WORD.finditer(query):
        token = match.group(0).lower()
        if (
            token not in STOPWORDS
            and token not in WEAK_TERMS
            and token not in GENERIC_RETRIEVAL_TERMS
            and (len(token) >= 5 or token in {"sun"})
        ):
            terms.add(token)
    return terms


def _contains_term(text: str, term: str) -> bool:
    return re.search(rf"\b{re.escape(term)}\b", text, flags=re.IGNORECASE) is not None


def _named_entities(root: Path, world: str) -> set[str]:
    names: set[str] = set()
    bios = root / "domain" / world / "world" / "bios"
    if bios.exists():
        for path in bios.rglob("*"):
            if path.suffix.lower() not in {".md", ".yaml", ".yml"} or not path.is_file() or is_archive(path):
                continue
            try:
                loaded = load_document(path)
            except (OSError, ValueError):
                continue
            if isinstance(loaded, dict) and isinstance(loaded.get("name"), str):
                names.add(loaded["name"])
    names.update(_world_place_names(root, world))
    return {name for name in names if name and len(name) >= 3 and name.lower() not in GENERIC_NAMES}


def _world_place_names(root: Path, world: str) -> set[str]:
    geography = root / "domain" / world / "world" / "geography.md"
    if not geography.is_file():
        return set()
    return _place_names(geography.read_text(encoding="utf-8"))


def _place_names(text: str) -> set[str]:
    names: set[str] = set()
    body = _markdown_body(text)
    for line in body.splitlines():
        heading = HEADING.match(line)
        if heading:
            title = re.sub(r"^\d+\.\s*", "", heading.group(2)).strip()
            if (
                title
                and title.lower() not in SKIP_HEADINGS
                and title.lower() not in GENERIC_NAMES
                and title[0].isupper()
            ):
                names.add(title)
        if "|" in line:
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            for cell in cells:
                if cell and cell[0].isupper() and " " not in cell[:1] and not set(cell) <= {"-", ":"}:
                    if re.fullmatch(r"[A-Z][A-Za-z' -]{2,}", cell):
                        names.add(cell)
    return names


def _add_world_identity(result: dict, root: Path, world: str, terms: set[str]) -> None:
    path = root / "domain" / world / "world" / "world.md"
    if not path.is_file():
        result["limitations"].append(f"No world identity file was found for {world}.")
        return
    body = _markdown_body(path.read_text(encoding="utf-8"))
    sections = _sections(body)
    chosen = []
    for title, text in sections:
        key = title.lower()
        if key.startswith("1. world identity") or key.startswith("2. tone"):
            chosen.append(text.strip())
        elif key.startswith("3. cosmology"):
            selected = _select_paragraphs(text, terms, set())
            if selected:
                chosen.append(selected)
            else:
                result["limitations"].append(
                    "Cosmology passages were not selected because they shared no distinctive terms with the scene materials."
                )
    if not chosen:
        result["limitations"].append("World identity sections were not found in the world file.")
        return
    _record(
        result,
        kind="world",
        source=posix_rel(path, root),
        reason="Every original-fiction scene receives the world's identity and tone. Cosmology passages are included when they share terms with the scene materials.",
        text=_clean_prose("\n\n".join(chosen)),
    )


def _add_named_bios(result: dict, root: Path, world: str, matched_names: list[str], terms: set[str]) -> None:
    bios = root / "domain" / world / "world" / "bios"
    if not bios.exists():
        result["limitations"].append("No biography directory was found.")
        return
    matched_lower = {name.lower() for name in matched_names}
    found = False
    for path in sorted(bios.rglob("*")):
        if path.suffix.lower() not in {".md", ".yaml", ".yml"} or not path.is_file() or is_archive(path):
            continue
        try:
            loaded = load_document(path)
        except (OSError, ValueError):
            continue
        if not isinstance(loaded, dict) or not isinstance(loaded.get("name"), str):
            continue
        name = loaded["name"]
        if name.lower() not in matched_lower:
            continue
        found = True
        body = _markdown_body(path.read_text(encoding="utf-8")) if path.suffix.lower() == ".md" else ""
        text = _bio_excerpt(body, terms, name) if body else name
        _record(
            result,
            kind="character",
            source=posix_rel(path, root),
            reason=f"The scene materials name {name}.",
            text=_clean_prose(text),
        )
    if found:
        result["limitations"].append(
            "Matched biographies contribute identity and place only. Full-book biography sections can contain later events, and no worldstate file marks which of those events have already happened."
        )
    else:
        result["limitations"].append("No biography name matched the scene materials.")


def _bio_excerpt(body: str, terms: set[str], name: str) -> str:
    sections = _sections(body)
    chosen: list[str] = []
    for title, text in sections:
        key = re.sub(r"^\d+\.\s*", "", title).strip().lower()
        if key in SKIP_HEADINGS or title.lower() in SKIP_HEADINGS or key == "opening" or key == name.lower():
            continue
        if any(key.startswith(section) or section in key for section in BIO_ALWAYS_SECTIONS):
            chosen.append(f"{title}\n{text.strip()}".strip())
            continue
    if chosen:
        return "\n\n".join(chosen)
    return body.strip()


def _add_article_passages(result: dict, root: Path, world: str, matched_places: list[str], terms: set[str]) -> None:
    world_dir = root / "domain" / world / "world"
    if not world_dir.exists():
        result["limitations"].append("No world directory was found.")
        return
    place_names = {name.lower() for name in _world_place_names(root, world)}
    place_terms = {name.lower() for name in matched_places}
    search_terms = set(terms) | place_terms
    for path in sorted(world_dir.glob("*.md")):
        if not path.is_file() or is_archive(path):
            continue
        kind = _article_kind(path)
        body = _markdown_body(path.read_text(encoding="utf-8"))
        passages = []
        for title, text in _sections(body):
            key = title.lower()
            place_key = re.sub(r"^\d+\.\s*", "", title).strip().lower()
            if (
                key in SKIP_HEADINGS
                or key.startswith("clear up")
                or key == "opening"
                or "contradiction" in key
                or key.endswith(" from raw")
            ):
                continue
            if place_key in place_names and place_key not in place_terms:
                continue
            if path.name == "world.md" and (
                key.startswith("1. world identity") or key.startswith("2. tone") or key.startswith("3. cosmology")
            ):
                continue
            selected = _select_paragraphs(text, search_terms, place_terms)
            if selected:
                passages.append(f"{title}\n{selected}".strip())
        cleaned = _drop_empty_headings(_clean_prose("\n\n".join(passages)))
        if cleaned:
            _record(
                result,
                kind=kind,
                source=posix_rel(path, root),
                reason="Selected passages share matched place names or distinctive terms with the scene materials.",
                text=cleaned,
            )
        else:
            result["excluded"].append(f"{posix_rel(path, root)}: no lexical match with the scene materials")


def _article_kind(path: Path) -> str:
    stem = path.stem.lower()
    if "magic" in stem:
        return "magic"
    if "geo" in stem:
        return "location"
    if path.name == "world.md":
        return "history"
    return "world"


def _passage_matches(text: str, terms: set[str], names: set[str]) -> bool:
    for name in names:
        if name.lower() in GENERIC_NAMES or name.lower() in WEAK_TERMS:
            continue
        if _contains_term(text, name):
            return True
    hits = [
        term
        for term in terms
        if term not in WEAK_TERMS and term not in GENERIC_RETRIEVAL_TERMS and _contains_term(text, term)
    ]
    return len(hits) >= 2 or any(len(term) >= 6 for term in hits)


def _iter_passages(text: str) -> list[str]:
    passages: list[str] = []
    for paragraph in re.split(r"\n\s*\n", text):
        lines = [line.rstrip() for line in paragraph.splitlines() if line.strip()]
        if lines and all(line.lstrip().startswith(("-", "*")) or line.lstrip().startswith("|") for line in lines):
            passages.extend(line.strip() for line in lines if not set(line.strip()) <= {"|", "-", ":"})
        elif paragraph.strip():
            passages.append(paragraph.strip())
    return passages


def _select_paragraphs(text: str, terms: set[str], names: set[str]) -> str:
    chosen: list[str] = []
    for paragraph in _iter_passages(text):
        cleaned = paragraph.strip()
        if not cleaned or _is_boilerplate(cleaned):
            continue
        if _passage_matches(cleaned, terms, names):
            chosen.append(cleaned)
    return "\n".join(chosen)


def _is_boilerplate(text: str) -> bool:
    lowered = text.lower()
    return (
        lowered.startswith("draft for review")
        or "this file is the source of truth" in lowered
        or "raw talk stays" in lowered
        or "writing instructions live elsewhere" in lowered
    )


def _is_pointer(text: str) -> bool:
    lowered = text.lower()
    return bool(
        re.search(r"`domain/[^`]+`", text)
        and (
            "lives in" in lowered
            or "live in" in lowered
            or "specified in" in lowered
            or "bio is" in lowered
            or "source of truth" in lowered
            or "writing instructions" in lowered
            or "that file owns" in lowered
        )
    ) or "source of truth" in lowered or "that file owns" in lowered or lowered.startswith("high-level only")


def _clean_prose(text: str) -> str:
    lines = []
    for line in text.splitlines():
        if _is_pointer(line):
            sentences = re.split(r"(?<=\.)\s+", line)
            kept = [sentence for sentence in sentences if sentence and not _is_pointer(sentence)]
            if not kept:
                continue
            line = " ".join(kept)
        stripped = re.sub(r"`[^`]+`", "", line).rstrip()
        if re.search(r"\b(live[s]?|listed|locked) in\s*\.?$", stripped, flags=re.IGNORECASE):
            continue
        stripped = re.sub(r"\s+in\s+\.", ".", stripped)
        lines.append(stripped)
    cleaned = "\n".join(lines)
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)
    return cleaned.strip()


def _is_heading_line(line: str) -> bool:
    stripped = line.strip()
    return bool(
        HEADING.match(stripped)
        or re.fullmatch(r"\d+\.\s+\S.*", stripped)
        or stripped in {"Catalog", "Opening"}
    )


def _drop_empty_headings(text: str) -> str:
    lines = text.splitlines()
    kept: list[str] = []
    index = 0
    while index < len(lines):
        line = lines[index]
        if _is_heading_line(line):
            look = index + 1
            body: list[str] = []
            while look < len(lines) and not _is_heading_line(lines[look]):
                if lines[look].strip():
                    body.append(lines[look])
                look += 1
            if body:
                kept.append(line)
                kept.extend(body)
            index = look
            continue
        kept.append(line)
        index += 1
    cleaned = "\n".join(kept)
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)
    return cleaned.strip()


def _add_preceding_events(result: dict, root: Path, scene_id: str) -> None:
    try:
        scene_path = resolve(scene_id, root=root)
    except Exception:
        return
    if scene_path.name != "scene.yaml":
        result["limitations"].append("Preceding-scene discovery currently uses scene directories.")
        return
    scenes_dir = scene_path.parent.parent
    current_slug = scene_path.parent.name
    current_order = _slug_order(current_slug)
    if current_order is None:
        result["limitations"].append("This scene slug has no numeric order, so preceding scenes were not inferred.")
        return
    found = False
    for scene_dir in sorted(scenes_dir.iterdir()):
        if not is_scene_directory(scene_dir):
            continue
        order = _slug_order(scene_dir.name)
        if order is None or order >= current_order:
            continue
        preceding_id = f"{scene_id.rsplit('/', 1)[0]}/{scene_dir.name}"
        try:
            preceding, _path = read_scene(preceding_id, root=root)
        except Exception:
            continue
        beats = []
        beats_id = preceding.get("beats_id")
        if isinstance(beats_id, str):
            beats_path = resolve_optional(beats_id, root=root)
            if beats_path is not None:
                loaded = load_document(beats_path)
                if isinstance(loaded, dict):
                    beats = [beat for beat in loaded.get("beats") or [] if isinstance(beat, dict)]
        lines = [f"Earlier scene: {scene_dir.name}."]
        intent = preceding.get("literary_intent")
        if isinstance(intent, str) and intent.strip():
            lines.append("What that scene was for: " + " ".join(intent.split()))
        for beat in beats:
            action = beat.get("action")
            if isinstance(action, str) and action.strip():
                lines.append(f"- {action.strip()}")
        _record(
            result,
            kind="preceding",
            source=preceding_id,
            reason="A lower scene order is treated as preceding narrative context. Preceding prose is not included.",
            text=_clean_prose("\n".join(lines)),
        )
        found = True
    if not found:
        result["limitations"].append("No preceding scene directory was found.")


def _add_spine_points(result: dict, root: Path, scene: dict, query: str) -> None:
    work = scene.get("work")
    if not isinstance(work, str):
        return
    spine_id = str(Path(work).parent / "spine").replace("\\", "/")
    path = resolve_optional(spine_id, root=root)
    if path is None:
        result["limitations"].append("No spine file was found.")
        return
    loaded = load_document(path)
    if not isinstance(loaded, dict):
        return
    terms = _query_terms(query)
    scored: list[tuple[int, str]] = []
    for point in loaded.get("points") or []:
        if not isinstance(point, dict):
            continue
        blob = " ".join(str(point.get(key) or "") for key in ("title", "statement", "serves"))
        title = str(point.get("title") or f"Point {point.get('order')}")
        title_words = [
            word.lower()
            for word in WORD.findall(title)
            if word.lower() not in STOPWORDS and len(word) >= 4
        ]
        title_hit = bool(title_words) and all(_contains_term(query, word) for word in title_words)
        term_hits = [term for term in terms if _contains_term(blob, term)]
        score = len(term_hits) + (3 if title_hit else 0)
        if score:
            statement = point.get("statement") or ""
            serves = point.get("serves") or ""
            scored.append((score, f"{title}: {statement} {serves}".strip()))
    matched = []
    if scored:
        best = max(score for score, _text in scored)
        matched = [text for score, text in scored if score == best and best >= 2]
    if matched:
        _record(
            result,
            kind="spine",
            source=spine_id,
            reason="Spine points were selected by lexical overlap with the scene materials.",
            text=_clean_prose("\n".join(f"- {item}" for item in matched)),
        )
    else:
        result["excluded"].append(f"{spine_id}: no lexical match with the scene materials")


def _add_questions(result: dict, root: Path, scene_id: str, scene: dict) -> None:
    work = scene.get("work")
    if not isinstance(work, str):
        return
    work_dir = root / Path(work).parent
    folder = work_dir / "questions"
    if not folder.exists():
        result["limitations"].append("No question directory was found.")
        return
    found = False
    for path in sorted(folder.rglob("*")):
        if path.suffix.lower() not in {".md", ".yaml", ".yml"} or not path.is_file() or is_archive(path):
            continue
        try:
            loaded = load_document(path)
        except (OSError, ValueError):
            continue
        if not isinstance(loaded, dict) or loaded.get("type") != "question":
            continue
        events = loaded.get("events") or []
        if not any(isinstance(event, dict) and event.get("scene_id") == scene_id for event in events):
            continue
        text = loaded.get("text") or ""
        truth = loaded.get("world_truth") or ""
        lines = []
        if text:
            lines.append(f"Question: {text}")
        if truth:
            lines.append(f"Author answer: {truth}")
        if lines:
            _record(
                result,
                kind="question",
                source=str(loaded.get("id") or posix_rel(path, root)),
                reason="The question is linked to this scene.",
                text=_clean_prose("\n".join(lines)),
            )
            found = True
    if not found:
        result["limitations"].append("No question file is linked to this scene.")


def _note_missing_layers(result: dict, root: Path, world: str) -> None:
    world_dir = root / "domain" / world / "world"
    relationships = list(world_dir.rglob("*relationship*")) if world_dir.exists() else []
    if not relationships:
        result["limitations"].append("No relationship artifacts were found, so relationship context could not be gathered.")
    worldstate = root / "domain" / world / "worldstate"
    book_worldstate = root / "domain" / world / "book1" / "worldstate"
    if not worldstate.exists() and not book_worldstate.exists():
        result["limitations"].append("No worldstate artifacts were found, so current character and world conditions could not be gathered from worldstate.")
    result["limitations"].append(
        "A name match does not prove that every fact in a matched file belongs in this scene. Later-book facts can still enter when a matched passage contains them."
    )
    result["limitations"].append(
        "Literary intent and reader-wonder wording are not used as retrieval keys. Those fields describe reader experience, not a catalog of relevant world files."
    )
    result["limitations"].append(
        "A common word in scene events can still collide with a world term. Existing artifacts do not record enough structure to prevent that collision automatically."
    )


def _detect_conflicts(result: dict, scene: dict, query: str) -> None:
    context_text = "\n".join(entry["text"] for entry in result["entries"])
    if re.search(r"\bgod\b", query, flags=re.IGNORECASE) and re.search(
        r"whether (it|either) is a god is open|close to a god",
        context_text,
        flags=re.IGNORECASE,
    ):
        conflict = (
            "The scene materials use language of a god. "
            "Established world knowledge says the being is close to a god, and whether it is literally a deity remains open. "
            "That distinction stays unresolved. It does not prohibit depicting observable physical characteristics."
        )
        result["conflicts"].append(conflict)
        _record(
            result,
            kind="conflict",
            source="scene materials + world knowledge",
            reason="Current artifacts use different language for the being's ultimate nature.",
            text=conflict,
        )
    withhold = scene.get("reader_withhold") or []
    if any(isinstance(item, str) and "reason" in item.lower() for item in withhold):
        result["limitations"].append(
            "A withheld reason is recorded, and no established source states that reason. The novelist should not invent a canonical motive to fill the gap."
        )


def _record(result: dict, *, kind: str, source: str, reason: str, text: str) -> None:
    cleaned = text.strip()
    if not cleaned:
        return
    result["entries"].append({"kind": kind, "source": source, "reason": reason, "text": cleaned})
    result["sources"].append({"source": source, "reason": reason, "kind": kind})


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
    skipping = False
    for line in body.splitlines():
        heading = HEADING.match(line)
        if heading:
            if lines and not skipping:
                sections.append((title, "\n".join(lines).strip()))
            title = heading.group(2).strip()
            key = re.sub(r"^\d+\.\s*", "", title).strip().lower()
            skipping = key in SKIP_HEADINGS or title.lower() in SKIP_HEADINGS or key.startswith("clear up")
            lines = []
            continue
        if not skipping:
            lines.append(line)
    if lines and not skipping:
        sections.append((title, "\n".join(lines).strip()))
    return sections


def _slug_order(slug: str) -> int | None:
    match = re.match(r"^(\d+)", slug)
    return int(match.group(1)) if match else None
