"""Flashcards with Leitner-style spaced repetition."""
from datetime import timedelta

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from ..content import LEVELS, ORDER
from ..db import Card, User, get_db, now
from ..security import current_user

router = APIRouter()
INTERVALS = {1: 0, 2: 1, 3: 3, 4: 7, 5: 21}  # box -> days before the next review


class Review(BaseModel):
    de: str = Field(max_length=80)
    known: bool


class NewCard(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)  # refuse les mots vides
    de: str = Field(min_length=1, max_length=80)
    meaning: str = Field(min_length=1, max_length=160)


def catalogue(user: User) -> dict[str, dict]:
    return {w["de"]: w for lv in ORDER[: ORDER.index(user.level) + 1] for w in LEVELS[lv]["vocab"]}


@router.get("/cards")
def deck(user: User = Depends(current_user), db: Session = Depends(get_db)):
    words = catalogue(user)
    saved = {c.de: c for c in db.scalars(select(Card).where(Card.user_id == user.id))}
    for c in saved.values():
        if c.custom_meaning:
            words[c.de] = {"de": c.de, "fr": c.custom_meaning, "en": c.custom_meaning}
    due = [{**w, "box": saved[k].box if k in saved else 1} for k, w in words.items()
           if k not in saved or saved[k].due <= now()]
    return {"due": due[:30], "total": len(words), "mastered": sum(c.box >= 4 for c in saved.values())}


@router.post("/cards/review")
def review(body: Review, user: User = Depends(current_user), db: Session = Depends(get_db)):
    card = db.scalar(select(Card).where(Card.user_id == user.id, Card.de == body.de))
    if not card:
        if body.de not in catalogue(user):
            raise HTTPException(404, "Unknown card")
        card = Card(user_id=user.id, de=body.de, box=1)
        db.add(card)
    card.box = min(card.box + 1, 5) if body.known else 1
    card.due = now() + timedelta(days=INTERVALS[card.box])
    db.commit()
    return {"box": card.box, "due": card.due.isoformat() + "Z"}


@router.post("/cards", status_code=201)
def add(body: NewCard, user: User = Depends(current_user), db: Session = Depends(get_db)):
    de = body.de.strip()
    if db.scalar(select(Card).where(Card.user_id == user.id, Card.de == de)) or de in catalogue(user):
        raise HTTPException(409, "This word is already in your cards")
    if db.scalar(select(func.count()).select_from(Card).where(Card.user_id == user.id)) >= 1000:
        raise HTTPException(422, "Card limit reached")
    db.add(Card(user_id=user.id, de=de, custom_meaning=body.meaning.strip()))
    db.commit()
    return {"de": de}
