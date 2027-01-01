"""python -m labapp routes | call METHOD PATH [--user ID] [--query k=v&k=v] [--body JSON] | reset

There is no server: `call` runs one request against an in-memory database seeded from data/seed.json, in this process,
and prints the answer. Every command starts from a clean copy, so `reset` is automatic and nothing is stored on disk."""

import json
import sys
from urllib.parse import parse_qsl

from . import app
from .core import ROOT, connect

FILES = str(ROOT / "data" / "attachments")


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd = argv[0]
    if cmd == "routes":
        for r in app.ROUTES:
            login = "yes" if r["auth"] else "no"
            writes = "yes" if r["writes"] else "no"
            print(f"{r['method']:5} {r['path']:24} login={login} writes={writes}")
        return 0
    if cmd == "reset":
        connect()
        print(
            "reset: every command starts from a fresh seeded database; nothing is stored on disk"
        )
        return 0
    if cmd == "call" and len(argv) >= 3:
        user, body, query = None, None, {}
        rest = argv[3:]
        while rest:
            flag = rest.pop(0)
            if flag == "--user":
                user = int(rest.pop(0))
            elif flag == "--body":
                body = json.loads(rest.pop(0))
            elif flag == "--query":
                query.update(dict(parse_qsl(rest.pop(0))))
        print(
            app.to_text(
                app.handle(connect(), argv[1], argv[2], query, user, body, FILES)
            )
        )
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
