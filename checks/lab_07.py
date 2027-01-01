"""Lab 7: no shell string, no pickle, and a guard for each."""

import json
import pickle

from labapp import canary, fakeshell, vulnerable

from .lib import need
from .vlib import call, raises, student_fn


def check(d):
    thumb = student_fn(d, "convert.py", "make_thumbnail")
    prefs = student_fn(d, "convert.py", "load_prefs")
    guard = student_fn(d, "convert.py", "guard")
    fakeshell.reset()
    need(
        call(thumb, "room.png") == ["convert"],
        "a valid name must start exactly one program",
        'run(["convert", name, "thumb.png"]) with an argument list',
    )
    for bad in (
        "x.png; cat notes.txt",
        "x.png && ls",
        "$(whoami).png",
        "a b.png",
        "../x.png",
        "x.gif",
        "x.png\nls",
    ):
        fakeshell.reset()
        try:
            ran = thumb(bad)
        except ValueError:
            ran = []
        except Exception as e:
            need(
                False,
                f"make_thumbnail({bad!r}) raised {type(e).__name__}",
                "raise ValueError for a name that does not fit the rule",
            )
        need(
            len(ran) <= 1 and "cat" not in ran and "ls" not in ran,
            f"{bad!r} started {ran}",
            "validate the name, and never build a shell string",
        )
    need(
        call(
            prefs, json.dumps({"theme": "dark", "lang": "es", "role": "admin"}).encode()
        )
        == {"theme": "dark", "lang": "es"},
        "load_prefs must keep only theme and lang",
        "filter the keys",
    )
    del canary.TRIGGERED[:]
    raises(prefs, Exception, pickle.dumps(canary.Canary()))
    need(
        not canary.TRIGGERED,
        "loading a pickle blob ran code",
        "read JSON with json.loads, never pickle.loads",
    )
    need(
        raises(prefs, ValueError, b"[1, 2]"),
        "a JSON list was accepted as preferences",
        "raise ValueError unless the value is an object",
    )
    need(
        call(guard, vulnerable.make_thumbnail, vulnerable.load_prefs) is False,
        "your guard returned True for the vulnerable originals",
        "a guard must FAIL on the originals: count the programs for a name with ; and check canary.TRIGGERED after a Canary blob",
    )
    need(
        call(guard, thumb, prefs) is True,
        "your guard returned False for your fixed functions",
        "a refusal (an exception) counts as safe",
    )
    fakeshell.reset()
    del canary.TRIGGERED[:]
