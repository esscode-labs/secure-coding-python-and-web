"""Lab 11: outbound allowlist with redirect re-validation."""

from labapp import vulnerable
from labapp.fakenet import Net

from .lib import need
from .vlib import call, raises, student_fn

INTERNAL = (
    "intranet.lab.test",
    "192.0.2.130",
    "localhost",
    "cdn.lab.test",
    "127.0.0.1",
)


def check(d):
    fetch = student_fn(d, "preview.py", "fetch_preview")
    guard = student_fn(d, "preview.py", "guard")
    need(
        call(fetch, "http://rooms.lab.test/floor-plan", Net()).startswith("Floor plan"),
        "a good page was refused",
        "an allowlisted host with a public address must work",
    )
    need(
        call(fetch, "https://rooms.lab.test/floor-plan", Net()).startswith(
            "Floor plan"
        ),
        "https was refused",
        "",
    )
    net = Net()
    need(
        call(fetch, "http://docs.lab.test/hop", net).startswith("Floor plan"),
        "a redirect between allowed hosts was refused",
        "follow redirects by hand and validate each target",
    )
    need(
        net.requested
        == ["http://docs.lab.test/hop", "http://rooms.lab.test/floor-plan"],
        f"requests were {net.requested}",
        "fetch each allowed hop once",
    )
    for url in (
        "http://intranet.lab.test/admin",
        "http://docs.lab.test/go",
        "http://cdn.lab.test/x",
        "http://localhost/admin",
        "http://127.0.0.1/admin",
        "http://192.0.2.130/admin",
        "http://rooms.lab.test@192.0.2.130/admin",
        "file:///etc/passwd",
        "ftp://rooms.lab.test/x",
        "",
    ):
        net = Net()
        need(
            raises(fetch, ValueError, url, net),
            f"{url!r} was not refused with ValueError",
            "check scheme, host allowlist and resolved address before every fetch",
        )
        need(
            not any(h in u for u in net.requested for h in INTERNAL),
            f"an internal page was fetched for {url!r}: {net.requested}",
            "validate BEFORE net.get, on every hop",
        )
    need(
        call(guard, vulnerable.fetch_preview) is False,
        "your guard returned True for the vulnerable original",
        "a guard must FAIL on the original: run the attack urls against a fresh Net() and read net.requested",
    )
    need(
        call(guard, fetch) is True,
        "your guard returned False for your fixed function",
        "a ValueError is a refusal and counts as safe",
    )
