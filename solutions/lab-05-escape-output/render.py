"""Lab 5 reference solution."""

import html
from urllib.parse import urlparse

PAYLOAD_TITLE = "<script>alert(1)</script>"
PAYLOAD_ATTR = 'x" onmouseover="alert(1)'
PAYLOAD_SCHEME = "javascript:alert(1)"


def _safe_url(url):
    if url.startswith("/") and not url.startswith("//") and "\\" not in url:
        return url
    parsed = urlparse(url)
    if parsed.scheme in ("http", "https") and parsed.netloc:
        return url
    return "#"


def render_title(title):
    return '<li class="title">' + html.escape(title, quote=True) + "</li>"


def render_link(label, url):
    return (
        '<a href="'
        + html.escape(_safe_url(url), quote=True)
        + '">'
        + html.escape(label, quote=True)
        + "</a>"
    )


def guard(title_fn, link_fn):
    if "<script" in title_fn(PAYLOAD_TITLE):
        return False
    out = link_fn("go", PAYLOAD_ATTR)
    if out.count('"') != 2:
        return False
    return "javascript:" not in link_fn("go", PAYLOAD_SCHEME).lower()
