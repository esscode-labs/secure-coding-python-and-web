"""Lab 8: salted slow hashing, random sessions, a lockout rule, and a guard."""

import hashlib
import inspect

from labapp import vulnerable

from .lib import need
from .vlib import call, student_fn

PW = "demo-not-real-pw"


def check(d):
    hash_pw = student_fn(d, "auth.py", "hash_password")
    verify = student_fn(d, "auth.py", "verify_password")
    new_sid = student_fn(d, "auth.py", "new_session_id")
    allow = student_fn(d, "auth.py", "allow_login")
    guard = student_fn(d, "auth.py", "guard")
    one, two = call(hash_pw, PW), call(hash_pw, PW)
    need(
        isinstance(one, str) and one != two,
        "the same password gave the same stored string twice",
        "add a random salt per password and store it with the hash",
    )
    need(
        one != hashlib.md5(PW.encode()).hexdigest() and PW not in one,
        "the stored value is the plain md5 digest or holds the password",
        "use hashlib.pbkdf2_hmac with sha256, a salt and an iteration count",
    )
    need(
        call(verify, PW, one) is True and call(verify, PW, two) is True,
        "a right password was refused",
        "parse the stored parts and recompute with the same salt",
    )
    need(call(verify, "other-word", one) is False, "a wrong password was accepted", "")
    need(
        call(verify, PW, "garbage") is False and call(verify, PW, "") is False,
        "verify_password must return False for a value it cannot parse",
        "catch the parse errors and return False",
    )
    need(
        "compare_digest" in inspect.getsource(verify),
        "verify_password should compare with hmac.compare_digest",
        "an ordinary == can leak timing",
    )
    ids = {call(new_sid) for _ in range(300)}
    need(
        len(ids) == 300 and all(len(i) >= 32 for i in ids),
        "session ids must be unique and at least 32 characters",
        "secrets.token_urlsafe(32)",
    )
    need(
        not any(i.isdigit() or i.startswith("sess") for i in ids),
        "session ids look like a counter",
        "use the secrets module",
    )
    need(
        call(allow, 0, 1000, 0) is True and call(allow, 4, 1000, 990) is True,
        "fewer than five failures must be allowed",
        "",
    )
    need(
        call(allow, 5, 1000, 900) is False and call(allow, 9, 1299, 1000) is False,
        "five or more failures must lock for 300 seconds",
        "compare now - last_failure_at with 300",
    )
    need(
        call(allow, 5, 1300, 1000) is True,
        "the lock must end 300 seconds after the last failure",
        "use >= 300",
    )
    need(
        call(guard, vulnerable.hash_password) is False,
        "your guard returned True for the vulnerable original",
        "a guard must FAIL on the original: hash twice, compare, and compare with the md5 hex digest",
    )
    need(
        call(guard, hash_pw) is True,
        "your guard returned False for your fixed function",
        "a salted hash differs each time",
    )
