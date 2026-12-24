from datetime import datetime, timezone

from sqlalchemy import JSON, ForeignKey, String, UniqueConstraint, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker

from .config import DATABASE_URL

engine = create_engine(DATABASE_URL, pool_pre_ping=True,
                       connect_args={"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {})
SessionLocal = sessionmaker(engine, expire_on_commit=False)


def now() -> datetime:
    return datetime.now(timezone.utc).replace(tzinfo=None)


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(254), unique=True, index=True)
    name: Mapped[str] = mapped_column(String(80))
    password_hash: Mapped[str] = mapped_column(String(200))
    level: Mapped[str] = mapped_column(String(5), default="A1")  # highest unlocked level
    goal: Mapped[dict] = mapped_column(JSON, default=dict)


class Attempt(Base):
    __tablename__ = "attempts"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    level: Mapped[str] = mapped_column(String(5))
    skill: Mapped[str] = mapped_column(String(12))  # lesen, hoeren, schreiben, sprechen, grammar, mock, placement
    item_id: Mapped[str] = mapped_column(String(20))
    percent: Mapped[int]
    self_assessed: Mapped[bool] = mapped_column(default=False)
    created_at: Mapped[datetime] = mapped_column(default=now)


class Card(Base):
    """Review state of a flashcard. custom_meaning is set for the learner's own words."""
    __tablename__ = "cards"
    __table_args__ = (UniqueConstraint("user_id", "de"),)
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    de: Mapped[str] = mapped_column(String(80))
    custom_meaning: Mapped[str | None] = mapped_column(String(160), default=None)
    box: Mapped[int] = mapped_column(default=1)
    due: Mapped[datetime] = mapped_column(default=now)


def get_db():
    with SessionLocal() as session:
        yield session
