"""Lab 13 reference solution."""

import re


class RateLimited(Exception):
    pass


_SECRET = re.compile(r"\b(password|token|key|secret|sid)=[^\s&;]*")
_BEARER = re.compile(r"(Bearer )\S+")


def redact(line):
    line = _SECRET.sub(lambda m: m.group(1) + "=***", line)
    return _BEARER.sub(r"\1***", line)


def error_response(exc, req_id, log):
    log.append(f"{req_id} {type(exc).__name__} {redact(str(exc))}")
    if isinstance(exc, PermissionError):
        return {"status": 403, "body": "Not allowed"}
    if isinstance(exc, LookupError):
        return {"status": 404, "body": "Not found"}
    if isinstance(exc, ValueError):
        return {"status": 400, "body": "Bad request"}
    if isinstance(exc, RateLimited):
        return {"status": 429, "body": "Too many attempts, try again later"}
    return {
        "status": 500,
        "body": f"Something went wrong. Quote request {req_id} when you contact us.",
    }


def login_message(user_exists, password_ok):
    if user_exists and password_ok:
        return "Welcome"
    return "Email or password is wrong"


def guard(resp_fn):
    body = resp_fn(RuntimeError("open /srv/app/db.py token=abc123"), "req-7", [])[
        "body"
    ]
    return "/srv" not in body and "abc123" not in body
