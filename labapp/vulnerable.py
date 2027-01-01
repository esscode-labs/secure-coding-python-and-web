"""The vulnerable originals, copied verbatim from the lab starters by a build script. The labs and the route table use them.
A test keeps them identical to the starters. DELIBERATELY VULNERABLE: never copy into real code."""


import base64
import hashlib
import os
import pickle
import random
from labapp import fakeshell

def redirect_target(next_url, default="/rooms"):
    # The generated original, still vulnerable. Fix it.
    if not next_url:
        return default
    return next_url


def search_bookings(conn, term, sort="title"):
    # The generated original, still vulnerable. Fix it.
    sql = (
        "SELECT id, title, day FROM bookings WHERE title LIKE '%"
        + term
        + "%' ORDER BY "
        + sort
    )
    return [tuple(r) for r in conn.execute(sql)]


def render_title(title):
    # The generated original, still vulnerable. Fix it.
    return '<li class="title">' + title + "</li>"


def render_link(label, url):
    # The generated original, still vulnerable. Fix it.
    return '<a href="' + url + '">' + label + "</a>"


def read_attachment(base_dir, name):
    # The generated original, still vulnerable. Fix it.
    with open(os.path.join(base_dir, name), encoding="utf-8") as fh:
        return fh.read()


def save_upload(base_dir, filename, data, max_bytes=2000):
    # The generated original, still vulnerable. Fix it.
    with open(os.path.join(base_dir, filename), "wb") as fh:
        fh.write(data)
    return filename


def make_thumbnail(name):
    # The generated original, still vulnerable. Fix it.
    return fakeshell.run("convert " + name + " thumb.png", shell=True)["programs"]


def load_prefs(blob):
    # The generated original, still vulnerable. Fix it.
    return pickle.loads(blob)


_counter = [1000]


def hash_password(password):
    # The generated original, still vulnerable. Fix it.
    return hashlib.md5(password.encode()).hexdigest()


def verify_password(password, stored):
    # The generated original, still vulnerable. Fix it.
    return hash_password(password) == stored


def new_session_id():
    # The generated original, still vulnerable. Fix it.
    _counter[0] += 1
    return "sess" + str(_counter[0])


def allow_login(failures, now, last_failure_at):
    # The generated original: no limit at all. Fix it.
    return True


def _row(conn, booking_id):
    cur = conn.execute(
        "SELECT id, title, day, user_id, private_note FROM bookings WHERE id = ?",
        (int(booking_id),),
    )
    return cur.fetchone()


def get_booking(conn, actor, booking_id):
    # The generated original, still vulnerable. Fix it.
    row = _row(conn, booking_id)
    if row is None:
        raise LookupError("not found")
    return {
        "id": row[0],
        "title": row[1],
        "day": row[2],
        "user_id": row[3],
        "private_note": row[4],
    }


def cancel_booking(conn, actor, booking_id):
    # The generated original, still vulnerable. Fix it.
    conn.execute("DELETE FROM bookings WHERE id = ?", (int(booking_id),))
    return True


def list_bookings(conn, actor):
    # The generated original, still vulnerable. Fix it.
    rows = conn.execute(
        "SELECT id, title, day, user_id, private_note FROM bookings ORDER BY id"
    ).fetchall()
    return [
        {"id": r[0], "title": r[1], "day": r[2], "user_id": r[3], "private_note": r[4]}
        for r in rows
    ]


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


ALLOWED_HOSTS = {"rooms.lab.test", "docs.lab.test", "cdn.lab.test"}


INTERNAL_NET = "192.0.2.128/25"


def fetch_preview(url, net):
    # The generated original, still vulnerable. Fix it.
    for _ in range(5):
        page = net.get(url)
        if page["status"] in (301, 302) and page["location"]:
            url = page["location"]
            continue
        return page["body"]
    raise ValueError("too many redirects")


def make_token(user_id, keys, now, ttl=3600):
    # The generated original, still vulnerable. Fix it.
    return base64.b64encode(f"{user_id}:{now + ttl}".encode()).decode()


def read_token(token, keys, now):
    # The generated original, still vulnerable. Fix it.
    try:
        user, expiry = base64.b64decode(token).decode().split(":")
        return int(user) if int(expiry) > now else None
    except Exception:
        return None


def new_reset_code():
    # The generated original, still vulnerable. Fix it.
    code = str(random.randint(100000, 999999))
    return code, code


def check_reset(code, stored_hash):
    # The generated original, still vulnerable. Fix it.
    return code == stored_hash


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
