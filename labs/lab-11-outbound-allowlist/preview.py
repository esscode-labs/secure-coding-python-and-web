"""Lab 11: outbound requests on an allowlist (fictional brand Juniper Row Bookings). `net` is the pretend network from
labapp.fakenet: net.resolve(host) gives an address, net.get(url) fetches ONE hop, net.requested lists what was fetched.

fetch_preview(url, net) returns the body text of the page, or raises ValueError when the request is not allowed.
  - Only http and https URLs. Read the host with urllib.parse (the host of http://rooms.lab.test@192.0.2.130/ is 192.0.2.130).
  - The host must be in ALLOWED_HOSTS, AND the address it resolves to must not be loopback and must not sit in the
    internal network INTERNAL_NET. Check the address, because a name can point inside.
  - Redirects are followed by hand, at most 3 hops, and EVERY hop goes through the same checks BEFORE it is fetched.
  - A blocked target must never appear in net.requested.
guard(fn): return True when none of the URLs in ATTACKS ever reaches the internal pages (no internal URL in net.requested);
  False when one does. It must return False for the original below and True for a correct fix.
"""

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


def fetch_preview(url, net):
    # The generated original, still vulnerable. Fix it.
    for _ in range(5):
        page = net.get(url)
        if page["status"] in (301, 302) and page["location"]:
            url = page["location"]
            continue
        return page["body"]
    raise ValueError("too many redirects")


def guard(fn):
    # TODO: for each url in ATTACKS make a fresh labapp.fakenet.Net(), call fn(url, net) (a ValueError is a refusal), and
    # return False when net.requested holds an internal address or host: intranet.lab.test, 192.0.2.130, localhost, cdn.lab.test
    return True
