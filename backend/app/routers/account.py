from datetime import date, timedelta

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Request
from pydantic import BaseModel, Field, field_validator
from sqlalchemy import delete, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from ..config import APP_URL
from ..content import ORDER
from ..db import Attempt, Card, User, get_db, now
from ..mail import send_reset
from ..security import (create_reset_token, create_token, current_user, hash_password, rate_limit,
                        read_reset_token, verify_password)

router = APIRouter()
EMAIL = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"


class Register(BaseModel):
    name: str = Field(min_length=1, max_length=80)
    email: str = Field(pattern=EMAIL, max_length=254)
    password: str = Field(min_length=8, max_length=128)

    @field_validator("name")
    @classmethod
    def not_blank(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("Name is required")
        return v.strip()


class Login(BaseModel):
    email: str = Field(max_length=254)
    password: str = Field(max_length=128)


class Goal(BaseModel):
    target_level: str = Field(pattern=r"^(A1|A2|B1\.1)$")
    exam_date: date | None = None
    weekly_exercises: int = Field(ge=1, le=100)


def profile(u: User) -> dict:
    return {"name": u.name, "email": u.email, "level": u.level, "goal": u.goal or None}


@router.post("/auth/register", status_code=201)
def register(body: Register, request: Request, db: Session = Depends(get_db)):
    rate_limit(f"reg:{request.client.host}", 10)
    user = User(name=body.name, email=body.email.strip().lower(), password_hash=hash_password(body.password))
    db.add(user)
    try:
        db.commit()
    except IntegrityError:
        raise HTTPException(409, "Email already registered")
    return {"token": create_token(user), "user": profile(user)}


@router.post("/auth/login")
def login(body: Login, request: Request, db: Session = Depends(get_db)):
    email = body.email.strip().lower()
    rate_limit(f"login:{email}", 8)
    user = db.scalar(select(User).where(User.email == email))
    if not user or not verify_password(body.password, user.password_hash):
        raise HTTPException(401, "Wrong email or password")
    return {"token": create_token(user), "user": profile(user)}


class Forgot(BaseModel):
    email: str = Field(pattern=EMAIL, max_length=254)


class Reset(BaseModel):
    token: str = Field(max_length=1000)
    password: str = Field(min_length=8, max_length=128)


@router.post("/auth/forgot", status_code=202)
def forgot(body: Forgot, request: Request, tasks: BackgroundTasks, db: Session = Depends(get_db)):
    """Same answer whether the address exists or not."""
    email = body.email.strip().lower()
    rate_limit(f"forgot:{request.client.host}", 10, 3600)
    rate_limit(f"forgot:{email}", 3, 3600)
    user = db.scalar(select(User).where(User.email == email))
    if user:
        # Token after "#": it is never sent to the server, so it stays out of access logs.
        tasks.add_task(send_reset, user.email, f"{APP_URL}/reset#{create_reset_token(user)}")
    return {"ok": True}


@router.post("/auth/reset")
def reset(body: Reset, db: Session = Depends(get_db)):
    user = read_reset_token(body.token, db)
    if not user:
        raise HTTPException(400, "Link invalid or expired")
    user.password_hash = hash_password(body.password)
    db.commit()
    return {"token": create_token(user), "user": profile(user)}


@router.get("/me")
def me(user: User = Depends(current_user)):
    return profile(user)


class DeleteAccount(BaseModel):
    password: str = Field(max_length=128)


@router.post("/me/delete", status_code=204)
def delete_account(body: DeleteAccount, user: User = Depends(current_user), db: Session = Depends(get_db)):
    """Removes the account and everything linked to it. The password is asked again."""
    rate_limit(f"delete:{user.id}", 5)
    if not verify_password(body.password, user.password_hash):
        raise HTTPException(403, "Wrong password")
    for model in (Attempt, Card):
        db.execute(delete(model).where(model.user_id == user.id))
    db.execute(delete(User).where(User.id == user.id))
    db.commit()


@router.put("/me/goal")
def set_goal(body: Goal, user: User = Depends(current_user), db: Session = Depends(get_db)):
    user = db.merge(user)
    user.goal = body.model_dump(mode="json")
    db.commit()
    return profile(user)


@router.get("/me/stats")
def stats(user: User = Depends(current_user), db: Session = Depends(get_db)):
    rows = db.scalars(select(Attempt).where(Attempt.user_id == user.id).order_by(Attempt.created_at, Attempt.id)).all()
    avg = lambda xs: round(sum(xs) / len(xs)) if xs else None
    days = sorted({a.created_at.date() for a in rows})
    streak, day = 0, now().date()
    if days and days[-1] == day - timedelta(days=1):
        day = days[-1]
    while day in days:
        streak, day = streak + 1, day - timedelta(days=1)
    monday = now().date() - timedelta(days=now().weekday())
    return {
        "total": len(rows),
        "average": avg([a.percent for a in rows if a.skill != "placement"]),
        "streak": streak,
        "this_week": sum(a.created_at.date() >= monday for a in rows),
        "skills": {s: avg([a.percent for a in rows if a.skill == s]) for s in ("lesen", "hoeren", "schreiben", "sprechen", "grammar")},
        "evolution": [{"date": d.isoformat(), "average": avg([a.percent for a in rows if a.created_at.date() == d and a.skill != "placement"])}
                      for d in days[-30:] if any(a.created_at.date() == d and a.skill != "placement" for a in rows)],
        "history": [{"date": a.created_at.isoformat() + "Z", "level": a.level, "skill": a.skill, "percent": a.percent,
                     "self_assessed": a.self_assessed} for a in reversed(rows[-15:])],
        "levels": ORDER,
    }
