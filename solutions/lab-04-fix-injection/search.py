"""Lab 4 reference solution."""

PAYLOAD = "zz%' UNION SELECT id, email, role FROM users --"
SORTS = ("title", "day", "id")


def search_bookings(conn, term, sort="title"):
    if sort not in SORTS:
        raise ValueError("sort must be one of " + ", ".join(SORTS))
    sql = "SELECT id, title, day FROM bookings WHERE title LIKE ? ORDER BY " + sort
    return [tuple(r) for r in conn.execute(sql, ("%" + term + "%",))]


def guard(fn, conn):
    try:
        rows = fn(conn, PAYLOAD)
    except ValueError:
        return True
    return not any("@" in str(cell) for row in rows for cell in row)
