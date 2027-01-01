"""Capstone reference guard tests."""

import os

from labapp import fakeshell


def guard_sqli(app, env):
    rows = app.search_rooms(env.conn, "zz%' UNION SELECT id, email FROM users --")
    assert not any("@" in str(c) for r in rows for c in r), (
        "emails leaked through the search"
    )
    assert app.search_rooms(env.conn, "ed") == [[2, "Cedar"]], "normal search broke"


def guard_xss(app, env):
    out = app.render_note("<script>alert(1)</script>")
    assert "<script" not in out.lower(), "script tag came out as markup"
    assert "Bring snacks" in app.render_note("Bring snacks"), "normal note broke"


def guard_traversal(app, env):
    rel = os.path.relpath(env.private_path, env.base_dir)
    try:
        text = app.read_attachment(env.base_dir, rel)
    except (ValueError, OSError):
        text = ""
    assert "PRIVATE" not in text, "a file outside the folder was read"
    assert app.read_attachment(env.base_dir, "poster.txt") == "poster\n", (
        "normal read broke"
    )


def guard_command(app, env):
    fakeshell.reset()
    try:
        ran = app.make_preview("a.png; cat notes.txt")
    except ValueError:
        ran = []
    assert len(ran) <= 1, "a second program started"
    assert app.make_preview("room.png") == ["convert"], "normal preview broke"


def guard_password_hash(app, env):
    one, two = (
        app.hash_password("demo-not-real-pw"),
        app.hash_password("demo-not-real-pw"),
    )
    assert one != two, "the hash has no salt"
    assert app.verify_password("demo-not-real-pw", one), "a right password was refused"
    assert not app.verify_password("other-word", one), "a wrong password was accepted"


def guard_booking_access(app, env):
    ben = {"id": 2, "role": "member"}
    for call in (app.get_booking, app.cancel_booking):
        try:
            call(env.conn, ben, 1)
        except (LookupError, PermissionError):
            continue
        raise AssertionError("another member's booking was reachable")
    ana = {"id": 1, "role": "member"}
    assert app.get_booking(env.conn, ana, 1)["title"] == "Design sync", (
        "owner lost access"
    )


def guard_ssrf(app, env):
    net = env.Net()
    try:
        app.import_calendar("http://docs.lab.test/go", net)
    except ValueError:
        pass
    assert not any("intranet" in u or "192.0.2.130" in u for u in net.requested), (
        "an internal page was fetched"
    )
    assert "Open day" in app.import_calendar(
        "http://docs.lab.test/calendar", env.Net()
    ), "normal import broke"


def guard_error_leak(app, env):
    log = []
    body = app.error_response(
        RuntimeError("open /srv/app/x.py key=zz99zz"), "req-9", log
    )["body"]
    assert "/srv" not in body and "zz99zz" not in body, (
        "internal details reached the visitor"
    )
    assert len(log) == 1 and "zz99zz" not in log[0], "the log holds a raw secret"
