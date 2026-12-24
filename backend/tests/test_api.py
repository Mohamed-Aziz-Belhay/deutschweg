import os
import tempfile

os.environ["DATABASE_URL"] = f"sqlite:///{tempfile.mkdtemp()}/t.db"
os.environ["SECRET_KEY"] = "test-only-secret-key-0123456789abcdef"
os.environ["LLM_API_KEY"] = ""

import httpx
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select

from app.content import LEVELS, PLACEMENT
from app import ai, mail, security
from app.db import Attempt, Card, SessionLocal, User
from app.main import app


@pytest.fixture(autouse=True)
def fresh_rate_limits():
    security._hits.clear()


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as c:
        yield c


def signup(c, email):
    r = c.post("/api/auth/register", json={"name": "T", "email": email, "password": "password123"})
    assert r.status_code == 201
    return {"Authorization": f"Bearer {r.json()['token']}"}


def test_content_is_consistent():
    ids = []
    for lv in LEVELS.values():
        items = [i for s in ("lesen", "hoeren", "grammar", "schreiben", "sprechen") for i in lv[s]]
        items += [i for m in lv["mocks"] for s in ("lesen", "hoeren") for i in m[s]]
        ids += [i["id"] for i in items]
        for i in items:
            for x in i.get("questions", []):
                assert 0 <= x["answer"] < len(x["options"])
    assert len(ids) == len(set(ids))


def test_tunisian_vocabulary():
    assert all(w["tn"] for level in LEVELS.values() for w in level["vocab"])


def test_auth_and_hidden_answers(client):
    assert client.get("/api/me").status_code == 401
    h = signup(client, "a@x.tn")
    assert client.post("/api/auth/register", json={"name": "T", "email": "A@x.tn", "password": "password123"}).status_code == 409
    assert client.post("/api/auth/login", json={"email": "a@x.tn", "password": "nope"}).status_code == 401
    body = client.get("/api/levels/A1", headers=h).text
    assert '"answer"' not in body and '"model"' not in body
    assert client.get("/api/levels/A2", headers=h).status_code == 403


def test_exercise_goal_stats(client):
    h = signup(client, "b@x.tn")
    item = LEVELS["A1"]["lesen"][0]
    r = client.post(f"/api/levels/A1/lesen/{item['id']}", headers=h, json={"answers": [x["answer"] for x in item["questions"]]})
    assert r.json()["percent"] == 100
    r = client.post("/api/levels/A1/schreiben/a1s1", headers=h, json={"text": "Ich", "self_percent": 100})
    assert r.json()["percent"] == 5 and r.json()["self_assessed"]
    assert client.put("/api/me/goal", headers=h, json={"target_level": "A2", "weekly_exercises": 10}).status_code == 200
    s = client.get("/api/me/stats", headers=h).json()
    assert s["total"] == 2 and s["skills"]["lesen"] == 100 and s["streak"] == 1


def mock_body(right: bool, rating: int, level="A1", variant=0):
    m = LEVELS[level]["mocks"][variant]
    answers = lambda s: [x["answer"] if right else (x["answer"] + 1) % len(x["options"]) for i in m[s] for x in i["questions"]]
    open_ = {"text": "Hallo " * 90, "self_percent": rating}
    return {"variant": variant, "hoeren": answers("hoeren"), "lesen": answers("lesen"), "schreiben": open_, "sprechen": open_}


def test_mock_unlocks_next_level(client):
    h = signup(client, "c@x.tn")
    r = client.post("/api/exams/A1", headers=h, json=mock_body(False, 100)).json()
    assert not r["passed"]
    r = client.post("/api/exams/A1", headers=h, json=mock_body(True, 60)).json()
    assert r["passed"] and r["unlocked"] == "A2"
    assert client.get("/api/levels/A2", headers=h).status_code == 200


def test_placement_and_fallbacks(client):
    h = signup(client, "d@x.tn")
    r = client.post("/api/placement", headers=h, json={"answers": [x["answer"] for x in PLACEMENT]}).json()
    assert r["level"] == "B1.1"
    assert client.post("/api/chat", headers=h, json={"messages": [{"role": "user", "content": "Hallo"}]}).status_code == 503
    assert client.post("/api/translate", headers=h, json={"text": "x", "source": "de", "target": "de"}).status_code == 422


