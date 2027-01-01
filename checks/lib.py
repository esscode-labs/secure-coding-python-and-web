"""Helpers shared by the lab checks. Plain Python, standard library only."""

import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


class Fail(Exception):
    def __init__(self, msg, hint=""):
        super().__init__(msg)
        self.hint = hint


def need(cond, msg, hint=""):
    if not cond:
        raise Fail(msg, hint)


def file(d, name):
    p = Path(d) / name
    need(p.is_file(), f"missing file {name}", f"create {name} in the lab folder (see the lab README)")
    return p


def text(d, name):
    return file(d, name).read_text(encoding="utf-8")


def jload(d, name):
    p = file(d, name)
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise Fail(f"{name} is not valid JSON ({e.msg}, line {e.lineno})", "fix the commas, quotes and brackets")


def data_json(rel):
    return json.loads((DATA / rel).read_text(encoding="utf-8"))


def load_module(d, name):
    p = file(d, name)
    spec = importlib.util.spec_from_file_location("lab_" + p.stem + "_" + p.parent.name.replace("-", "_"), p)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except Exception as e:  # a student's syntax or import error must become a hint, not a traceback
        raise Fail(f"{name} does not load: {type(e).__name__}: {e}", "fix the error above and run the check again")
    return mod


def kv(d, name):
    """Parse `key: value` lines; later lines win."""
    out = {}
    for ln in text(d, name).splitlines():
        if ":" in ln and not ln.lstrip().startswith("#"):
            k, v = ln.split(":", 1)
            out[k.strip()] = v.strip()
    return out


def is_placeholder(v):
    v = str(v).strip()
    return v == "" or v.startswith("<")
