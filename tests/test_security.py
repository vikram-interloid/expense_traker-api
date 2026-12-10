
from datetime import UTC, datetime, timedelta

import jwt
import pytest

from app.core.config import settings
from app.core.security import (
    create_access_token,
    create_refresh_token,
    decode_token,
)


def test_create_access_token():
    token = create_access_token({"sub": "user-123"})

    payload = decode_token(token)

    assert payload["sub"] == "user-123"
    assert payload["type"] == "access"
    assert "exp" in payload


def test_create_refresh_token():
    token = create_refresh_token({"sub": "user-123"})

    payload = decode_token(token)

    assert payload["sub"] == "user-123"
    assert payload["type"] == "refresh"
    assert "exp" in payload


def test_decode_invalid_token():
    with pytest.raises(jwt.InvalidTokenError):
        decode_token("invalid.token.value")


def test_decode_expired_token():
    expired_token = jwt.encode(
        {
            "sub": "user-123",
            "type": "access",
            "exp": datetime.now(UTC) - timedelta(minutes=1),
        },
        settings.secret_key,
        algorithm=settings.algorithm,
    )

    with pytest.raises(jwt.ExpiredSignatureError):
        decode_token(expired_token)


def test_access_and_refresh_token_types_are_separate():
    access_token = create_access_token({"sub": "user-123"})
    refresh_token = create_refresh_token({"sub": "user-123"})

    access_payload = decode_token(access_token)
    refresh_payload = decode_token(refresh_token)

    assert access_payload["type"] != "refresh"
    assert refresh_payload["type"] != "access"
