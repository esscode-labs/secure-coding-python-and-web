"""Behaviour of the vulnerable originals and the scorer: the flaws are real, and the scorer is strict."""

import importlib.util
import shutil
from pathlib import Path

from checks import capstone
from checks.vlib import make_env
from labapp import app, fakeshell, vulnerable
from labapp.core import connect
from labapp.fakenet import Net

ROOT = Path(__file__).resolve().parent.parent


def test_originals_leak_on_each_class():
    conn = connect()
    rows = vulnerable.search_bookings(
        conn, "zz%' UNION SELECT id, email, role FROM users --"
    )
    assert any("@" in str(c) for r in rows for c in r)
    assert "<script" in vulnerable.render_title("<script>x</script>")
    assert vulnerable.redirect_target("https://evil.lab.test/x").startswith("https://")
    fakeshell.reset()
    assert vulnerable.make_thumbnail("a.png; cat notes.txt") == ["convert", "cat"]
    ben = {"id": 2, "role": "member"}
    assert vulnerable.get_booking(conn, ben, 1)["title"] == "Design sync"
    assert vulnerable.read_token(vulnerable.make_token(1, ["k"], 0), ["k"], 0) == 1
    net = Net()
    vulnerable.fetch_preview("http://docs.lab.test/go", net)
    assert "http://intranet.lab.test/admin" in net.requested


def test_fakeshell_only_records():
    fakeshell.reset()
    assert fakeshell.run(["convert", "a.png; rm x"])["programs"] == ["convert"]
    assert fakeshell.run("convert a.png | tee b", shell=True)["programs"] == [
        "convert",
        "tee",
    ]
    fakeshell.reset()


def test_route_table_and_cli(capsys):
    from labapp.__main__ import main

    assert main(["routes"]) == 0
    assert "/search" in capsys.readouterr().out
    assert main(["call", "GET", "/rooms"]) == 0
    assert "Birch" in capsys.readouterr().out
    assert len(app.ROUTES) >= 10


def test_capstone_original_keeps_features_and_fails_every_hidden_probe():
    spec = importlib.util.spec_from_file_location("orig", capstone.ORIGINAL)
    orig = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(orig)
    assert all(capstone.run_bool(capstone.FEATURES, orig)), (
        "the original must pass every feature check"
    )
    assert not any(capstone.run_bool(capstone.HIDDEN, orig)), (
        "the original must fail every hidden probe"
    )


def test_scorer_rejects_an_overfixed_app(tmp_path):
    """An app that refuses everything passes the hidden probes but must lose feature points."""
    sol = ROOT / "solutions" / "lab-16-capstone-fix"
    shutil.copy(sol / "guards.py", tmp_path / "guards.py")
    src = (sol / "app.py").read_text(encoding="utf-8")
    src += "\n\ndef search_rooms(conn, term):\n    raise ValueError('refuse all')\n"
    (tmp_path / "app.py").write_text(src, encoding="utf-8")
    points, _ = capstone.score(tmp_path)
    assert points["feature"] < 100


def test_scorer_rejects_a_guard_that_passes_on_the_original(tmp_path):
    sol = ROOT / "solutions" / "lab-16-capstone-fix"
    shutil.copy(sol / "app.py", tmp_path / "app.py")
    text = (sol / "guards.py").read_text(encoding="utf-8")
    text += "\n\ndef guard_sqli(app, env):\n    pass\n"
    (tmp_path / "guards.py").write_text(text, encoding="utf-8")
    points, gaps = capstone.score(tmp_path)
    assert points["guards"] == 88 or points["guards"] < 100
    assert any("guard_sqli" in g for g in gaps)


def test_env_is_fresh_each_time():
    a, b = make_env(), make_env()
    assert a.base_dir != b.base_dir and a.conn is not b.conn
