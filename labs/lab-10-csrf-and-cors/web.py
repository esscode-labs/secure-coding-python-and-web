"""Lab 10: CSRF tokens, cookie attributes and cross-origin headers (fictional brand Juniper Row Bookings).

make_csrf_token(secret, session_id) returns a token tied to ONE session: an HMAC-SHA256 hex digest of the session id,
  keyed with `secret`. A token from another session must not work.
verify_csrf(secret, session_id, token) returns True only for the right token (compare with hmac.compare_digest); an
  empty or missing token is False.
session_cookie(value) returns the Set-Cookie text for the session: `sid=VALUE` plus the attributes HttpOnly, Secure,
  SameSite=Lax and Path=/ (each as its own `; ` part).
cors_headers(origin, allowed) returns the response headers for a cross-origin request from `origin`.
  - If origin is exactly one of the `allowed` origins: Access-Control-Allow-Origin set to that origin, Vary set to Origin,
    and Access-Control-Allow-Credentials set to "true".
  - Otherwise (including "null" and a missing origin): an empty dict. Never reflect any origin and never send "*" together
    with credentials.
guard(verify_fn, cors_fn): return True when a forged token (the constant "token") is refused, and an origin that is not in
  the allowed list gets no Allow-Origin header. It must return False for the originals and True for correct fixes.
"""


def make_csrf_token(secret, session_id):
    # The generated original, still vulnerable. Fix it.
    return "token"


def verify_csrf(secret, session_id, token):
    # The generated original, still vulnerable. Fix it.
    return bool(token)


def session_cookie(value):
    # The generated original, still vulnerable. Fix it.
    return "sid=" + value


def cors_headers(origin, allowed):
    # The generated original, still vulnerable. Fix it.
    return {
        "Access-Control-Allow-Origin": origin,
        "Access-Control-Allow-Credentials": "true",
    }


def guard(verify_fn, cors_fn):
    # TODO: return False when verify_fn("secret-a", "s1", "token") is True, or when cors_fn("https://evil.lab.test",
    # ["https://app.lab.test"]) contains an Access-Control-Allow-Origin header
    return True
