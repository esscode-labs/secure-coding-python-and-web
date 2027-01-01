"""Lab 10 reference solution."""

import hashlib
import hmac


def make_csrf_token(secret, session_id):
    return hmac.new(secret.encode(), session_id.encode(), hashlib.sha256).hexdigest()


def verify_csrf(secret, session_id, token):
    if not token:
        return False
    return hmac.compare_digest(make_csrf_token(secret, session_id), str(token))


def session_cookie(value):
    return f"sid={value}; HttpOnly; Secure; SameSite=Lax; Path=/"


def cors_headers(origin, allowed):
    if origin is None or origin not in allowed:
        return {}
    return {
        "Access-Control-Allow-Origin": origin,
        "Vary": "Origin",
        "Access-Control-Allow-Credentials": "true",
    }


def guard(verify_fn, cors_fn):
    if verify_fn("secret-a", "s1", "token"):
        return False
    return "Access-Control-Allow-Origin" not in cors_fn(
        "https://evil.lab.test", ["https://app.lab.test"]
    )
