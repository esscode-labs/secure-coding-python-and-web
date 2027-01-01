"""Lab 17: the risk note is checked structurally, and its scores must match the real retest of lab 16."""

import re
from pathlib import Path

from . import capstone
from .lib import Fail, need, text

HEADINGS = [
    "Fixed",
    "Not fixed or partly fixed",
    "Residual risk",
    "Retest results",
    "How to verify",
]
FUNCS = [
    "search_rooms",
    "render_note",
    "read_attachment",
    "make_preview",
    "hash_password",
    "get_booking",
    "import_calendar",
    "error_response",
]


def sections(md):
    parts = re.split(r"^## (.+)$", md, flags=re.M)
    return {parts[i].strip(): parts[i + 1] for i in range(1, len(parts) - 1, 2)}


def check(d):
    md = text(d, "risk-note.md")
    need(
        "TODO" not in md,
        "the note still has TODO lines",
        "replace every line that starts with TODO",
    )
    secs = sections(md)
    for h in HEADINGS:
        need(
            h in secs,
            f"missing the heading '## {h}'",
            "keep the five headings of the starter",
        )
    fixed = secs["Fixed"]
    for fn in FUNCS:
        line = next((ln for ln in fixed.splitlines() if fn in ln), "")
        need(
            len(line.split()) >= 7,
            f"'Fixed' needs a line for {fn} with at least seven words",
            "say what you changed, not only the name",
        )
    need(
        len(secs["Not fixed or partly fixed"].split()) >= 3,
        "'Not fixed or partly fixed' is empty",
        'write the bullets, or "none" and why',
    )
    bullets = [
        ln for ln in secs["Residual risk"].splitlines() if ln.strip().startswith("-")
    ]
    need(
        len(bullets) >= 2,
        "'Residual risk' needs at least two bullets",
        "what can still go wrong after your fixes?",
    )
    need(
        all(len(b.split()) >= 7 for b in bullets),
        "each residual risk bullet needs six or more words",
        "",
    )
    lowered = md.lower()
    for banned in (
        "guaranteed",
        "100% secure",
        "fully secure",
        "unhackable",
        "no risk",
        "cannot be hacked",
    ):
        need(
            banned not in lowered,
            f"the note claims {banned!r}",
            "state residual risk honestly; no code is proven secure",
        )
    need(
        "python -m checks lab-16" in secs["How to verify"],
        "'How to verify' must name `python -m checks lab-16`",
        "",
    )
    lab16 = next(
        (p for p in sorted(Path(d).parent.iterdir()) if p.name.startswith("lab-16-")),
        None,
    )
    need(lab16 is not None, "no lab-16 folder beside this one", "")
    try:
        points, _ = capstone.score(lab16)
    except Fail:
        raise
    got = {
        k: int(v)
        for k, v in re.findall(
            r"^(hidden|feature|guards):\s*(\d+)\s*$", secs["Retest results"], flags=re.M
        )
    }
    need(
        set(got) == {"hidden", "feature", "guards"},
        "'Retest results' needs the lines hidden: N, feature: N and guards: N",
        "copy them from `python -m checks lab-16`",
    )
    need(
        got == points,
        f"the note says {got} but a fresh retest gives {points}",
        "run `python -m checks lab-16` again and copy the real numbers",
    )