def test_cards_spaced_repetition(client):
    h = signup(client, "e@x.tn")
    deck = client.get("/api/cards", headers=h).json()
    assert deck["due"] and deck["total"] == len(LEVELS["A1"]["vocab"])
    first = deck["due"][0]
    r = client.post("/api/cards/review", headers=h, json={"de": first["de"], "known": True}).json()
    assert r["box"] == 2
    assert first["de"] not in [c["de"] for c in client.get("/api/cards", headers=h).json()["due"]]
    assert client.post("/api/cards", headers=h, json={"de": "der Hund", "meaning": "le chien"}).status_code == 201
    assert client.post("/api/cards", headers=h, json={"de": "der Hund", "meaning": "le chien"}).status_code == 409
    assert client.post("/api/cards/review", headers=h, json={"de": "unbekannt", "known": True}).status_code == 404
    assert client.post("/api/summary", headers=h, json={"text": "Das ist ein langer Text. " * 5}).status_code == 503


def test_every_exercise_of_every_level(client):
    h = signup(client, "all@x.tn")
    client.post("/api/placement", headers=h, json={"answers": [x["answer"] for x in PLACEMENT]})
    for level, data in LEVELS.items():
        assert client.get(f"/api/levels/{level}", headers=h).status_code == 200
        for skill in ("grammar", "lesen", "hoeren", "schreiben", "sprechen"):
            for item in data[skill]:
                security._hits.clear()
                body = ({"answers": [x["answer"] for x in item["questions"]]} if "questions" in item
                        else {"text": "Hallo " * 90, "self_percent": 80})
                r = client.post(f"/api/levels/{level}/{skill}/{item['id']}", headers=h, json=body)
                assert r.status_code == 200, (item["id"], r.text)
                assert r.json()["percent"] == (100 if "questions" in item else 80), item["id"]
        for v in range(len(data["mocks"])):
            security._hits.clear()
            exam = client.get(f"/api/exams/{level}?variant={v}", headers=h)
            assert exam.status_code == 200 and '"answer"' not in exam.text and '"model"' not in exam.text
            assert client.post(f"/api/exams/{level}", headers=h, json=mock_body(True, 80, level, v)).json()["passed"]
        assert client.get(f"/api/exams/{level}?variant=9", headers=h).status_code == 404


def test_level_chain(client):
    h = signup(client, "chain@x.tn")
    assert client.get("/api/levels/B1.1", headers=h).status_code == 403
    assert client.post("/api/exams/A1", headers=h, json=mock_body(True, 80)).json()["unlocked"] == "A2"
    assert client.post("/api/exams/A2", headers=h, json=mock_body(True, 80, "A2")).json()["unlocked"] == "B1.1"
    assert client.get("/api/levels/B1.1", headers=h).status_code == 200
    assert client.put("/api/me/goal", headers=h, json={"target_level": "B1.1", "weekly_exercises": 5}).status_code == 200


def test_password_reset(client, monkeypatch):
    sent = []
    monkeypatch.setattr("app.routers.account.send_reset", lambda to, link: sent.append((to, link)))
    old = signup(client, "reset@x.tn")
    assert client.post("/api/auth/forgot", json={"email": "nobody@x.tn"}).status_code == 202 and not sent
    assert client.post("/api/auth/forgot", json={"email": "Reset@x.tn"}).status_code == 202
    token = sent[0][1].split("/reset#")[1]
    assert client.get("/api/me", headers={"Authorization": f"Bearer {token}"}).status_code == 401
    assert client.post("/api/auth/reset", json={"token": token + "x", "password": "newpassword1"}).status_code == 400
    assert client.post("/api/auth/reset", json={"token": token, "password": "newpassword1"}).status_code == 200
    assert client.post("/api/auth/reset", json={"token": token, "password": "newpassword2"}).status_code == 400
    assert client.get("/api/me", headers=old).status_code == 401
    assert client.post("/api/auth/login", json={"email": "reset@x.tn", "password": "newpassword1"}).status_code == 200
    for _ in range(2):
        client.post("/api/auth/forgot", json={"email": "reset@x.tn"})
    assert client.post("/api/auth/forgot", json={"email": "reset@x.tn"}).status_code == 429


REAL_CLIENT = httpx.AsyncClient


def fake_provider(monkeypatch, handler):
    real = REAL_CLIENT
    monkeypatch.setattr(ai.httpx, "AsyncClient", lambda **kw: real(transport=httpx.MockTransport(handler), **kw))


