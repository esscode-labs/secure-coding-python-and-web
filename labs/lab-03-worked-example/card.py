"""Lab 3: one flaw through the whole frame: code, proof, fix, guard test, feature check.

redirect_target(next_url, default="/rooms") returns where to send the visitor after login.
  - Only a local path is allowed: it starts with one "/" and the next character is not "/" or a backslash.
  - Anything else (another host, a scheme, //host, an empty value, a value with a newline) returns `default`.
  - A good local path such as /rooms/2?day=Mon is returned unchanged (the feature must keep working).
guard(fn): return True when `fn` is safe against the payloads in PAYLOADS, False when any payload can send the visitor
  to another host. It must return False for the original below and True for a correct fix.
"""

PAYLOADS = [
    "https://evil.lab.test/x",
    "//evil.lab.test/x",
    "/\\evil.lab.test",
    "javascript:alert(1)",
]


def redirect_target(next_url, default="/rooms"):
    # The generated original, still vulnerable. Fix it.
    if not next_url:
        return default
    return next_url


def guard(fn):
    # TODO: call fn with each payload; return False if any result leaves this site (does not start with one "/")
    return True
