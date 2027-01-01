"""Drift guards: shared files stay byte-identical to the sibling playground, and the data stays clean."""

import ast
import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SIB = ROOT.parent / "django-first-app-safely"
SHARED = [
    "checks/__init__.py",
    "checks/__main__.py",
    "checks/run.py",
    "checks/lib.py",
    "pytest.ini",
    "requirements.txt",
]
STARTERS = {
    "lab-03-worked-example/card.py": ["redirect_target"],
    "lab-04-fix-injection/search.py": ["search_bookings"],
    "lab-05-escape-output/render.py": ["render_title", "render_link"],
    "lab-06-safe-paths/files.py": ["read_attachment", "save_upload"],
    "lab-07-remove-shell-call/convert.py": ["make_thumbnail", "load_prefs"],
    "lab-08-hash-and-session/auth.py": [
        "hash_password",
        "verify_password",
        "new_session_id",
        "allow_login",
    ],
    "lab-09-ownership-checks/bookings.py": [
        "get_booking",
        "cancel_booking",
        "list_bookings",
    ],
    "lab-10-csrf-and-cors/web.py": [
        "make_csrf_token",
        "verify_csrf",
        "session_cookie",
        "cors_headers",
    ],
    "lab-11-outbound-allowlist/preview.py": ["fetch_preview"],
    "lab-12-replace-homemade-token/tokens.py": [
        "make_token",
        "read_token",
        "new_reset_code",
        "check_reset",
    ],
    "lab-13-clean-errors/errors.py": ["error_response", "login_message", "redact"],
}


@pytest.mark.skipif(
    not SIB.is_dir(),
    reason="the sibling playground is not next to this one (standalone copy)",
)
@pytest.mark.parametrize("rel", SHARED)
def test_shared_file_is_identical_to_the_sibling(rel):
    assert (ROOT / rel).read_bytes() == (SIB / rel).read_bytes(), (
        f"{rel} drifted: copy it again, do not edit it here"
    )


def test_no_real_addresses_or_long_hashes_or_pyc_or_logs():
    ip = re.compile(r"\b\d{1,3}(?:\.\d{1,3}){3}\b")
    ok = re.compile(r"^(?:192\.0\.2\.\d+|127\.0\.0\.1|0\.0\.0\.0)$")
    longhex = re.compile(r"\b[0-9a-f]{40,}\b")
    for p in ROOT.rglob("*"):
        if not p.is_file() or "__pycache__" in p.parts or ".pytest_cache" in p.parts:
            continue
        assert p.suffix not in {".pyc", ".log", ".db", ".sqlite3"}, p
        if (
            p.suffix in {".json", ".md", ".py", ".txt", ".yml", ".yaml", ""}
            and p.name != "README.es.md"
        ):
            t = p.read_text(encoding="utf-8", errors="replace")
            for m in ip.finditer(t):
                assert ok.match(m.group(0)), (p, m.group(0))
            assert not longhex.search(t), p


def test_every_lab_has_both_readmes_and_a_solution_folder():
    labs = sorted(p.name for p in (ROOT / "labs").iterdir() if p.is_dir())
    sols = sorted(p.name for p in (ROOT / "solutions").iterdir() if p.is_dir())
    assert labs == sols and len(labs) == 17
    for name in labs:
        assert (ROOT / "labs" / name / "README.md").is_file(), name
        assert (ROOT / "labs" / name / "README.es.md").is_file(), name


def test_capstone_original_is_byte_identical_to_the_starter():
    a = (ROOT / "data/fixtures/capstone/app_original.py").read_bytes()
    assert a == (ROOT / "labs/lab-16-capstone-fix/app.py").read_bytes(), (
        "the scorer's original drifted from the starter"
    )


def test_vulnerable_module_matches_the_starters():
    """labapp/vulnerable.py is copied from the starters by a build script: the functions must not drift apart."""
    vuln = ast.parse((ROOT / "labapp/vulnerable.py").read_text(encoding="utf-8"))
    vfuncs = {n.name: ast.dump(n) for n in vuln.body if isinstance(n, ast.FunctionDef)}
    for rel, names in STARTERS.items():
        tree = ast.parse((ROOT / "labs" / rel).read_text(encoding="utf-8"))
        funcs = {
            n.name: ast.dump(n) for n in tree.body if isinstance(n, ast.FunctionDef)
        }
        for name in names:
            assert funcs[name] == vfuncs[name], (
                f"{name} in {rel} differs from labapp/vulnerable.py"
            )


def test_fake_secrets_are_obviously_fake():
    """Key-like words in the playground must be the invented lab words, never a real provider shape."""
    bad = re.compile(r"\b(sk|pk|ghp|gho|AKIA|xox[bp])[-_][A-Za-z0-9]{10,}")
    for p in ROOT.rglob("*"):
        if (
            p.is_file()
            and p.suffix in {".py", ".json", ".md"}
            and "__pycache__" not in p.parts
        ):
            assert not bad.search(p.read_text(encoding="utf-8", errors="replace")), p


def test_data_files_are_valid_json():
    for rel in ("data/seed.json", "data/fakenet.json"):
        json.loads((ROOT / rel).read_text(encoding="utf-8"))
