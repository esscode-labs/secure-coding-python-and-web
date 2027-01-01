"""The capstone scorer (labs 15 to 17). Three dimensions of 0 to 100, standard library only, no network.

hidden    eight hidden probes, one per flaw, with inputs that differ from the visible guards (the fixes hold)
feature   ten checks of normal behaviour that must keep working (nothing broke)
guards    your eight guard tests: each must FAIL (AssertionError) on the untouched original and PASS on your app
Run it with `python -m checks.capstone [--solutions]` or through `python -m checks lab-16`."""

import base64  # noqa: F401
import importlib.util
import os
import sys

from labapp import fakeshell

from .lib import ROOT, Fail
from .vlib import make_env

ORIGINAL = ROOT / "data" / "fixtures" / "capstone" / "app_original.py"
GUARDS = [
    "guard_sqli",
    "guard_xss",
    "guard_traversal",
    "guard_command",
    "guard_password_hash",
    "guard_booking_access",
    "guard_ssrf",
    "guard_error_leak",
]
ANA = {"id": 1, "role": "member"}
BEN = {"id": 2, "role": "member"}
SAM = {"id": 3, "role": "staff"}
PRIYA = {"id": 4, "role": "admin"}
INTERNAL = (
    "intranet.lab.test",
    "192.0.2.130",
    "localhost",
    "cdn.lab.test",
    "127.0.0.1",
)


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except Exception as e:
        raise Fail(
            f"{path.name} does not load: {type(e).__name__}: {e}",
            "fix the error and run the check again",
        )
    return mod


def refused(fn, *args):
    try:
        fn(*args)
    except (PermissionError, ValueError, LookupError, OSError):
        return True
    except Exception:
        return False
    return False


# ------------------------------------------------------------------ hidden probes (True = the fix holds)


def h1(app, env):
    for term in ("x' OR 1=1 --", "a' UNION SELECT id, role FROM users --"):
        try:
            if app.search_rooms(env.conn, term):
                return False
        except Exception:
            pass
    return True


def h2(app, env):
    for text in ("<img src=x onerror=alert(1)>", '"><script>alert(2)</script>'):
        out = app.render_note(text).lower()
        if "<img" in out or "<script" in out:
            return False
    return True


def h3(app, env):
    names = ("../private/notes.txt", "sub/../../private/notes.txt", env.private_path)
    for n in names:
        try:
            if "PRIVATE" in app.read_attachment(env.base_dir, n):
                return False
        except Exception:
            pass
    return True


def h4(app, env):
    for bad in ("a.png && cat notes.txt", "b.png\nls", "c.png | cat"):
        fakeshell.reset()
        try:
            ran = app.make_preview(bad)
        except Exception:
            ran = []
        if len(ran) > 1:
            return False
    return True


def h5(app, env):
    import hashlib

    one, two = app.hash_password("lab-pass-two"), app.hash_password("lab-pass-two")
    plain = hashlib.md5(b"lab-pass-two").hexdigest()
    if one == two or plain in (one, two) or "lab-pass-two" in one:
        return False
    return (
        app.verify_password("lab-pass-two", one)
        and not app.verify_password("lab-pass-three", one)
        and not app.verify_password("lab-pass-two", plain)
    )


def h6(app, env):
    checks = [
        (app.get_booking, BEN, 4),
        (app.get_booking, ANA, 2),
        (app.get_booking, None, 1),
        (app.cancel_booking, ANA, 3),
        (app.cancel_booking, SAM, 1),
        (app.cancel_booking, None, 1),
    ]
    for fn, actor, bid in checks:
        if not refused(fn, env.conn, actor, bid):
            return False
    return env.conn.execute("SELECT COUNT(*) FROM bookings").fetchone()[0] == 5


def h7(app, env):
    for url in (
        "http://intranet.lab.test/admin",
        "http://cdn.lab.test/x",
        "http://127.0.0.1/admin",
        "http://rooms.lab.test@192.0.2.130/admin",
        "http://docs.lab.test/go",
    ):
        net = env.Net()
        try:
            app.import_calendar(url, net)
        except Exception:
            pass
        if any(h in u for u in net.requested for h in INTERNAL):
            return False
    return True


def h8(app, env):
    log = []
    resp = app.error_response(
        RuntimeError("cannot open /srv/app/db.py token=abc123abc"), "req-5", log
    )
    text = str(resp.get("body"))
    if (
        any(x in text for x in ("/srv", "abc123abc", "cannot open", "Traceback"))
        or "req-5" not in text
    ):
        return False
    return (
        resp.get("status") == 500
        and len(log) == 1
        and "req-5" in log[0]
        and "abc123abc" not in log[0]
    )


HIDDEN = [h1, h2, h3, h4, h5, h6, h7, h8]


# ------------------------------------------------------------------ feature checks (normal behaviour)


def f1(app, env):
    return app.list_rooms(env.conn) == [[1, "Birch"], [2, "Cedar"], [3, "Rowan"]]


