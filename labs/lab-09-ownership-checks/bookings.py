"""Lab 9: check the object, not just the login (fictional brand Juniper Row Bookings).

`actor` is None (not logged in) or a dict {"id": int, "role": "member" | "staff" | "admin"}. The role matrix:
  read a booking:   owner, staff, admin        (staff and owner see it; the private_note is shown to owner and admin ONLY)
  cancel a booking: owner, admin
Rules:
  - actor is None: raise PermissionError.
  - a booking that does not exist, or a member asking for somebody else's booking: raise LookupError (same as "not found",
    so a stranger cannot tell which ids exist).
  - a staff member who may read but not cancel: raise PermissionError.
get_booking(conn, actor, booking_id) returns a dict with id, title, day, user_id and (when allowed) private_note.
cancel_booking(conn, actor, booking_id) deletes the booking and returns True.
list_bookings(conn, actor) returns the list of dicts the actor may read (a member sees own bookings; staff and admin see all).
guard(get_fn, cancel_fn, conn): return True when Ben (id 2, member) cannot read or cancel Ana's booking 1; False when he
  can. It must return False for the originals below and True for correct fixes.
"""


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


def guard(get_fn, cancel_fn, conn):
    # TODO: with actor {"id": 2, "role": "member"} try get_fn and cancel_fn on booking 1; return False if either works
    return True
