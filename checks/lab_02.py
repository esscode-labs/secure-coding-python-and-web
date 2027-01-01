"""Lab 2: a threat map on one page, checked structurally against the route table."""

from labapp import app

from .lib import jload, need

CLASSES = {
    "sql-injection",
    "xss",
    "path-traversal",
    "command-injection",
    "ssrf",
    "broken-access",
    "weak-auth",
    "open-redirect",
    "deserialization",
}
SINKS = {"sql", "html", "file", "shell", "http", "session", "redirect", "loader"}
TRUTH = {
    "/search": "sql-injection",
    "/card": "xss",
    "/files": "path-traversal",
    "/thumb": "command-injection",
    "/preview": "ssrf",
    "/bookings/<id>": "broken-access",
    "/login": "weak-auth",
    "/redirect": "open-redirect",
    "/settings": "deserialization",
}


def words(s):
    return len(str(s).split())


def check(d):
    data = jload(d, "map.json")
    need(
        isinstance(data, dict),
        "map.json must be an object",
        "keep the four keys of the starter",
    )
    assets, bounds, rows = (
        data.get("assets", []),
        data.get("boundaries", []),
        data.get("rows", []),
    )
    need(
        len([a for a in assets if not str(a).startswith("TODO")]) >= 3,
        "list at least three assets",
        "an asset is something that would hurt to lose or leak, for example the booking notes",
    )
    need(
        len([b for b in bounds if not str(b).startswith("TODO")]) >= 2,
        "list at least two trust boundaries",
        "where does data cross from the browser into the app, and from the app into the database or disk?",
    )
    need(
        isinstance(rows, list) and rows,
        "rows must be a list of objects",
        "one row per route that takes input",
    )
    routes = {r["path"] for r in app.ROUTES}
    seen = {}
    for r in rows:
        route = r.get("route", "")
        need(
            route in routes,
            f"row route {route!r} is not in `python -m labapp routes`",
            "copy the path exactly",
        )
        need(
            r.get("sink") in SINKS,
            f"row {route}: sink must be one of {sorted(SINKS)}",
            "",
        )
        need(
            r.get("class") in CLASSES,
            f"row {route}: class must be one of {sorted(CLASSES)}",
            "",
        )
        need(
            words(r.get("input", "")) >= 2
            and not str(r.get("input")).startswith("TODO"),
            f"row {route}: describe the input",
            "",
        )
        need(
            words(r.get("control", "")) >= 3
            and not str(r.get("control")).startswith("TODO"),
            f"row {route}: write a control in at least three words",
            "",
        )
        seen[route] = r["class"]
    missing = [p for p in TRUTH if p not in seen]
    need(
        not missing,
        f"no row for {missing}",
        "every route that takes input needs a row; read labapp/vulnerable.py for each",
    )
    wrong = [p for p, c in TRUTH.items() if seen[p] != c]
    need(
        not wrong,
        f"the class looks wrong for {wrong}",
        "open the code behind that route and name what the input reaches",
    )
