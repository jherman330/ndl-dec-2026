"""Classify fictional knowledge status without inventing answers.

The classifier distinguishes established withheld truths, unresolved questions,
proposed future developments, and genuine contradictions. It does not hardcode
scene-specific answers.
"""

from __future__ import annotations

import re

from ndl.temporal import _needle_matches, future_needles

OPEN_MARKERS = (
    "is open",
    "stays open",
    "remain open",
    "remains open",
    "not locked",
    "not established",
    "not confirmed",
    "unknown",
)
GENERIC_CLAIM_WORDS = {
    "future",
    "world",
    "being",
    "planet",
    "attention",
    "reason",
    "specific",
    "becomes",
    "caught",
}
WORD = re.compile(r"[A-Za-z][A-Za-z'-]{2,}")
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
}


def classify_scene_knowledge(scene: dict, inventory: dict) -> dict:
    sentences = _inventory_sentences(inventory)
    for beat in (inventory.get("assignment") or {}).get("beats") or []:
        action = beat.get("action") if isinstance(beat, dict) else None
        if isinstance(action, str) and action.strip():
            sentences.append(action.strip())
    classifications = []
    unresolved = []
    contradictions = []
    withheld_truths = []
    mismatches = []

    for item in scene.get("reader_withhold") or []:
        if not isinstance(item, str) or not item.strip():
            continue
        classified = classify_claim(item, sentences)
        classifications.append(classified)
        status = classified["status"]
        if status == "withheld_truth":
            withheld_truths.append(item)
        elif status == "unresolved_question":
            unresolved.append(item)
            mismatches.append(
                {
                    "claim": item,
                    "recorded_as": "reader_withhold",
                    "classified_as": "unresolved_question",
                    "reason": classified["reason"],
                }
            )
        elif status == "contradiction":
            contradictions.append(classified["reason"])
            mismatches.append(
                {
                    "claim": item,
                    "recorded_as": "reader_withhold",
                    "classified_as": "contradiction",
                    "reason": classified["reason"],
                }
            )

    for section in inventory.get("sections") or []:
        if section.get("kind") != "question":
            continue
        text = section.get("title") or ""
        truth = section.get("world_truth")
        if truth:
            withheld_truths.append(str(truth))
        elif text:
            unresolved.append(str(text))

    future = []
    for section in inventory.get("sections") or []:
        if section.get("kind") == "spine" and section.get("temporal") == "book-direction":
            future.append(section.get("text"))

    return {
        "claims": classifications,
        "withheld_truths": _unique(withheld_truths),
        "unresolved_questions": _unique(unresolved),
        "contradictions": _unique(contradictions),
        "proposed_future_developments": [item for item in future if item],
        "classification_mismatches": mismatches,
    }


def classify_claim(claim: str, sentences: list[str]) -> dict:
    related = [sentence for sentence in sentences if _related(claim, sentence)]
    open_related = [sentence for sentence in related if _is_open(sentence)]
    asserted = [sentence for sentence in related if not _is_open(sentence)]
    exact = any(_normalize(claim) == _normalize(sentence) or _normalize(claim) in _normalize(sentence) for sentence in sentences)
    asks_for_cause = _asks_for_cause(claim)
    cause_stated = any(_states_cause(sentence) and _related(claim, sentence) for sentence in asserted)

    if _claim_states_open(claim):
        return {
            "claim": claim,
            "status": "unresolved_question",
            "reason": "The claim itself records that the matter is not established.",
            "sources": related[:4],
        }

    if asks_for_cause and not cause_stated and not exact:
        return {
            "claim": claim,
            "status": "unresolved_question",
            "reason": "The claim asks for a cause or reason, and no established source states that answer.",
            "sources": related[:4],
        }

    if open_related and (asserted or exact or _asserts_certainty(claim)):
        return {
            "claim": claim,
            "status": "contradiction",
            "reason": (
                f"{claim} Recorded sources both support related language and leave a material part of the claim open. "
                + " ".join(open_related[:2])
            ),
            "sources": related[:4],
        }
    if exact or (asserted and not open_related and _supported(claim, asserted + sentences)):
        return {
            "claim": claim,
            "status": "withheld_truth",
            "reason": "Established sources support this claim as fictional knowledge.",
            "sources": (asserted or related)[:4],
        }
    if open_related and not asserted:
        return {
            "claim": claim,
            "status": "unresolved_question",
            "reason": "Related sources leave this matter open, and no established answer is recorded.",
            "sources": open_related[:4],
        }
    return {
        "claim": claim,
        "status": "unresolved_question",
        "reason": "No established source states this as fictional truth. The answer is not invented.",
        "sources": related[:4],
    }


