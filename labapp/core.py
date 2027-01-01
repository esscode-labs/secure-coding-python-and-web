"""Lab app core: a seeded in-memory sqlite database. Every call to connect() returns a fresh copy (that is the reset)."""

import json
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SCHEMA = """
CREATE TABLE users(id INTEGER PRIMARY KEY, email TEXT, name TEXT, role TEXT, note TEXT);
CREATE TABLE rooms(id INTEGER PRIMARY KEY, name TEXT, seats INTEGER);
CREATE TABLE bookings(id INTEGER PRIMARY KEY, room_id INTEGER, user_id INTEGER, title TEXT, day TEXT, private_note TEXT);
"""


def connect():
    seed = json.loads((ROOT / "data" / "seed.json").read_text(encoding="utf-8"))
    conn = sqlite3.connect(":memory:")
    conn.executescript(SCHEMA)
    for table in ("users", "rooms", "bookings"):
        for row in seed[table]:
            cols = ", ".join(row)
            marks = ", ".join("?" for _ in row)
            conn.execute(
                f"INSERT INTO {table}({cols}) VALUES ({marks})", list(row.values())
            )
    conn.commit()
    return conn
