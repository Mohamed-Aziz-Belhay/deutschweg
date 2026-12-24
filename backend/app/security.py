import hashlib
import hmac
import os
import time
from collections import defaultdict
from datetime import datetime, timedelta, timezone

import jwt
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from .config import SECRET_KEY
from .db import User, get_db

bearer = HTTPBearer(auto_error=False)


def _scrypt(password: str, salt: bytes) -> bytes:
    # OWASP setting: n=2^14, r=8, p=5 (16 MB per hash, fits a small free server).
    return hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=5)


def hash_password(password: str) -> str:
    salt = os.urandom(16)
    return f"{salt.hex()}${_scrypt(password, salt).hex()}"


def verify_password(password: str, stored: str) -> bool:
    salt, digest = stored.split("$")
    return hmac.compare_digest(_scrypt(password, bytes.fromhex(salt)).hex(), digest)


def _version(user: User) -> str:
    """Changes with the password, so old sessions end after a reset."""
    return hashlib.sha256(user.password_hash.encode()).hexdigest()[:16]


def create_token(user: User) -> str:
    exp = datetime.now(timezone.utc) + timedelta(days=7)
    return jwt.encode({"sub": str(user.id), "v": _version(user), "exp": exp}, SECRET_KEY, algorithm="HS256")


def create_reset_token(user: User) -> str:
    # The key includes the current password hash: the link works only once.
    exp = datetime.now(timezone.utc) + timedelta(minutes=30)
    return jwt.encode({"sub": str(user.id), "exp": exp}, SECRET_KEY + user.password_hash, algorithm="HS256")


def read_reset_token(token: str, db: Session) -> User | None:
    try:
        user = db.get(User, int(jwt.decode(token, options={"verify_signature": False})["sub"]))
        jwt.decode(token, SECRET_KEY + user.password_hash, algorithms=["HS256"])
        return user
    except (AttributeError, KeyError, ValueError, TypeError, jwt.PyJWTError):
        return None


def current_user(cred: HTTPAuthorizationCredentials | None = Depends(bearer), db: Session = Depends(get_db)) -> User:
    try:
        payload = jwt.decode(cred.credentials, SECRET_KEY, algorithms=["HS256"])
        user = db.get(User, int(payload["sub"]))
        if user and payload.get("v") != _version(user):
            user = None
    except (AttributeError, KeyError, ValueError, jwt.PyJWTError):
        user = None
    if not user:
        raise HTTPException(401, "Not authenticated")
    return user


_hits: dict[str, list[float]] = defaultdict(list)


def rate_limit(key: str, limit: int, seconds: int = 60) -> None:
    """In-memory limiter: enough for a single free instance."""
    t = time.monotonic()
    _hits[key] = [x for x in _hits[key] if t - x < seconds]
    if len(_hits[key]) >= limit:
        raise HTTPException(429, "Too many requests, please wait a minute")
    _hits[key].append(t)
