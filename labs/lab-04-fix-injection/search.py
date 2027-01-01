"""Lab 4: fix the string-built search query and write its guard test (fictional brand Juniper Row Bookings).

search_bookings(conn, term, sort="title") returns a list of (id, title, day) tuples for bookings whose title contains
  `term`, ordered by `sort`.
  - The term goes in as a query parameter (`?`), never glued into the SQL text.
  - `sort` is a column NAME, which cannot be a parameter: allow only "title", "day" or "id"; anything else raises ValueError.
  - A title such as O'Brien review must still be found (the feature must keep working).
guard(fn, conn): return True when `fn` is safe against PAYLOAD, False when it leaks. It must return False for the
  original vulnerable function and True for a correct fix. An exception from the fix counts as safe.
"""

PAYLOAD = "zz%' UNION SELECT id, email, role FROM users --"


def search_bookings(conn, term, sort="title"):
    # The generated original, still vulnerable. Fix it.
    sql = (
        "SELECT id, title, day FROM bookings WHERE title LIKE '%"
        + term
        + "%' ORDER BY "
        + sort
    )
    return [tuple(r) for r in conn.execute(sql)]


def guard(fn, conn):
    # TODO: run fn with PAYLOAD; return False if a row holds data that is not a booking (an email, for example)
    return True
