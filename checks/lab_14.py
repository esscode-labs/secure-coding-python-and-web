"""Lab 14: settings audit, pin audit, and a guard that must notice a broken audit."""

from .lib import load_module, need
from .vlib import call, student_fn

ADVISORIES = {
    "roomgrid": {"id": "LAB-ADV-1", "fixed_in": "2.10.0"},
    "shelfparse": {"id": "LAB-ADV-2", "fixed_in": "1.4.2"},
}
REQS = """# Juniper Row lab requirements (invented packages)
roomgrid==2.9.0
shelfparse>=1.0
calview
slotpick==3.1.0
--hash=sha256:placeholder

tinycal~=0.4
"""


def check(d):
    settings = student_fn(d, "audit.py", "check_settings")
    pins = student_fn(d, "audit.py", "check_pins")
    guard = student_fn(d, "audit.py", "guard")
    mod = load_module(d, "audit.py")
    need(
        call(settings, mod.SAFE) == [],
        f"the safe settings were flagged: {call(settings, mod.SAFE)}",
        "a safe dict must return []",
    )
    want = [
        "COOKIE_NOT_SECURE",
        "DEBUG_ON",
        "OPEN_HOSTS",
        "SHOW_TRACEBACK",
        "WEAK_SECRET",
    ]
    need(
        call(settings, mod.UNSAFE) == want,
        f"the unsafe settings gave {call(settings, mod.UNSAFE)}",
        f"expected {want}, sorted",
    )
    need(
        call(settings, {**mod.SAFE, "DEBUG": True}) == ["DEBUG_ON"],
        "one bad setting must give exactly its code",
        "",
    )
    need(
        call(settings, {**mod.SAFE, "ALLOWED_HOSTS": []}) == ["OPEN_HOSTS"],
        "an empty host list counts as open",
        "",
    )
    need(
        call(settings, {**mod.SAFE, "SECRET_KEY": "short"}) == ["WEAK_SECRET"],
        "a short secret key must be flagged",
        "",
    )
    got = call(pins, REQS, ADVISORIES)
    want = [
        "UNPINNED calview",
        "UNPINNED shelfparse",
        "UNPINNED tinycal",
        "VULNERABLE roomgrid LAB-ADV-1",
    ]
    need(got == want, f"check_pins gave {got}", f"expected {want}")
    need(
        call(pins, "roomgrid==2.10.0\nshelfparse==1.4.2\n", ADVISORIES) == [],
        "fixed versions must not be flagged",
        "compare versions as tuples of integers: 2.10.0 is newer than 2.9.0",
    )
    need(
        call(guard, lambda s: []) is False,
        "your guard returned True for an audit that finds nothing",
        "a guard must FAIL when the audit is broken: the unsafe dict must produce findings",
    )
    need(
        call(guard, settings) is True,
        "your guard returned False for your own audit",
        "True only when the unsafe dict is flagged and the safe one is clean",
    )
    need(
        call(guard, lambda s: ["X"]) is False,
        "your guard returned True for an audit that flags everything",
        "the safe dict must stay clean",
    )
