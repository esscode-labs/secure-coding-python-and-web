"""Lab 12 reference solution."""

import base64
import hashlib
import hmac
import secrets


def _sign(payload, key):
    return hmac.new(key.encode(), payload.encode(), hashlib.sha256).hexdigest()


def make_token(user_id, keys, now, ttl=3600):
    payload = f"{user_id}.{now + ttl}"
    return payload + "." + _sign(payload, keys[0])


def read_token(token, keys, now):
    try:
        user, expiry, sig = str(token).split(".")
        payload = f"{user}.{expiry}"
        if not any(hmac.compare_digest(_sign(payload, k), sig) for k in keys):
            return None
        return int(user) if int(expiry) > now else None
    except (ValueError, AttributeError):
        return None


def new_reset_code():
    code = secrets.token_urlsafe(32)
    return code, hashlib.sha256(code.encode()).hexdigest()


def check_reset(code, stored_hash):
    return hmac.compare_digest(
        hashlib.sha256(str(code).encode()).hexdigest(), stored_hash
    )


def guard(read_fn):
    forged = base64.b64encode(b"2:99999999").decode()
    return read_fn(forged, ["lab-key-one"], 1000) is None
