"""Lab 10: CSRF token, cookie attributes, cross-origin headers."""

import hashlib
import hmac

from labapp import vulnerable

from .lib import need
from .vlib import call, student_fn

ALLOWED = ["https://app.lab.test", "https://docs.lab.test"]


def check(d):
    make = student_fn(d, "web.py", "make_csrf_token")
    verify = student_fn(d, "web.py", "verify_csrf")
    cookie = student_fn(d, "web.py", "session_cookie")
    cors = student_fn(d, "web.py", "cors_headers")
    guard = student_fn(d, "web.py", "guard")
    tok = call(make, "secret-a", "s1")
    need(
        isinstance(tok, str) and len(tok) >= 32,
        "the token must be a long string",
        "an HMAC-SHA256 hex digest has 64 characters",
    )
    want = hmac.new(b"secret-a", b"s1", hashlib.sha256).hexdigest()
    need(
        tok == want,
        "the token is not HMAC-SHA256(secret, session id) as hex",
        "hmac.new(secret.encode(), session_id.encode(), hashlib.sha256).hexdigest()",
    )
    need(
        call(make, "secret-a", "s2") != tok and call(make, "secret-b", "s1") != tok,
        "the token must depend on the session and the secret",
        "",
    )
    need(call(verify, "secret-a", "s1", tok) is True, "the right token was refused", "")
    for bad in ("token", "", None, call(make, "secret-a", "s2"), tok[:-1]):
        need(
            call(verify, "secret-a", "s1", bad) is False,
            f"verify_csrf accepted {bad!r}",
            "compare with hmac.compare_digest and refuse empty values",
        )
    c = call(cookie, "abc123")
    parts = [p.strip() for p in c.split(";")]
    need(parts[0] == "sid=abc123", f"the cookie must start with sid=VALUE: {c!r}", "")
    for attr in ("HttpOnly", "Secure", "SameSite=Lax", "Path=/"):
        need(
            attr in parts[1:],
            f"the cookie is missing {attr}",
            "each attribute is its own ; part",
        )
    for origin in ALLOWED:
        h = call(cors, origin, ALLOWED)
        need(
            h.get("Access-Control-Allow-Origin") == origin
            and h.get("Vary") == "Origin"
            and h.get("Access-Control-Allow-Credentials") == "true",
            f"an allowed origin got {h}",
            "echo the origin, add Vary: Origin and the credentials header",
        )
    for origin in (
        "https://evil.lab.test",
        "null",
        None,
        "https://app.lab.test.evil.test",
        "http://app.lab.test",
    ):
        need(
            call(cors, origin, ALLOWED) == {},
            f"origin {origin!r} got cross-origin headers",
            "exact match against the allowed list, otherwise an empty dict",
        )
    need(
        call(guard, vulnerable.verify_csrf, vulnerable.cors_headers) is False,
        "your guard returned True for the vulnerable originals",
        "a guard must FAIL on the originals: the forged token passes and evil.lab.test gets Allow-Origin",
    )
    need(
        call(guard, verify, cors) is True,
        "your guard returned False for your fixed functions",
        "",
    )