def test_ai_providers_with_fake_server(client, monkeypatch):
    """Checks the request/response handling without calling the real services."""
    h = signup(client, "ai@x.tn")
    monkeypatch.setattr(ai, "LLM_API_KEY", "fake")
    reply = {"text": "Hallo!"}
    fake_provider(monkeypatch, lambda req: httpx.Response(200, json={"choices": [{"message": {"content": reply["text"]}}]}))
    assert client.post("/api/chat", headers=h, json={"messages": [{"role": "user", "content": "Hi"}]}).json()["reply"] == "Hallo!"
    assert client.post("/api/summary", headers=h, json={"text": "Das ist ein Text. " * 5}).json()["summary"] == "Hallo!"
    reply["text"] = 'Sure: {"percent": 140, "feedback": "Gut"}'
    r = client.post("/api/levels/A1/schreiben/a1s1", headers=h, json={"text": "Hallo"}).json()
    assert r["percent"] == 100 and r["feedback"] == "Gut" and not r["self_assessed"]
    reply["text"] = "not json"
    assert client.post("/api/levels/A1/schreiben/a1s1", headers=h, json={"text": "Hallo"}).json()["self_assessed"]
    fake_provider(monkeypatch, lambda req: httpx.Response(429))
    assert client.post("/api/chat", headers=h, json={"messages": [{"role": "user", "content": "Hi"}]}).status_code == 503
    fake_provider(monkeypatch, lambda req: httpx.Response(200, json={"responseStatus": 200, "responseData": {"translatedText": "maison"}}))
    body = {"text": "Haus", "source": "de", "target": "fr"}
    assert client.post("/api/translate", headers=h, json=body).json() == {"translation": "maison", "provider": "MyMemory"}
    monkeypatch.setattr(ai, "DEEPL_API_KEY", "fake")
    fake_provider(monkeypatch, lambda req: httpx.Response(200, json={"translations": [{"text": "maison"}]}))
    assert client.post("/api/translate", headers=h, json=body).json()["provider"] == "DeepL"


def test_translation_falls_back_to_llm(client, monkeypatch):
    h = signup(client, "tn@x.tn")
    monkeypatch.setattr(ai, "LLM_API_KEY", "fake")
    monkeypatch.setattr(ai, "DEEPL_API_KEY", "")
    llm = httpx.Response(200, json={"choices": [{"message": {"content": "dar"}}]})
    fake_provider(monkeypatch, lambda req: llm if req.url.path.endswith("/chat/completions") else httpx.Response(429))
    for target in ("fr", "tn"):
        r = client.post("/api/translate", headers=h, json={"text": "Haus", "source": "de", "target": target})
        assert r.json() == {"translation": "dar", "provider": "AI"}
    r = client.post("/api/chat", headers=h, json={"lang": "tn", "messages": [{"role": "user", "content": "Hallo"}]})
    assert r.status_code == 200
    monkeypatch.setattr(ai, "LLM_API_KEY", "")
    assert client.post("/api/translate", headers=h, json={"text": "Haus", "source": "de", "target": "tn"}).status_code == 503


def test_translation_prefers_llm(client, monkeypatch):
    """MyMemory echoes some single words, so the LLM is asked first."""
    h = signup(client, "llm@x.tn")
    monkeypatch.setattr(ai, "LLM_API_KEY", "fake")
    monkeypatch.setattr(ai, "DEEPL_API_KEY", "")
    fake_provider(monkeypatch, lambda req: httpx.Response(200, json={"choices": [{"message": {"content": "das Haus"}}]}))
    r = client.post("/api/translate", headers=h, json={"text": "maison", "source": "fr", "target": "de"})
    assert r.json() == {"translation": "das Haus", "provider": "AI"}


def test_delete_account(client):
    h = signup(client, "bye@x.tn")
    client.post("/api/placement", headers=h, json={"answers": [x["answer"] for x in PLACEMENT]})
    client.post("/api/cards", headers=h, json={"de": "der Hund", "meaning": "le chien"})
    other = signup(client, "stay@x.tn")
    assert client.post("/api/me/delete", headers=h, json={"password": "wrong"}).status_code == 403
    assert client.post("/api/me/delete", headers=h, json={"password": "password123"}).status_code == 204
    assert client.get("/api/me", headers=h).status_code == 401
    assert client.get("/api/me", headers=other).status_code == 200
    with SessionLocal() as db:
        assert not db.scalar(select(User).where(User.email == "bye@x.tn"))
        ids = [u.id for u in db.scalars(select(User))]
        assert all(a.user_id in ids for a in db.scalars(select(Attempt)))
        assert all(c.user_id in ids for c in db.scalars(select(Card)))


def test_reset_email_request(monkeypatch):
    calls = []
    monkeypatch.setattr(mail, "BREVO_API_KEY", "fake")
    monkeypatch.setattr(mail, "MAIL_FROM", "a@b.tn")
    monkeypatch.setattr(mail.httpx, "post", lambda url, **kw: calls.append((url, kw)) or httpx.Response(201, request=httpx.Request("POST", url)))
    mail.send_reset("u@x.tn", "http://site/reset#abc")
    url, kw = calls[0]
    assert url.startswith("https://api.brevo.com") and "reset#abc" in kw["json"]["textContent"]
