import jwt
from datetime import datetime, timedelta, timezone
from app.core.config import settings

from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
    verify_access_token
)

def test_password_hashing():
    password = "TestPassword123"

    hashed = hash_password(password)

    assert hashed != password
    assert verify_password(password, hashed) is True
    assert verify_password("WrongPassword", hashed) is False

def test_jwt_token():
    user_id = "test-user-123"

    token = create_access_token(user_id)

    assert isinstance(token, str)
    assert verify_access_token(token) == user_id
    assert verify_access_token(token + "invalid") is None

def test_invalid_password_hash():
    result = verify_password(
        "TestPassword123",
        "invalid-hash"
    )

    assert result is False

def test_expired_jwt_token():
    payload = {
        "sub": "test-user-123",
        "exp": datetime.now(timezone.utc) - timedelta(minutes=1),
        "type": "access"
    }

    expired_token = jwt.encode(
        payload,
        settings.JWT_SECRET_KEY,
        algorithm="HS256"
    )

    assert verify_access_token(expired_token) is None

def test_invalid_token_type():
    payload = {
        "sub": "test-user-123",
        "exp": datetime.now(timezone.utc) + timedelta(minutes=30),
        "type": "refresh"
    }

    token = jwt.encode(
        payload,
        settings.JWT_SECRET_KEY,
        algorithm="HS256"
    )

    assert verify_access_token(token) is None