"""FictionBook structure and span reads. Callers decide what may be stored."""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass
from pathlib import Path
from xml.etree import ElementTree as ET

NS = "{http://www.gribuser.ru/xml/fictionbook/2.0}"
WORD = re.compile(r"\S+")


@dataclass(frozen=True)
class SpanNode:
    kind: str
    title: str
    locator: str
    paragraph_count: int
    word_count: int
    order: int
    book_order: int | None
    children: tuple["SpanNode", ...] = ()


def read_fb2(path: Path) -> ET.Element:
    raw = path.read_bytes()
    encoding = "windows-1252"
    head = raw[:120].decode("ascii", errors="ignore")
    match = re.search(r'encoding="([^"]+)"', head)
    if match:
        encoding = match.group(1)
    text = raw.decode(encoding, errors="replace")
    return ET.fromstring(text)


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def outline_tree(root: ET.Element) -> list[SpanNode]:
    body = next((child for child in root if child.tag == NS + "body"), None)
    if body is None:
        raise ValueError("FictionBook has no body")
    parts: list[SpanNode] = []
    book_order = 0
    part_index = 0
    for index, child in enumerate(_sections(body), start=1):
        part_index += 1
        chapters: list[SpanNode] = []
        epigraph_index = 0
        for section_index, section in enumerate(_sections(child), start=1):
            kind = _kind(section)
            chapter_book_order: int | None = None
            if kind == "chapter":
                book_order += 1
                chapter_book_order = book_order
            else:
                epigraph_index += 1
                kind = "epigraph"
            paragraphs = _paragraphs(section)
            chapters.append(
                SpanNode(
                    kind=kind,
                    title=_title(section) or f"Epigraph {epigraph_index}",
                    locator=f"fb2:body/section[{index}]/section[{section_index}]",
                    paragraph_count=len(paragraphs),
                    word_count=_word_count(paragraphs),
                    order=section_index,
                    book_order=chapter_book_order,
                )
            )
        part_words = sum(chapter.word_count for chapter in chapters)
        parts.append(
            SpanNode(
                kind="part",
                title=_title(child) or f"Part {part_index}",
                locator=f"fb2:body/section[{index}]",
                paragraph_count=sum(chapter.paragraph_count for chapter in chapters),
                word_count=part_words,
                order=part_index,
                book_order=None,
                children=tuple(chapters),
            )
        )
    return parts


def chapter_text(root: ET.Element, locator: str) -> str:
    node = _node_at(root, locator)
    paragraphs = _paragraphs(node)
    blocks = [re.sub(r"\s+", " ", _text(paragraph)).strip() for paragraph in paragraphs]
    return "\n\n".join(block for block in blocks if block)


def _node_at(root: ET.Element, locator: str) -> ET.Element:
    if not locator.startswith("fb2:body"):
        raise ValueError(f"unsupported locator: {locator}")
    body = next(child for child in root if child.tag == NS + "body")
    current: ET.Element = body
    for part in locator.removeprefix("fb2:body").split("/"):
        if not part:
            continue
        match = re.fullmatch(r"section\[(\d+)\]", part)
        if not match:
            raise ValueError(f"unsupported locator step: {part}")
        sections = _sections(current)
        current = sections[int(match.group(1)) - 1]
    return current


def _sections(element: ET.Element) -> list[ET.Element]:
    return [child for child in element if child.tag == NS + "section"]


def _kind(section: ET.Element) -> str:
    title = _title(section)
    if re.match(r"chapter\b", title, flags=re.IGNORECASE):
        return "chapter"
    return "epigraph"


def _title(section: ET.Element) -> str:
    title = section.find(NS + "title")
    if title is None:
        return ""
    parts = [_text(node).strip() for node in title.iter() if _text(node).strip()]
    # iter() includes the title element itself; keep only element texts already gathered.
    cleaned = [part for part in parts if part]
    # The title element's full text repeats its children. Prefer child lines.
    children = [child for child in title if isinstance(child.tag, str)]
    if children:
        lines = [re.sub(r"\s+", " ", _text(child)).strip() for child in children]
        return " / ".join(line for line in lines if line)
    return re.sub(r"\s+", " ", " ".join(cleaned)).strip()


def _paragraphs(section: ET.Element) -> list[ET.Element]:
    found: list[ET.Element] = []

    def walk(element: ET.Element, top: bool) -> None:
        for child in element:
            if child.tag == NS + "section":
                continue
            if child.tag == NS + "title" and top:
                continue
            if child.tag == NS + "p":
                found.append(child)
            walk(child, top=False)

    walk(section, top=True)
    return found


def _text(element: ET.Element) -> str:
    return "".join(element.itertext())


def _word_count(paragraphs: list[ET.Element]) -> int:
    return sum(len(WORD.findall(_text(paragraph))) for paragraph in paragraphs)
