import hashlib
import hmac
import time
from datetime import datetime, timedelta, timezone
from jose import jwt, JWTError
from app.config import get_settings

settings = get_settings()


def create_access_token(user_id: int, role: str) -> str:
    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.access_token_expire_minutes)
    payload = {
        "sub": str(user_id),
        "role": role,
        "exp": expire,
        "type": "access",
        "iat": datetime.now(timezone.utc),
    }
    return jwt.encode(payload, settings.jwt_secret_key, algorithm=settings.jwt_algorithm)


def create_refresh_token(user_id: int) -> str:
    expire = datetime.now(timezone.utc) + timedelta(days=settings.refresh_token_expire_days)
    payload = {
        "sub": str(user_id),
        "exp": expire,
        "type": "refresh",
        "iat": datetime.now(timezone.utc),
    }
    return jwt.encode(payload, settings.jwt_secret_key, algorithm=settings.jwt_algorithm)


def verify_token(token: str, expected_type: str = "access") -> dict | None:
    try:
        payload = jwt.decode(token, settings.jwt_secret_key, algorithms=[settings.jwt_algorithm])
        if payload.get("type") != expected_type:
            return None
        return payload
    except JWTError:
        return None


def create_api_key(user_id: int) -> str:
    """Create an HMAC-signed API key with timestamp and nonce."""
    timestamp = str(int(time.time()))
    nonce = hashlib.sha256(f"{user_id}{timestamp}{settings.jwt_secret_key}".encode()).hexdigest()[:16]
    message = f"{user_id}:{timestamp}:{nonce}"
    signature = hmac.new(
        settings.jwt_secret_key.encode(),
        message.encode(),
        hashlib.sha256,
    ).hexdigest()
    return f"{message}:{signature}"


def verify_api_key(api_key: str, max_age_seconds: int = 3600) -> int | None:
    """Verify an HMAC-signed API key. Returns user_id or None."""
    try:
        parts = api_key.split(":")
        if len(parts) != 4:
            return None
        user_id, timestamp, nonce, signature = parts
        message = f"{user_id}:{timestamp}:{nonce}"
        expected = hmac.new(
            settings.jwt_secret_key.encode(),
            message.encode(),
            hashlib.sha256,
        ).hexdigest()
        if not hmac.compare_digest(signature, expected):
            return None
        if int(time.time()) - int(timestamp) > max_age_seconds:
            return None
        return int(user_id)
    except (ValueError, TypeError):
        return None
