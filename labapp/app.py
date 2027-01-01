"""The lab app routes: a table (ROUTES) and one dispatcher (handle). It calls the vulnerable originals on purpose.
No socket is opened here: a "request" is a function call on an in-memory database."""

import json

from . import vulnerable as v
from .fakenet import Net

ROUTES = [
    {"method": "GET", "path": "/rooms", "auth": False, "writes": False},
    {"method": "GET", "path": "/search", "auth": False, "writes": False},
    {"method": "GET", "path": "/card", "auth": False, "writes": False},
    {"method": "GET", "path": "/files", "auth": False, "writes": False},
    {"method": "POST", "path": "/thumb", "auth": False, "writes": True},
    {"method": "GET", "path": "/preview", "auth": False, "writes": False},
    {"method": "GET", "path": "/bookings/<id>", "auth": True, "writes": False},
    {"method": "POST", "path": "/bookings/<id>/cancel", "auth": True, "writes": True},
    {"method": "POST", "path": "/login", "auth": False, "writes": True},
    {"method": "GET", "path": "/redirect", "auth": False, "writes": False},
    {"method": "POST", "path": "/settings", "auth": False, "writes": True},
]

ROLES = {1: "member", 2: "member", 3: "staff", 4: "admin"}


def _actor(user):
    return None if user is None else {"id": user, "role": ROLES.get(user, "member")}


def handle(conn, method, path, query, user, body, files_dir):
    """Returns {"status": int, "body": ...}."""
    try:
        if (method, path) == ("GET", "/rooms"):
            return {
                "status": 200,
                "body": [
                    list(r) for r in conn.execute("SELECT id, name, seats FROM rooms")
                ],
            }
        if (method, path) == ("GET", "/search"):
            rows = v.search_bookings(
                conn, query.get("q", ""), query.get("sort", "title")
            )
            return {"status": 200, "body": rows}
        if (method, path) == ("GET", "/card"):
            return {"status": 200, "body": v.render_title(query.get("title", ""))}
        if (method, path) == ("GET", "/files"):
            return {
                "status": 200,
                "body": v.read_attachment(files_dir, query.get("name", "")),
            }
        if (method, path) == ("POST", "/thumb"):
            return {
                "status": 200,
                "body": {"ran": v.make_thumbnail((body or {}).get("name", ""))},
            }
        if (method, path) == ("GET", "/preview"):
            return {"status": 200, "body": v.fetch_preview(query.get("url", ""), Net())}
        if (method, path) == ("GET", "/redirect"):
            return {"status": 302, "body": v.redirect_target(query.get("next", ""))}
        if (method, path) == ("POST", "/settings"):
            return {
                "status": 200,
                "body": v.load_prefs(json.dumps(body or {}).encode()),
            }
        if path.startswith("/bookings/"):
            if user is None:
                return {"status": 401, "body": "login required"}
            parts = path.split("/")
            if method == "GET" and len(parts) == 3:
                return {
                    "status": 200,
                    "body": v.get_booking(conn, _actor(user), parts[2]),
                }
            if method == "POST" and len(parts) == 4 and parts[3] == "cancel":
                return {
                    "status": 200,
                    "body": v.cancel_booking(conn, _actor(user), parts[2]),
                }
        if (method, path) == ("POST", "/login"):
            return {"status": 200, "body": v.new_session_id()}
    except (
        Exception
    ) as e:  # the lab shows the raw failure on purpose: that is lesson 13
        return {"status": 500, "body": f"{type(e).__name__}: {e}"}
    return {"status": 404, "body": "no such route"}


def to_text(resp):
    return f"{resp['status']} " + json.dumps(resp["body"])
