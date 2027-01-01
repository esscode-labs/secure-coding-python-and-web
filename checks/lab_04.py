"""Lab 4: the fixed search keeps working, refuses the payload, and the student's guard tells the two apart."""

from labapp import vulnerable
from labapp.core import connect

from .lib import need
from .vlib import call, raises, student_fn

PAYLOAD = "zz%' UNION SELECT id, email, role FROM users --"


def rows_of(fn, *args):
    return [tuple(r) for r in call(fn, connect(), *args)]


def check(d):
    fn = student_fn(d, "search.py", "search_bookings")
    guard = student_fn(d, "search.py", "guard")
    rows = rows_of(fn, "sync")
    need(
        rows == [(1, "Design sync", "Mon")],
        f"searching sync returned {rows}",
        "the feature must keep working",
    )
    rows = rows_of(fn, "O'Brien")
    need(
        rows == [(2, "O'Brien review", "Tue")],
        f"searching O'Brien returned {rows}",
        "an apostrophe is ordinary text: pass the value as a query parameter",
    )
    rows = rows_of(fn, "", "day")
    need(
        len(rows) == 5 and [r[2] for r in rows] == sorted(r[2] for r in rows),
        "sort=day did not sort",
        "keep the allowlisted column in the ORDER BY",
    )
    leaked = (
        rows_of(fn, PAYLOAD) if not raises(fn, ValueError, connect(), PAYLOAD) else []
    )
    need(
        not any("@" in str(c) for r in leaked for c in r),
        "the payload still pulls user emails into the result",
        "the term must be a ? parameter, never part of the SQL string",
    )
    need(
        raises(fn, ValueError, connect(), "", "id; DROP TABLE users"),
        "an unknown sort column was accepted",
        "a column name cannot be a parameter: allow only title, day or id and raise ValueError otherwise",
    )
    need(
        call(guard, vulnerable.search_bookings, connect()) is False,
        "your guard returned True for the vulnerable original",
        "a guard must FAIL (return False) on the original: run the payload and look for email addresses in the rows",
    )
    need(
        call(guard, fn, connect()) is True,
        "your guard returned False for your fixed function",
        "a guard must pass (return True) when the function is safe; an exception from the fix counts as safe",
    )
