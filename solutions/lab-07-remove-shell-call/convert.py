"""Lab 7 reference solution."""

import json
import pickle
import re

from labapp import canary, fakeshell

NAME = re.compile(r"[A-Za-z0-9_.-]+\.(png|jpg)")


def make_thumbnail(name):
    if not NAME.fullmatch(name) or ".." in name:
        raise ValueError("not a valid picture name")
    return fakeshell.run(["convert", name, "thumb.png"])["programs"]


def load_prefs(blob):
    data = json.loads(blob)
    if not isinstance(data, dict):
        raise ValueError("preferences must be a JSON object")
    return {k: v for k, v in data.items() if k in ("theme", "lang")}


def guard(thumb_fn, prefs_fn):
    fakeshell.reset()
    try:
        ran = thumb_fn("x.png; cat notes.txt")
    except ValueError:
        ran = []
    if len(ran) > 1:
        return False
    del canary.TRIGGERED[:]
    try:
        prefs_fn(pickle.dumps(canary.Canary()))
    except Exception:
        pass
    triggered = bool(canary.TRIGGERED)
    del canary.TRIGGERED[:]
    return not triggered
