"""A pretend network for the outbound lab. No socket is ever opened: names and pages come from data/fakenet.json.

Net().resolve(host)  -> an address string (raises LookupError for an unknown name)
Net().get(url)       -> {"status": int, "location": str or None, "body": str}; one hop only, redirects are NOT followed
Net().requested      -> the list of URLs that were fetched, in order (what a guard test inspects)"""

import json
from urllib.parse import urlparse

from .core import ROOT


class Net:
    def __init__(self):
        data = json.loads((ROOT / "data" / "fakenet.json").read_text(encoding="utf-8"))
        self.hosts = data["hosts"]
        self.pages = data["pages"]
        self.requested = []

    def resolve(self, host):
        if host in self.hosts:
            return self.hosts[host]
        try:
            int(host.split(".")[0])
            return host  # an address written as digits resolves to itself
        except ValueError:
            raise LookupError(f"unknown host {host}")

    def get(self, url):
        self.requested.append(url)
        page = self.pages.get(url)
        if page is None:
            return {"status": 404, "location": None, "body": ""}
        return {
            "status": page["status"],
            "location": page.get("location"),
            "body": page.get("body", ""),
        }


def host_of(url):
    return urlparse(url).hostname or ""
