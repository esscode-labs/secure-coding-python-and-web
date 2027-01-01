"""Capstone reference solution: all eight flaws fixed, every feature kept."""

import hashlib
import hmac
import html
import ipaddress
import re
import secrets
from pathlib import Path
from urllib.parse import urlparse

from labapp import fakeshell

ALLOWED_HOSTS = {"rooms.lab.test", "docs.lab.test"}
INTERNAL_NET = "192.0.2.128/25"
ITERATIONS = 200_000
PICTURE = re.compile(r"[A-Za-z0-9_.-]+\.(png|jpg)")


class RateLimited(Exception):
    pass


def list_rooms(conn):
    return [list(r) for r in conn.execute("SELECT id, name FROM rooms ORDER BY id")]


def search_rooms(conn, term):  # F1
    sql = "SELECT id, name FROM rooms WHERE name LIKE ? ORDER BY id"
    return [list(r) for r in conn.execute(sql, ("%" + term + "%",))]


def format_day(day):
    return str(day).strip()[:3].title()


def render_note(text):  # F2
    return '<p class="note">' + html.escape(text, quote=True) + "</p>"


def read_attachment(base_dir, name):  # F3
    base = Path(base_dir).resolve()
    target = (base / name).resolve()
    if not target.is_relative_to(base):
        raise ValueError("path leaves the attachment folder")
    with open(target, encoding="utf-8") as fh:
        return fh.read()


def make_preview(name):  # F4
    if not PICTURE.fullmatch(name) or ".." in name:
        raise ValueError("not a valid picture name")
    return fakeshell.run(["convert", name, "small.png"])["programs"]


def hash_password(password):  # F5
    salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, ITERATIONS)
    return f"pbkdf2${ITERATIONS}${salt.hex()}${digest.hex()}"


def verify_password(password, stored):  # F5
    try:
        method, iterations, salt_hex, hash_hex = stored.split("$")
        if method != "pbkdf2":
            return False
        got = hashlib.pbkdf2_hmac(
            "sha256", password.encode(), bytes.fromhex(salt_hex), int(iterations)
        )
        return hmac.compare_digest(got, bytes.fromhex(hash_hex))
    except (ValueError, AttributeError):
        return False


def count_bookings(conn, user_id):
    return conn.execute(
        "SELECT COUNT(*) FROM bookings WHERE user_id = ?", (int(user_id),)
    ).fetchone()[0]


def _visible_row(conn, actor, booking_id):
    if not actor:
        raise PermissionError("login required")
    row = conn.execute(
        "SELECT id, title, day, user_id, private_note FROM bookings WHERE id = ?",
        (int(booking_id),),
    ).fetchone()
    if row is None or (actor["role"] == "member" and row[3] != actor["id"]):
        raise LookupError("not found")
    return row


def get_booking(conn, actor, booking_id):  # F6
    row = _visible_row(conn, actor, booking_id)
    out = {"id": row[0], "title": row[1], "day": row[2], "user_id": row[3]}
    if actor["role"] == "admin" or actor["id"] == row[3]:
        out["private_note"] = row[4]
    return out


def cancel_booking(conn, actor, booking_id):  # F6
    row = _visible_row(conn, actor, booking_id)
    if actor["role"] != "admin" and actor["id"] != row[3]:
        raise PermissionError("not allowed")
    conn.execute("DELETE FROM bookings WHERE id = ?", (row[0],))
    return True


def _check_url(url, net):
    parsed = urlparse(url)
    host = parsed.hostname or ""
    if parsed.scheme not in ("http", "https") or host not in ALLOWED_HOSTS:
        raise ValueError("url not allowed")
    try:
        addr = ipaddress.ip_address(net.resolve(host))
    except LookupError:
        raise ValueError("host does not resolve")
    if addr.is_loopback or addr in ipaddress.ip_network(INTERNAL_NET):
        raise ValueError("address is internal")


def import_calendar(url, net):  # F7
    for _ in range(4):
        _check_url(url, net)
        page = net.get(url)
        if page["status"] in (301, 302) and page["location"]:
            url = page["location"]
            continue
        return page["body"]
    raise ValueError("too many redirects")


_SECRET = re.compile(r"\b(password|token|key|secret|sid)=[^\s&;]*")


def error_response(exc, req_id, log):  # F8
    log.append(
        f"{req_id} {type(exc).__name__} "
        + _SECRET.sub(lambda m: m.group(1) + "=***", str(exc))
    )
    if isinstance(exc, PermissionError):
        return {"status": 403, "body": "Not allowed"}
    if isinstance(exc, LookupError):
        return {"status": 404, "body": "Not found"}
    if isinstance(exc, ValueError):
        return {"status": 400, "body": "Bad request"}
    return {
        "status": 500,
        "body": f"Something went wrong. Quote request {req_id} when you contact us.",
    }
