"""Compact content format, so new exercises are quick to add.

A question is "Question ? | right answer | wrong | wrong" (the right one is always written first;
positions are shuffled in a stable way). Grammar adds nothing else; reading and listening may add
" || proof from the text" shown after correction.
"""
import hashlib

from .helpers import grammar, speaking, text_item, writing


def Q(line: str, why_fr: str = "", why_en: str = "") -> dict:
    main, _, proof = line.partition("||")
    text, *options = [p.strip() for p in main.split("|")]
    right = options[0]
    options.sort(key=lambda o: hashlib.sha256(f"{text}{o}".encode()).hexdigest())
    proof = proof.strip()
    return {"q": text, "options": options, "answer": options.index(right),
            "why": {"fr": why_fr or proof, "en": why_en or proof}}


def texts(prefix: str, start: int, rows: list) -> list:
    """rows: (title, text, [question lines])"""
    return [text_item(f"{prefix}{start + i}", title, body, [Q(x) for x in qs]) for i, (title, body, qs) in enumerate(rows)]


def grammars(prefix: str, start: int, rows: list) -> list:
    """rows: (title_fr, title_en, explain_fr, explain_en, "ex / ex", [question lines])"""
    return [grammar(f"{prefix}{start + i}", fr, en, xf, xe, ex.split(" / "), [Q(x, xf, xe) for x in qs])
            for i, (fr, en, xf, xe, ex, qs) in enumerate(rows)]


def writings(prefix: str, start: int, min_words: int, rows: list) -> list:
    """rows: (title, task, "point; point; point", model answer)"""
    return [writing(f"{prefix}{start + i}", t, task, pts.split("; "), min_words, model)
            for i, (t, task, pts, model) in enumerate(rows)]


def speakings(prefix: str, start: int, rows: list) -> list:
    """rows: (title, task, "phrase / phrase")"""
    return [speaking(f"{prefix}{start + i}", t, task, ph.split(" / ")) for i, (t, task, ph) in enumerate(rows)]


def mock(prefix: str, hoeren: list, lesen: list, schreib: tuple, sprech: tuple, min_words: int) -> dict:
    return {"hoeren": texts(f"{prefix}h", 1, hoeren), "lesen": texts(f"{prefix}l", 1, lesen),
            "schreiben": writings(f"{prefix}s", 1, min_words, [schreib])[0],
            "sprechen": speakings(f"{prefix}p", 1, [sprech])[0]}
