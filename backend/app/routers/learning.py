from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from .. import ai
from ..content import LEVELS, ORDER, PLACEMENT
from ..db import Attempt, User, get_db
from ..security import current_user, rate_limit

router = APIRouter()
PASS = 60  # telc A1/A2: 60 % of the maximum
QUIZ_SKILLS = ("lesen", "hoeren", "grammar")
OPEN_SKILLS = ("schreiben", "sprechen")


class Answers(BaseModel):
    answers: list[int] = Field(max_length=50)


class OpenAnswer(BaseModel):
    text: str = Field(default="", max_length=3000)
    self_percent: int | None = Field(default=None, ge=0, le=100)
    lang: str = Field(default="fr", pattern="^(fr|en|tn)$")


class MockSubmit(BaseModel):
    variant: int = Field(default=0, ge=0)
    hoeren: list[int] = Field(max_length=50)
    lesen: list[int] = Field(max_length=50)
    schreiben: OpenAnswer
    sprechen: OpenAnswer


def level_for(level: str, user: User) -> dict:
    if level not in LEVELS:
        raise HTTPException(404, "Unknown level")
    if ORDER.index(level) > ORDER.index(user.level):
        raise HTTPException(403, "Level locked: pass the previous level exam first")
    return LEVELS[level]


def exam_for(data: dict, variant: int) -> dict:
    if not 0 <= variant < len(data["mocks"]):
        raise HTTPException(404, "Unknown exam")
    return data["mocks"][variant]


def public(item: dict) -> dict:
    """Never send answers to the browser before submission."""
    if "questions" not in item:
        return {k: v for k, v in item.items() if k != "model"}
    return {**item, "questions": [{"q": x["q"], "options": x["options"]} for x in item["questions"]]}


def correct(questions: list[dict], answers: list[int]) -> tuple[int, list[dict]]:
    if len(answers) != len(questions):
        raise HTTPException(422, "Answer every question")
    details = [{"correct": a == x["answer"], "answer": x["answer"], "why": x["why"]} for x, a in zip(questions, answers)]
    return round(100 * sum(d["correct"] for d in details) / len(details)), details


def save(db: Session, user: User, level: str, skill: str, item_id: str, percent: int, self_assessed=False):
    db.add(Attempt(user_id=user.id, level=level, skill=skill, item_id=item_id, percent=percent, self_assessed=self_assessed))
    db.commit()


def unlock(db: Session, user: User, level: str) -> None:
    if ORDER.index(level) > ORDER.index(user.level):
        db.merge(user).level = level
        db.commit()


async def assess(level: str, skill: str, task: dict, body: OpenAnswer, user: User) -> tuple[int, str | None, bool]:
    """Returns percent, feedback, self_assessed. Falls back to self-assessment without an LLM."""
    if not body.text.strip():
        return 0, None, False
    if ai.LLM_API_KEY:  # only real AI calls cost quota
        rate_limit(f"ai:{user.id}", 20)
    graded = await ai.grade(level, skill, task, body.text, body.lang)
    if graded:
        return graded["percent"], graded["feedback"], False
    percent = body.self_percent or 0
    words = len(body.text.split())
    if skill == "schreiben" and words < task["min_words"]:
        percent = min(percent, round(100 * words / task["min_words"]))
    return percent, None, True


@router.get("/levels")
def levels(user: User = Depends(current_user)):
    return [{"id": x, "locked": ORDER.index(x) > ORDER.index(user.level)} for x in ORDER]


@router.get("/levels/{level}")
def level_content(level: str, user: User = Depends(current_user)):
    data = level_for(level, user)
    return {"vocab": data["vocab"],
            **{skill: [public(i) for i in data[skill]] for skill in QUIZ_SKILLS + OPEN_SKILLS}}


@router.post("/levels/{level}/{skill}/{item_id}")
async def submit(level: str, skill: str, item_id: str, body: dict, user: User = Depends(current_user), db: Session = Depends(get_db)):
    data = level_for(level, user)
    if skill not in QUIZ_SKILLS + OPEN_SKILLS:
        raise HTTPException(404, "Unknown skill")
    item = next((i for i in data[skill] if i["id"] == item_id), None)
    if not item:
        raise HTTPException(404, "Unknown exercise")
    try:
        parsed = (Answers if skill in QUIZ_SKILLS else OpenAnswer).model_validate(body)
    except ValueError:
        raise HTTPException(422, "Invalid answer")
    if skill in QUIZ_SKILLS:
        percent, details = correct(item["questions"], parsed.answers)
        save(db, user, level, skill, item_id, percent)
        return {"percent": percent, "details": details}
    if not parsed.text.strip():
        raise HTTPException(422, "Write or dictate your answer first")
    percent, feedback, own = await assess(level, skill, item, parsed, user)
    save(db, user, level, skill, item_id, percent, own)
    return {"percent": percent, "feedback": feedback, "self_assessed": own, "model": item.get("model")}


@router.get("/exams/{level}")
def mock(level: str, variant: int = 0, user: User = Depends(current_user)):
    data = level_for(level, user)
    m = exam_for(data, variant)
    return {"hoeren": [public(i) for i in m["hoeren"]], "lesen": [public(i) for i in m["lesen"]],
            "schreiben": public(m["schreiben"]), "sprechen": public(m["sprechen"]), "pass": PASS, "variants": len(data["mocks"])}


@router.post("/exams/{level}")
async def mock_submit(level: str, body: MockSubmit, user: User = Depends(current_user), db: Session = Depends(get_db)):
    m = exam_for(level_for(level, user), body.variant)
    scores = {s: correct([x for i in m[s] for x in i["questions"]], getattr(body, s))[0] for s in ("hoeren", "lesen")}
    own = False
    for s in OPEN_SKILLS:
        scores[s], _, self_assessed = await assess(level, s, m[s], getattr(body, s), user)
        own = own or self_assessed
    points = {s: round(v * 15 / 100, 1) for s, v in scores.items()}
    total = round(sum(points.values()), 1)
    # Self-ratings alone cannot unlock a level: the auto-corrected half must also reach 60 %.
    passed = total >= 36 and (not own or points["hoeren"] + points["lesen"] >= 18)
    save(db, user, level, "mock", f"{level}-mock{body.variant + 1}", round(total * 100 / 60), own)
    next_level = None
    if passed and ORDER.index(level) + 1 < len(ORDER):
        next_level = ORDER[ORDER.index(level) + 1]
        unlock(db, user, next_level)
    return {"points": points, "total": total, "passed": passed, "self_assessed": own, "unlocked": next_level}


@router.get("/placement")
def placement(user: User = Depends(current_user)):
    return [{"q": x["q"], "options": x["options"]} for x in PLACEMENT]


@router.post("/placement")
def placement_submit(body: Answers, user: User = Depends(current_user), db: Session = Depends(get_db)):
    percent, details = correct(PLACEMENT, body.answers)
    by_level = {lv: sum(d["correct"] for x, d in zip(PLACEMENT, details) if x["level"] == lv) for lv in ORDER}
    result = "A1"
    if by_level["A1"] >= 5:
        result = "B1.1" if by_level["A2"] >= 5 else "A2"
    unlock(db, user, result)
    save(db, user, result, "placement", "placement", percent)
    return {"percent": percent, "level": result, "scores": by_level}
