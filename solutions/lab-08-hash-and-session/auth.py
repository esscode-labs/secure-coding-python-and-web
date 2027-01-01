"""Lab 8 reference solution."""

import hashlib
import hmac
import secrets

ITERATIONS = 200_000  # a setting to review over time, not a promise of strength
LOCK_AFTER = 5
LOCK_SECONDS = 300


def _derive(password, salt, iterations):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, iterations)


def hash_password(password):
    salt = secrets.token_bytes(16)
    return (
        f"pbkdf2${ITERATIONS}${salt.hex()}${_derive(password, salt, ITERATIONS).hex()}"
    )


def verify_password(password, stored):
    try:
        method, iterations, salt_hex, hash_hex = stored.split("$")
        if method != "pbkdf2":
            return False
        expected = bytes.fromhex(hash_hex)
        got = _derive(password, bytes.fromhex(salt_hex), int(iterations))
    except (ValueError, AttributeError):
        return False
    return hmac.compare_digest(got, expected)


def new_session_id():
    return secrets.token_urlsafe(32)


def allow_login(failures, now, last_failure_at):
    if failures < LOCK_AFTER:
        return True
    return now - last_failure_at >= LOCK_SECONDS


def guard(hash_fn):
    one, two = hash_fn("demo-not-real-pw"), hash_fn("demo-not-real-pw")
    plain = hashlib.md5(b"demo-not-real-pw").hexdigest()
    return one != two and one != plain and two != plain
