"""Lab 13: error mapping, one login message, redaction."""

from labapp import vulnerable

from .lib import need
from .vlib import call, student_fn


def check(d):
    resp = student_fn(d, "errors.py", "error_response")
    msg = student_fn(d, "errors.py", "login_message")
    redact = student_fn(d, "errors.py", "redact")
    guard = student_fn(d, "errors.py", "guard")
    RateLimited = resp.__globals__["RateLimited"]
    table = [
        (PermissionError("x /srv/a"), 403, "Not allowed"),
        (KeyError("k"), 404, "Not found"),
        (ValueError("bad /srv/b"), 400, "Bad request"),
        (RateLimited("slow down"), 429, "Too many attempts, try again later"),
    ]
    for exc, status, text in table:
        log = []
        r = call(resp, exc, "req-1", log)
        need(
            r["status"] == status and r["body"] == text,
            f"{type(exc).__name__} gave {r}",
            f"expected {status} and the exact text {text!r}",
        )
        need(
            len(log) == 1 and "req-1" in log[0] and type(exc).__name__ in log[0],
            f"the log line is {log}",
            "one line with the request id and the exception class name",
        )
    log = []
    r = call(
        resp,
        RuntimeError("open /srv/app/db.py token=abc123 password=hunter-demo"),
        "req-2",
        log,
    )
    need(
        r["status"] == 500 and "req-2" in r["body"],
        f"a server error must give 500 and quote the request id: {r}",
        "",
    )
    need(
        not any(
            x in r["body"]
            for x in ("/srv", "abc123", "hunter-demo", "open", "RuntimeError")
        ),
        "the body leaks internals",
        "the visitor gets a fixed sentence and the request id only",
    )
    need(
        len(log) == 1
        and "abc123" not in log[0]
        and "hunter-demo" not in log[0]
        and "token=***" in log[0],
        f"the log line is {log}",
        "log the class name and the REDACTED text",
    )
    same = {call(msg, False, False), call(msg, False, True), call(msg, True, False)}
    need(
        same == {"Email or password is wrong"},
        f"login messages differ or are wrong: {same}",
        "one text for unknown email and wrong password, so nobody can find out which emails exist",
    )
    need(call(msg, True, True) == "Welcome", "the success message changed", "")
    line = "GET /x?sid=abcd1234&page=2 password=letmein-demo; key=k9 Authorization: Bearer zzz111"
    out = call(redact, line)
    need(
        "abcd1234" not in out
        and "letmein-demo" not in out
        and "k9" not in out.split("key=")[1][:3]
        and "zzz111" not in out,
        f"redact left a secret: {out!r}",
        "mask the value after sid=, password=, token=, key=, secret= and after Bearer",
    )
    need(
        "sid=***" in out
        and "page=2" in out
        and "password=***" in out
        and "Bearer ***" in out,
        f"redact changed too much or too little: {out!r}",
        "keep the names, mask only the values",
    )
    need(
        call(guard, vulnerable.error_response) is False,
        "your guard returned True for the vulnerable original",
        "a guard must FAIL on the original: look for /srv and abc123 in the body",
    )
    need(
        call(guard, resp) is True,
        "your guard returned False for your fixed function",
        "",
    )
