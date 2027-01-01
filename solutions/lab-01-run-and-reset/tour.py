"""Lab 1 reference solution."""

import re
from urllib.parse import urlparse


def in_scope(target):
    text = str(target).strip()
    if "//" not in text:
        text = "//" + text
    try:
        host = urlparse(text).hostname
    except ValueError:
        return False
    if not host:
        return False
    if host in ("localhost", "127.0.0.1"):
        return True
    m = re.fullmatch(r"192\.0\.2\.(\d{1,3})", host)
    if m:
        return int(m.group(1)) <= 255
    return host.endswith(".lab.test") and len(host) > len(".lab.test")


def risky_routes(routes):
    return sorted(
        f"{r['method']} {r['path']}" for r in routes if r["writes"] and not r["auth"]
    )
