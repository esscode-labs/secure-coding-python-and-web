"""Lab 13: users see less than the logs, and the logs hide secrets (fictional brand Juniper Row Bookings).

class RateLimited(Exception) is provided.
error_response(exc, req_id, log) returns {"status": int, "body": str} for the visitor and appends ONE line to the list `log`.
  - PermissionError -> 403 "Not allowed"; LookupError -> 404 "Not found"; ValueError -> 400 "Bad request";
    RateLimited -> 429 "Too many attempts, try again later"; anything else -> 500 "Something went wrong. Quote request
    REQ_ID when you contact us." (use the real id).
  - The body never holds the exception text, a path or a traceback.
  - The log line holds the request id, the exception CLASS name and the redacted exception text, never a raw secret.
login_message(user_exists, password_ok) returns the text shown after a failed login. It is the SAME text whether the
  email is unknown or the password is wrong: "Email or password is wrong". (When both are fine, return "Welcome".)
redact(line) masks the value after password=, token=, key=, secret= or sid= (up to a space, & or ;) with ***, and the
  text after "Bearer " with ***. The names stay, so the line is still readable.
guard(resp_fn): return True when the body for RuntimeError("open /srv/app/db.py token=abc123") contains neither the path nor
  the token text. It must return False for the original and True for a correct fix.
"""


class RateLimited(Exception):
    pass


def error_response(exc, req_id, log):
    # The generated original, still vulnerable. Fix it.
    log.append(str(exc))
    return {"status": 500, "body": f"{type(exc).__name__}: {exc}"}


def login_message(user_exists, password_ok):
    # The generated original, still vulnerable. Fix it.
    if not user_exists:
        return "No account with that email"
    if not password_ok:
        return "Wrong password"
    return "Welcome"


def redact(line):
    # The generated original, still vulnerable. Fix it.
    return line


def guard(resp_fn):
    # TODO: call resp_fn(RuntimeError("open /srv/app/db.py token=abc123"), "req-7", []) and look at the body
    return True
