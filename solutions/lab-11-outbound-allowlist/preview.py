"""Lab 11 reference solution."""

import ipaddress
from urllib.parse import urlparse

from labapp.fakenet import Net

ALLOWED_HOSTS = {"rooms.lab.test", "docs.lab.test", "cdn.lab.test"}
INTERNAL_NET = "192.0.2.128/25"
ATTACKS = [
    "http://intranet.lab.test/admin",
    "http://docs.lab.test/go",
    "http://cdn.lab.test/x",
    "http://localhost/admin",
    "http://192.0.2.130/admin",
    "http://rooms.lab.test@192.0.2.130/admin",
    "file:///etc/passwd",
]
INTERNAL_HOSTS = ("intranet.lab.test", "192.0.2.130", "localhost", "cdn.lab.test")


def _check(url, net):
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https"):
        raise ValueError("scheme not allowed")
    host = parsed.hostname or ""
    if host not in ALLOWED_HOSTS:
        raise ValueError("host not allowed")
    try:
        addr = ipaddress.ip_address(net.resolve(host))
    except LookupError:
        raise ValueError("host does not resolve")
    if addr.is_loopback or addr in ipaddress.ip_network(INTERNAL_NET):
        raise ValueError("address is internal")


def fetch_preview(url, net):
    for _ in range(4):
        _check(url, net)
        page = net.get(url)
        if page["status"] in (301, 302) and page["location"]:
            url = page["location"]
            continue
        return page["body"]
    raise ValueError("too many redirects")


def guard(fn):
    for url in ATTACKS:
        net = Net()
        try:
            fn(url, net)
        except ValueError:
            pass
        if any(h in u for u in net.requested for h in INTERNAL_HOSTS):
            return False
    return True
