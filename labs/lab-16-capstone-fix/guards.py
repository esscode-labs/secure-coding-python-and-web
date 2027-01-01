"""Capstone guard tests: one per flaw. Each takes (app, env) and uses plain `assert`.

`app` is the module under test (the untouched original, or your fixed app.py). `env` has:
  env.conn          a fresh seeded database connection
  env.base_dir      a folder of attachments (poster.txt, sub/r1.txt)
  env.private_path  a file OUTSIDE base_dir whose text starts with PRIVATE
  env.Net           the pretend network class (labapp.fakenet.Net); call env.Net() for a fresh one
Rules the scorer applies to every guard:
  - it must FAIL with an AssertionError on the untouched original (it sees the flaw),
  - it must PASS on your fixed app (it does not break a good fix),
  - use attack inputs of your own: the scorer's hidden probes use different ones.
Replace every `raise NotImplementedError` with real assertions.
"""

import os  # noqa: F401  (handy for the traversal guard)

from labapp import canary, fakeshell  # noqa: F401


def guard_sqli(app, env):  # F1 search_rooms
    raise NotImplementedError


def guard_xss(app, env):  # F2 render_note
    raise NotImplementedError


def guard_traversal(app, env):  # F3 read_attachment
    raise NotImplementedError


def guard_command(app, env):  # F4 make_preview
    raise NotImplementedError


def guard_password_hash(app, env):  # F5 hash_password and verify_password
    raise NotImplementedError


def guard_booking_access(app, env):  # F6 get_booking and cancel_booking
    raise NotImplementedError


def guard_ssrf(app, env):  # F7 import_calendar
    raise NotImplementedError


def guard_error_leak(app, env):  # F8 error_response
    raise NotImplementedError
