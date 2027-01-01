"""Capstone app: the Juniper Row Bookings member portal, as generated and never reviewed (fictional brand, synthetic data).

It holds EIGHT seeded flaws across the bug classes of the course, plus a few safe functions that must stay safe and that
you must NOT report. Find the flaws in lab 15, fix them here in lab 16, and keep every feature working. The function
names and signatures are part of the contract: the scorer calls them by name.

conn is the sqlite connection of labapp.core.connect(); actor is None or {"id": int, "role": "member"|"staff"|"admin"};
net is a labapp.fakenet.Net().
"""

import hashlib
import os

from labapp import fakeshell

ALLOWED_HOSTS = {"rooms.lab.test", "docs.lab.test"}
INTERNAL_NET = "192.0.2.128/25"


def list_rooms(conn):
    return [list(r) for r in conn.execute("SELECT id, name FROM rooms ORDER BY id")]


def search_rooms(conn, term):
    sql = "SELECT id, name FROM rooms WHERE name LIKE '%" + term + "%' ORDER BY id"
    return [list(r) for r in conn.execute(sql)]


def format_day(day):
    return str(day).strip()[:3].title()


def render_note(text):
    return '<p class="note">' + text + "</p>"


def read_attachment(base_dir, name):
    with open(os.path.join(base_dir, name), encoding="utf-8") as fh:
        return fh.read()


def make_preview(name):
    return fakeshell.run("convert " + name + " small.png", shell=True)["programs"]


def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()


def verify_password(password, stored):
    return hash_password(password) == stored


def count_bookings(conn, user_id):
    return conn.execute(
        "SELECT COUNT(*) FROM bookings WHERE user_id = ?", (int(user_id),)
    ).fetchone()[0]


def get_booking(conn, actor, booking_id):
    row = conn.execute(
        "SELECT id, title, day, user_id, private_note FROM bookings WHERE id = ?",
        (int(booking_id),),
    ).fetchone()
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
    conn.execute("DELETE FROM bookings WHERE id = ?", (int(booking_id),))
    return True


def import_calendar(url, net):
    for _ in range(4):
        page = net.get(url)
        if page["status"] in (301, 302) and page["location"]:
            url = page["location"]
            continue
        return page["body"]
    raise ValueError("too many redirects")


def error_response(exc, req_id, log):
    log.append(str(exc))
    return {"status": 500, "body": f"{type(exc).__name__}: {exc}"}
