"""Lab 12: signed tokens with rotation, random reset codes, and a guard."""

import base64
import hashlib

from labapp import vulnerable

from .lib import need
from .vlib import call, student_fn

K1, K2 = "lab-key-one", "lab-key-two"


def check(d):
    make = student_fn(d, "tokens.py", "make_token")
    read = student_fn(d, "tokens.py", "read_token")
    new_code = student_fn(d, "tokens.py", "new_reset_code")
    check_reset = student_fn(d, "tokens.py", "check_reset")
    guard = student_fn(d, "tokens.py", "guard")
    tok = call(make, 7, [K1], 1000)
    need(
        call(read, tok, [K1], 1500) == 7,
        "a fresh token was not read back",
        "read_token must return the user id as an int",
    )
    need(
        call(read, tok, [K1], 1000 + 3600) is None
        and call(read, tok, [K1], 99999) is None,
        "an expired token was accepted",
        "compare the expiry with now",
    )
    need(
        call(make, 7, [K1], 1000, ttl=60) != tok
        and call(read, call(make, 7, [K1], 1000, ttl=60), [K1], 1100) is None,
        "ttl is ignored",
        "",
    )
    for bad in (
        base64.b64encode(b"7:99999999").decode(),
        "7.99999999.abc",
        "",
        "a.b",
        "x",
        None,
    ):
        need(
            call(read, bad, [K1], 1000) is None,
            f"read_token accepted {bad!r}",
            "check the signature with hmac.compare_digest and never raise on junk",
        )
    parts = tok.split(".")
    forged = ".".join(["8"] + parts[1:])
    need(
        call(read, forged, [K1], 1500) is None,
        "a token for another user id kept the old signature",
        "sign user AND expiry together",
    )
    need(
        call(read, tok, [K2], 1500) is None,
        "a token verified with an unrelated key",
        "",
    )
    need(
        call(read, tok, [K2, K1], 1500) == 7,
        "rotation: an old key still in the list must be accepted",
        "try every key in the list",
    )
    new = call(make, 7, [K2, K1], 1000)
    need(
        call(read, new, [K2], 1500) == 7 and call(read, new, [K1], 1500) is None,
        "new tokens must be signed with keys[0]",
        "",
    )
    need(
        call(read, tok, [K2], 1500) is None,
        "after the old key is removed its tokens must stop working",
        "",
    )
    code, stored = call(new_code)
    code2, _ = call(new_code)
    need(
        isinstance(code, str) and len(code) >= 32 and code != code2,
        "reset codes must be long and unique",
        "secrets.token_urlsafe(32)",
    )
    need(
        stored != code and stored == hashlib.sha256(code.encode()).hexdigest(),
        "store the sha256 hex digest of the code, not the code",
        "",
    )
    need(
        call(check_reset, code, stored) is True
        and call(check_reset, "guess", stored) is False
        and call(check_reset, code2, stored) is False,
        "check_reset gave a wrong answer",
        "hash the given code and compare_digest",
    )
    need(
        call(guard, vulnerable.read_token) is False,
        "your guard returned True for the vulnerable original",
        "a guard must FAIL on the original: forge base64 of 2:99999999 and see whether a user id comes back",
    )
    need(
        call(guard, read) is True,
        "your guard returned False for your fixed function",
        "",
    )
