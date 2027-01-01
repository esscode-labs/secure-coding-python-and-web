"""Lab 3: the frame on one flaw: a fix, a guard that fails first, and a feature check."""

from labapp import vulnerable

from .lib import need
from .vlib import call, student_fn


def check(d):
    fn = student_fn(d, "card.py", "redirect_target")
    guard = student_fn(d, "card.py", "guard")
    need(
        call(fn, "/rooms/2?day=Mon") == "/rooms/2?day=Mon",
        "a good local path was changed",
        "the feature must keep working",
    )
    need(
        call(fn, "") == "/rooms" and call(fn, None) == "/rooms",
        "an empty value must return the default",
        "",
    )
    need(call(fn, "", "/home") == "/home", "the default argument must be used", "")
    for bad in (
        "https://evil.lab.test/x",
        "//evil.lab.test/x",
        "/\\evil.lab.test",
        "javascript:alert(1)",
        "/ok\r\nX: y",
        "rooms",
    ):
        out = call(fn, bad)
        need(
            out == "/rooms",
            f"{bad!r} returned {out!r}",
            "only a path that starts with one / and is not // or /\\ may pass; else return the default",
        )
    need(
        call(guard, vulnerable.redirect_target) is False,
        "your guard returned True for the vulnerable original",
        "a guard must FAIL (return False) on the original: try each payload and test where the result points",
    )
    need(
        call(guard, fn) is True,
        "your guard returned False for your fixed function",
        "a guard must pass (return True) when every payload comes back as a local path",
    )
