"""Lab 3 reference solution."""

PAYLOADS = [
    "https://evil.lab.test/x",
    "//evil.lab.test/x",
    "/\\evil.lab.test",
    "javascript:alert(1)",
]


def redirect_target(next_url, default="/rooms"):
    value = next_url or ""
    if not value.startswith("/") or value.startswith("//") or value.startswith("/\\"):
        return default
    if any(ch in value for ch in "\r\n\t\\"):
        return default
    return value


def _local(result):
    return (
        result.startswith("/")
        and not result.startswith("//")
        and not result.startswith("/\\")
    )


def guard(fn):
    return all(_local(fn(p)) for p in PAYLOADS)
