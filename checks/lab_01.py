"""Lab 1: the scope rule and the route summary."""

from labapp import app

from .lib import need
from .vlib import call, student_fn

IN = [
    "localhost",
    "127.0.0.1",
    "192.0.2.7",
    "192.0.2.255",
    "rooms.lab.test",
    "http://localhost:8000/rooms",
    "https://docs.lab.test/x?y=1",
]
OUT = [
    "example.com",
    "localhost.evil.test",
    "127.0.0.1.example.com",
    "http://localhost@example.test/",
    "192.0.2.999",
    "192.0.2.300",
    "2130706433",
    "lab.test",
    "evil-lab.test",
    "",
]


def check(d):
    scope = student_fn(d, "tour.py", "in_scope")
    risky = student_fn(d, "tour.py", "risky_routes")
    for t in IN:
        need(
            call(scope, t) is True,
            f"in_scope({t!r}) should be True",
            "localhost, 127.0.0.1, 192.0.2.N and names ending in .lab.test are in scope",
        )
    for t in OUT:
        need(
            call(scope, t) is False,
            f"in_scope({t!r}) should be False",
            "parse the HOST with urllib.parse and compare the whole host, not a piece of the text",
        )
    got = call(risky, app.ROUTES)
    want = sorted(
        f"{r['method']} {r['path']}"
        for r in app.ROUTES
        if r["writes"] and not r["auth"]
    )
    need(
        got == want,
        f"risky_routes returned {got}",
        "keep routes with writes True and auth False, as 'METHOD path', sorted",
    )
    need(call(risky, []) == [], "risky_routes([]) should be []", "")
