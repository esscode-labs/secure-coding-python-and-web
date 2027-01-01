"""Helpers specific to this playground (the shared `lib.py` stays byte-identical to the sibling playground)."""

import pathlib
import tempfile
from types import SimpleNamespace

from labapp.core import connect
from labapp.fakenet import Net

from .lib import Fail, load_module, need

ACTORS = {
    "ana": {"id": 1, "role": "member"},
    "ben": {"id": 2, "role": "member"},
    "sam": {"id": 3, "role": "staff"},
    "priya": {"id": 4, "role": "admin"},
}


def student_fn(d, filename, name):
    mod = load_module(d, filename)
    need(
        callable(getattr(mod, name, None)),
        f"{filename} has no function {name}()",
        f"keep the starter's `def {name}(...)` and fill it in",
    )
    return getattr(mod, name)


def call(fn, *args, **kwargs):
    """Call a student function; an exception becomes a Fail with a hint instead of a traceback."""
    try:
        return fn(*args, **kwargs)
    except Fail:
        raise
    except Exception as e:
        raise Fail(
            f"{fn.__name__}() raised {type(e).__name__}: {e}",
            "run the function by hand on one input and read the error",
        )


def raises(fn, excs, *args, **kwargs):
    """True when fn(*args) raises one of excs (a class or a tuple); any other exception becomes a Fail."""
    try:
        fn(*args, **kwargs)
    except excs:
        return True
    except Fail:
        raise
    except Exception as e:
        raise Fail(
            f"{fn.__name__}() raised {type(e).__name__} where a refusal was expected: {e}",
            "",
        )
    return False


def make_env():
    """A fresh lab environment: seeded database, an attachment folder and a private file outside it."""
    root = pathlib.Path(tempfile.mkdtemp(prefix="juniper-lab-"))
    (root / "base" / "sub").mkdir(parents=True)
    (root / "private").mkdir()
    (root / "base" / "poster.txt").write_text("poster\n", encoding="utf-8")
    (root / "base" / "sub" / "r1.txt").write_text("receipt one\n", encoding="utf-8")
    (root / "private" / "notes.txt").write_text(
        "PRIVATE: staff only\n", encoding="utf-8"
    )
    return SimpleNamespace(
        conn=connect(),
        base_dir=str(root / "base"),
        private_path=str(root / "private" / "notes.txt"),
        Net=Net,
    )
