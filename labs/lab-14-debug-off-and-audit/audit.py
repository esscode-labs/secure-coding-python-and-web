"""Lab 14: settings and pins, briefly (fictional brand Juniper Row Bookings). The packages and advisories are invented.

check_settings(settings) takes a dict of app settings and returns a sorted list of finding codes:
  DEBUG_ON          DEBUG is true
  WEAK_SECRET       SECRET_KEY is shorter than 32 characters or starts with "change-me"
  OPEN_HOSTS        "*" is in ALLOWED_HOSTS (or the list is empty)
  COOKIE_NOT_SECURE SESSION_COOKIE_SECURE is not true
  SHOW_TRACEBACK    SHOW_TRACEBACK is true
  A safe settings dict returns [].
check_pins(requirements_text, advisories) reads lines such as  roomgrid==2.3.1  and returns a sorted list like
  ["UNPINNED shelfparse", "VULNERABLE roomgrid LAB-ADV-1"]:
  - a line without == (for example >=, ~=, or a bare name) is UNPINNED; blank lines, comments (#) and options (-) are skipped.
  - a pinned line whose version is LOWER than advisories[name]["fixed_in"] is VULNERABLE, followed by the advisory id.
    Compare versions as tuples of integers ("2.10.0" is newer than "2.9.0").
guard(check_fn): return True when check_fn flags the unsafe settings dict in UNSAFE and stays silent on SAFE.
"""

UNSAFE = {
    "DEBUG": True,
    "SECRET_KEY": "change-me-please",
    "ALLOWED_HOSTS": ["*"],
    "SESSION_COOKIE_SECURE": False,
    "SHOW_TRACEBACK": True,
}
SAFE = {
    "DEBUG": False,
    "SECRET_KEY": "x" * 40,
    "ALLOWED_HOSTS": ["rooms.lab.test"],
    "SESSION_COOKIE_SECURE": True,
    "SHOW_TRACEBACK": False,
}


def check_settings(settings):
    # TODO
    return []


def check_pins(requirements_text, advisories):
    # TODO
    return []


def guard(check_fn):
    # TODO: True only when check_fn(UNSAFE) is not empty and check_fn(SAFE) is empty
    return True
