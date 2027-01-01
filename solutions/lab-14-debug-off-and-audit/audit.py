"""Lab 14 reference solution."""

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
    found = []
    if settings.get("DEBUG") is True:
        found.append("DEBUG_ON")
    key = str(settings.get("SECRET_KEY", ""))
    if len(key) < 32 or key.startswith("change-me"):
        found.append("WEAK_SECRET")
    hosts = settings.get("ALLOWED_HOSTS") or []
    if not hosts or "*" in hosts:
        found.append("OPEN_HOSTS")
    if settings.get("SESSION_COOKIE_SECURE") is not True:
        found.append("COOKIE_NOT_SECURE")
    if settings.get("SHOW_TRACEBACK") is True:
        found.append("SHOW_TRACEBACK")
    return sorted(found)


def _ver(text):
    return tuple(int(p) for p in text.split("."))


def check_pins(requirements_text, advisories):
    found = []
    for raw in requirements_text.splitlines():
        line = raw.strip()
        if not line or line.startswith(("#", "-")):
            continue
        if "==" not in line:
            name = (
                line.replace("~=", ">=")
                .replace(">=", " ")
                .replace("<=", " ")
                .replace(">", " ")
                .replace("<", " ")
            )
            found.append("UNPINNED " + name.split()[0])
            continue
        name, version = (p.strip() for p in line.split("==", 1))
        adv = advisories.get(name)
        if adv and _ver(version) < _ver(adv["fixed_in"]):
            found.append(f"VULNERABLE {name} {adv['id']}")
    return sorted(found)


def guard(check_fn):
    return bool(check_fn(UNSAFE)) and not check_fn(SAFE)
