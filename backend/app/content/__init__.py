"""Original practice content written in the style of the telc task types (no official exam material).

To add a level: create a module exposing LEVEL, then register it in LEVELS and ORDER.
"""
from . import a1, a1_more, a2, a2_more, b11
from .placement import PLACEMENT


def _exams(mocks):
    """Each exam merges two sets so listening and reading have 8 questions each."""
    return [{**a, "hoeren": a["hoeren"] + b["hoeren"], "lesen": a["lesen"] + b["lesen"]} for a, b in zip(mocks[::2], mocks[1::2])]


def _build(base, more):
    level = {key: base.LEVEL[key] + getattr(more, key.upper()) for key in ("vocab", "grammar", "lesen", "hoeren", "schreiben", "sprechen")}
    level["mocks"] = _exams([base.LEVEL["mock"], *more.MOCKS])
    return level


LEVELS = {
    "A1": _build(a1, a1_more),
    "A2": _build(a2, a2_more),
    "B1.1": {**{key: getattr(b11, key.upper()) for key in ("vocab", "grammar", "lesen", "hoeren", "schreiben", "sprechen")},
             "mocks": _exams(b11.MOCKS)},
}
ORDER = ["A1", "A2", "B1.1"]
__all__ = ["LEVELS", "ORDER", "PLACEMENT"]
