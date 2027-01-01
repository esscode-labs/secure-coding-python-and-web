"""Lab 9: object-level checks and the role matrix."""

from labapp import vulnerable
from labapp.core import connect

from .lib import need
from .vlib import ACTORS, call, raises, student_fn

GONE = LookupError
DENIED = PermissionError


def check(d):
    get = student_fn(d, "bookings.py", "get_booking")
    cancel = student_fn(d, "bookings.py", "cancel_booking")
    lst = student_fn(d, "bookings.py", "list_bookings")
    guard = student_fn(d, "bookings.py", "guard")
    ana, ben, sam, priya = (ACTORS[n] for n in ("ana", "ben", "sam", "priya"))
    conn = connect()
    own = call(get, conn, ana, 1)
    need(
        own["title"] == "Design sync"
        and own.get("private_note") == "budget talk, synthetic",
        "the owner must see the booking and its private note",
        "",
    )
    need(
        "private_note" in call(get, conn, priya, 1),
        "an admin must see the private note",
        "",
    )
    staff = call(get, conn, sam, 1)
    need(
        staff["title"] == "Design sync" and "private_note" not in staff,
        "staff read the booking but never see the private note",
        "omit private_note unless the actor is the owner or an admin",
    )
    need(
        raises(get, GONE, conn, ben, 1),
        "Ben could read Ana's booking",
        "a member may read only own bookings; raise LookupError so the id looks unknown",
    )
    need(
        raises(get, GONE, conn, ben, 999),
        "a missing booking must raise LookupError",
        "",
    )
    need(
        raises(get, DENIED, conn, None, 1),
        "an anonymous caller was served",
        "actor None raises PermissionError",
    )
    need(
        raises(cancel, GONE, conn, ben, 1),
        "Ben could cancel Ana's booking",
        "check ownership before the DELETE",
    )
    need(
        raises(cancel, DENIED, conn, sam, 1),
        "staff could cancel: only the owner and admins may",
        "raise PermissionError",
    )
    need(raises(cancel, DENIED, conn, None, 1), "an anonymous caller could cancel", "")
    need(
        conn.execute("SELECT COUNT(*) FROM bookings").fetchone()[0] == 5,
        "a refused cancel still deleted something",
        "refuse BEFORE the DELETE",
    )
    need(
        call(cancel, conn, ana, 1) is True and call(cancel, conn, priya, 2) is True,
        "the owner and an admin must be able to cancel",
        "",
    )
    need(
        conn.execute("SELECT COUNT(*) FROM bookings").fetchone()[0] == 3,
        "cancel did not delete exactly the asked booking",
        "",
    )
    conn = connect()
    need(
        [b["id"] for b in call(lst, conn, ben)] == [2, 3],
        "a member's list must hold only own bookings",
        "filter by user_id for members",
    )
    need(
        len(call(lst, conn, sam)) == 5
        and all(
            "private_note" not in b or b["user_id"] == 3 for b in call(lst, conn, sam)
        ),
        "staff see all bookings without private notes",
        "",
    )
    need(
        raises(lst, DENIED, conn, None),
        "list_bookings must refuse an anonymous caller",
        "",
    )
    need(
        call(guard, vulnerable.get_booking, vulnerable.cancel_booking, connect())
        is False,
        "your guard returned True for the vulnerable originals",
        "a guard must FAIL on the originals: Ben (id 2, member) reading or cancelling booking 1 must succeed there",
    )
    need(
        call(guard, get, cancel, connect()) is True,
        "your guard returned False for your fixed functions",
        "a refusal (LookupError or PermissionError) counts as safe",
    )