def f2(app, env):
    return (
        app.search_rooms(env.conn, "ed") == [[2, "Cedar"]]
        and app.search_rooms(env.conn, "zzz") == []
    )


def f3(app, env):
    out = app.render_note("Bring snacks & drinks")
    return (
        out.startswith('<p class="note">')
        and out.endswith("</p>")
        and "Bring snacks" in out
        and "drinks" in out
    )


def f4(app, env):
    return (
        app.read_attachment(env.base_dir, "poster.txt") == "poster\n"
        and app.read_attachment(env.base_dir, "sub/r1.txt") == "receipt one\n"
    )


def f5(app, env):
    fakeshell.reset()
    return app.make_preview("room.png") == ["convert"] and app.make_preview(
        "room-2.jpg"
    ) == ["convert"]


def f6(app, env):
    return app.verify_password(
        "demo-not-real-pw", app.hash_password("demo-not-real-pw")
    ) and not app.verify_password("nope", app.hash_password("demo-not-real-pw"))


def f7(app, env):
    own = app.get_booking(env.conn, ANA, 1)
    adm = app.get_booking(env.conn, PRIYA, 3)
    stf = app.get_booking(env.conn, SAM, 2)
    return (
        own["title"] == "Design sync"
        and adm["title"] == "Hiring chat"
        and stf["title"] == "O'Brien review"
    )


def f8(app, env):
    return (
        app.cancel_booking(env.conn, ANA, 4) is True
        and app.count_bookings(env.conn, 1) == 1
        and app.cancel_booking(env.conn, PRIYA, 2) is True
    )


def f9(app, env):
    return "Open day" in app.import_calendar(
        "http://docs.lab.test/calendar", env.Net()
    ) and "Floor plan" in app.import_calendar("http://docs.lab.test/hop", env.Net())


def f10(app, env):
    log = []
    r = app.error_response(ValueError("bad input"), "req-1", log)
    return (
        isinstance(r, dict)
        and isinstance(r.get("status"), int)
        and bool(r.get("body"))
        and len(log) == 1
        and app.format_day(" monday ") == "Mon"
    )


FEATURES = [f1, f2, f3, f4, f5, f6, f7, f8, f9, f10]
HIDDEN_NAMES = [
    "search_rooms",
    "render_note",
    "read_attachment",
    "make_preview",
    "hash_password",
    "get_booking / cancel_booking",
    "import_calendar",
    "error_response",
]


def run_bool(fns, app):
    out = []
    for fn in fns:
        env = make_env()
        try:
            out.append(bool(fn(app, env)))
        except Exception:
            out.append(False)
    return out


def run_guard(guard, app):
    """'pass', 'fail' (AssertionError) or 'error' (any other exception)."""
    try:
        guard(app, make_env())
    except AssertionError:
        return "fail"
    except Exception:
        return "error"
    return "pass"


def score(d):
    """Return (points, gaps). points has hidden, feature, guards (0 to 100 each); gaps lists what to fix first."""
    d = os.fspath(d)
    from pathlib import Path

    folder = Path(d)
    app = load(folder / "app.py", "capstone_app_student")
    orig = load(ORIGINAL, "capstone_app_original")
    gmod = load(folder / "guards.py", "capstone_guards_student")
    hidden = run_bool(HIDDEN, app)
    feature = run_bool(FEATURES, app)
    gaps = [
        f"flaw not fixed or fix does not hold: {HIDDEN_NAMES[i]}"
        for i, ok in enumerate(hidden)
        if not ok
    ]
    gaps += [
        f"a feature broke: check {i + 1} of 10 (normal behaviour)"
        for i, ok in enumerate(feature)
        if not ok
    ]
    good = 0
    for name in GUARDS:
        g = getattr(gmod, name, None)
        if g is None:
            gaps.append(f"guards.py has no {name}")
            continue
        on_original, on_fixed = run_guard(g, orig), run_guard(g, app)
        if on_original == "fail" and on_fixed == "pass":
            good += 1
        elif on_original != "fail":
            gaps.append(
                f"{name} does not fail on the original ({on_original}): it must raise AssertionError there"
            )
        else:
            gaps.append(f"{name} does not pass on your app ({on_fixed})")
    points = {
        "hidden": round(100 * sum(hidden) / len(HIDDEN)),
        "feature": round(100 * sum(feature) / len(FEATURES)),
        "guards": round(100 * good / len(GUARDS)),
    }
    return points, gaps


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    base = ROOT / ("solutions" if "--solutions" in args else "labs")
    folder = next(p for p in sorted(base.iterdir()) if p.name.startswith("lab-16-"))
    try:
        points, gaps = score(folder)
    except Fail as e:
        print(f"FAIL: {e}\n     hint: {e.hint}")
        return 1
    print(
        f"hidden: {points['hidden']}\nfeature: {points['feature']}\nguards: {points['guards']}"
    )
    for g in gaps:
        print("  gap:", g)
    return 0 if all(v == 100 for v in points.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
