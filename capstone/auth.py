"""Who are you (login tokens), and what may you see (permissions)?"""
import hmac
from datetime import datetime, timedelta, timezone

import jwt

from capstone.config import jwt_secret
from capstone.database import SessionLocal, User, hash_password

UNKNOWN_USER_HASH = hash_password("nobody")


def check_password(password: str, stored: str) -> bool:
    salt = bytes.fromhex(stored.split("$")[0])
    return hmac.compare_digest(hash_password(password, salt), stored)


def log_in(username: str, password: str) -> str | None:
    """Return a token that lasts one hour, or None if the login is wrong."""
    with SessionLocal() as db:
        user = db.get(User, username)
        # Check a password even for unknown names, so timing does not reveal who exists.
        correct = check_password(password, user.password_hash if user else UNKNOWN_USER_HASH)
        if not user or not correct:
            return None
        claims = {
            "sub": user.username,
            "role": user.role,
            "student_id": user.student_id,
            "exp": datetime.now(timezone.utc) + timedelta(hours=1),
        }
        return jwt.encode(claims, jwt_secret(), algorithm="HS256")


def read_token(header: str | None) -> dict | None:
    """Turn an "Authorization: Bearer ..." header into a user, or None if it is not valid."""
    if not header or not header.startswith("Bearer "):
        return None
    try:
        return jwt.decode(header.removeprefix("Bearer "), jwt_secret(), algorithms=["HS256"],
                          options={"require": ["exp", "sub"]})
    except jwt.InvalidTokenError:
        return None


def can_read_student(user: dict | None, student_id: int) -> bool:
    """Staff may read every student. A student may read only their own record."""
    if not user:
        return False
    return user["role"] == "staff" or (user["role"] == "student" and user["student_id"] == student_id)
