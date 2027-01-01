"""Lab 5: context-aware encoding, and a guard that sees raw markup."""

import html
import re

from labapp import vulnerable

from .lib import need
from .vlib import call, student_fn

ATTR = 'x" onmouseover="alert(1)'


def check(d):
    title = student_fn(d, "render.py", "render_title")
    link = student_fn(d, "render.py", "render_link")
    guard = student_fn(d, "render.py", "guard")
    for text in ("Design & plan", "O'Brien review", "Retro <2>"):
        out = call(title, text)
        inner = re.fullmatch(r'<li class="title">(.*)</li>', out, re.S)
        need(
            bool(inner),
            f"render_title({text!r}) broke the wrapper: {out!r}",
            'keep the wrapper <li class="title">...</li>',
        )
        need(
            html.unescape(inner.group(1)) == text,
            f"the visible text changed for {text!r}",
            "encode, do not delete characters",
        )
    need(
        "<script" not in call(title, "<script>alert(1)</script>").lower(),
        "a script tag came out as markup",
        "encode < > & and both kinds of quote",
    )
    good = call(link, "Floor plan", "/rooms/2?day=Mon")
    need(
        good == '<a href="/rooms/2?day=Mon">Floor plan</a>'
        or good == '<a href="/rooms/2?day=Mon">Floor plan</a>'.replace("&", "&amp;"),
        f"a good link changed: {good!r}",
        "a local path stays as it is",
    )
    need(
        call(link, "Docs", "https://docs.lab.test/a").startswith(
            '<a href="https://docs.lab.test/a">'
        ),
        "a good https link changed",
        "http and https links stay",
    )
    out = call(link, "go", ATTR)
    need(
        out.count('"') == 2,
        f"the attribute was broken out of: {out!r}",
        "encode the quote, or replace an unsafe url by #",
    )
    out = call(link, "go", "javascript:alert(1)")
    need(
        "javascript:" not in out.lower(),
        f"a javascript: link survived: {out!r}",
        "allow only http, https and local paths; return # otherwise",
    )
    need(
        "<b>" not in call(link, "<b>x</b>", "/a"),
        "the label was not encoded",
        "encode the label as text",
    )
    need(
        call(guard, vulnerable.render_title, vulnerable.render_link) is False,
        "your guard returned True for the vulnerable originals",
        "a guard must FAIL (return False) on the originals: test for a raw <script, a third and fourth quote mark, and javascript:",
    )
    need(
        call(guard, title, link) is True,
        "your guard returned False for your fixed functions",
        "a guard must pass (return True) when all three payloads are neutralised",
    )
