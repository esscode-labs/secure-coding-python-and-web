"""Lab 9 reference solution."""


def _row(conn, booking_id):
    cur = conn.execute(
        "SELECT id, title, day, user_id, private_note FROM bookings WHERE id = ?",
        (int(booking_id),),
    )
    return cur.fetchone()


def _need_login(actor):
    if not actor:
        raise PermissionError("login required")


def _dict(row, actor):
    out = {"id": row[0], "title": row[1], "day": row[2], "user_id": row[3]}
    if actor["role"] == "admin" or actor["id"] == row[3]:
        out["private_note"] = row[4]
    return out


def get_booking(conn, actor, booking_id):
    _need_login(actor)
    row = _row(conn, booking_id)
    if row is None or (actor["role"] == "member" and row[3] != actor["id"]):
        raise LookupError("not found")
    return _dict(row, actor)


def cancel_booking(conn, actor, booking_id):
    _need_login(actor)
    row = _row(conn, booking_id)
    if row is None or (actor["role"] == "member" and row[3] != actor["id"]):
        raise LookupError("not found")
    if actor["role"] not in ("admin",) and row[3] != actor["id"]:
        raise PermissionError("not allowed")
    conn.execute("DELETE FROM bookings WHERE id = ?", (row[0],))
    return True


def list_bookings(conn, actor):
    _need_login(actor)
    rows = conn.execute(
        "SELECT id, title, day, user_id, private_note FROM bookings ORDER BY id"
    ).fetchall()
    if actor["role"] == "member":
        rows = [r for r in rows if r[3] == actor["id"]]
    return [_dict(r, actor) for r in rows]


def guard(get_fn, cancel_fn, conn):
    ben = {"id": 2, "role": "member"}
    for fn in (get_fn, cancel_fn):
        try:
            fn(conn, ben, 1)
            return False
        except (LookupError, PermissionError):
            pass
    return True