def _inventory_sentences(inventory: dict) -> list[str]:
    sentences: list[str] = []
    fact_sources = {
        section.get("source_id")
        for section in inventory.get("sections") or []
        if section.get("kind") == "character-fact"
    }
    for section in inventory.get("sections") or []:
        if section.get("temporal") == "future":
            continue
        if section.get("kind") == "character" and section.get("source_id") in fact_sources:
            continue
        text = str(section.get("text") or "")
        for part in re.split(r"(?<=[.!?])\s+|\n+", text):
            cleaned = part.strip(" -")
            if cleaned:
                sentences.append(cleaned)
    needles = future_needles(inventory.get("sections") or [])
    return [
        sentence
        for sentence in sentences
        if not any(_needle_matches(needle, sentence.lower()) for needle in needles)
    ]


def _related(claim: str, sentence: str) -> bool:
    claim_words = _content_words(claim)
    sentence_words = _content_words(sentence)
    if not claim_words:
        return False
    overlap = claim_words & sentence_words
    if len(overlap) >= 2:
        return True
    distinctive = {
        word
        for word in claim_words
        if word not in GENERIC_CLAIM_WORDS and (len(word) >= 6 or word in {"sun", "god"})
    }
    return bool(distinctive & sentence_words)


def _supported(claim: str, sentences: list[str]) -> bool:
    claim_words = _content_words(claim)
    if not claim_words:
        return False
    asserted = [sentence for sentence in sentences if not _is_open(sentence)]
    collective = set()
    for sentence in asserted:
        overlap = claim_words & _content_words(sentence)
        collective |= overlap
        if len(overlap) >= 2:
            return True
        distinctive = {
            word
            for word in overlap
            if word not in GENERIC_CLAIM_WORDS and (len(word) >= 7 or word in {"sun"})
        }
        if distinctive and (claim_words - GENERIC_CLAIM_WORDS) <= (overlap | GENERIC_CLAIM_WORDS | {"rock", "flame", "fire"}):
            return True
    needed = {word for word in claim_words if word not in GENERIC_CLAIM_WORDS}
    return bool(needed) and needed <= collective


def _claim_states_open(claim: str) -> bool:
    lowered = claim.lower()
    return any(
        marker in lowered
        for marker in ("not established", "is open", "stays open", "remains open", "not locked", "unknown")
    )


def _asks_for_cause(claim: str) -> bool:
    lowered = claim.lower()
    return any(marker in lowered for marker in ("reason", "motive", "why "))


def _states_cause(sentence: str) -> bool:
    lowered = sentence.lower()
    return any(marker in lowered for marker in ("reason", "because", "motive", "why "))


def _asserts_certainty(claim: str) -> bool:
    lowered = claim.lower()
    return " is " in f" {lowered} " or lowered.startswith("the ")


def _is_open(sentence: str) -> bool:
    lowered = sentence.lower()
    return any(marker in lowered for marker in OPEN_MARKERS)


def _content_words(text: str) -> set[str]:
    return {
        match.group(0).lower()
        for match in WORD.finditer(text)
        if match.group(0).lower() not in STOPWORDS and (len(match.group(0)) >= 4 or match.group(0).lower() in {"sun", "god"})
    }


def _normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip().lower().rstrip(".")


def _unique(items: list[str]) -> list[str]:
    seen: set[str] = set()
    found: list[str] = []
    for item in items:
        if item not in seen:
            seen.add(item)
            found.append(item)
    return found
