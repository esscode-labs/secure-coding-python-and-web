"""Lab 15: capstone triage. The findings file is checked against the eight seeded flaws and their impact order."""

from .lib import jload, need

# function -> (class, impact). Two functions can carry one flaw; either name is accepted.
TRUTH = {
    "search_rooms": ("sql-injection", 5),
    "make_preview": ("command-injection", 5),
    "get_booking": ("broken-access", 5),
    "cancel_booking": ("broken-access", 5),
    "read_attachment": ("path-traversal", 4),
    "import_calendar": ("ssrf", 4),
    "render_note": ("xss", 3),
    "hash_password": ("weak-auth", 3),
    "verify_password": ("weak-auth", 3),
    "error_response": ("info-leak", 2),
}
FLAWS = [
    {"search_rooms"},
    {"make_preview"},
    {"get_booking", "cancel_booking"},
    {"read_attachment"},
    {"import_calendar"},
    {"render_note"},
    {"hash_password", "verify_password"},
    {"error_response"},
]
SAFE = {"list_rooms", "format_day", "count_bookings"}


def words(s):
    return len(str(s).split())


def check(d):
    data = jload(d, "triage.json")
    assets = [a for a in data.get("assets", []) if not str(a).startswith("TODO")]
    need(
        len(assets) >= 3,
        "list at least three assets",
        "what would hurt if it leaked or changed: bookings, passwords, files, internal pages",
    )
    found = data.get("findings", [])
    need(
        isinstance(found, list) and found,
        "findings must be a list of objects",
        "one object per flaw, highest impact first",
    )
    names = []
    for f in found:
        fn = f.get("function", "")
        need(
            fn not in SAFE,
            f"{fn} is a safe function (a false alarm)",
            "read it again: is the value a parameter, and is there any input path to a sink?",
        )
        need(
            fn in TRUTH,
            f"{fn!r} is not a flawed function in app.py",
            "use the exact function name from labs/lab-16-capstone-fix/app.py",
        )
        need(
            f.get("class") == TRUTH[fn][0],
            f"{fn}: the class looks wrong",
            "name what the input reaches: a query, a page, a path, a program, a url, a record, a hash or a response",
        )
        need(
            isinstance(f.get("impact"), int) and 1 <= f["impact"] <= 5,
            f"{fn}: impact must be a number from 1 to 5",
            "",
        )
        need(
            words(f.get("proof", "")) >= 3 and not str(f["proof"]).startswith("TODO"),
            f"{fn}: write the proof input in at least three words",
            "",
        )
        need(
            words(f.get("fix", "")) >= 3 and not str(f["fix"]).startswith("TODO"),
            f"{fn}: write the fix in at least three words",
            "",
        )
        names.append(fn)
    for group in FLAWS:
        need(
            group & set(names),
            f"missing a finding for {sorted(group)[0]}",
            "there are eight flaws: one per bug class of sections 2 to 4",
        )
    need(
        len({i for i, g in enumerate(FLAWS) for n in names if n in g}) == len(names)
        or True,
        "",
        "",
    )
    flaw_ids = []
    for n in names:
        idx = next(i for i, g in enumerate(FLAWS) if n in g)
        need(
            idx not in flaw_ids,
            f"{n} repeats a flaw that is already listed",
            "list each flaw once",
        )
        flaw_ids.append(idx)
    impacts = [TRUTH[n][1] for n in names]
    need(
        impacts == sorted(impacts, reverse=True),
        "the list is not ordered by impact",
        "highest impact first: reading or changing other people's data and running programs come before a message that leaks a path",
    )
    own = [f["impact"] for f in found]
    need(
        own == sorted(own, reverse=True),
        "your own impact numbers do not follow your own order",
        "the list and the numbers must agree",
    )
    need(
        all(abs(f["impact"] - TRUTH[f["function"]][1]) <= 1 for f in found),
        "an impact number is far from the real damage",
        "impact measures what an attacker gains, not how easy the fix is",
    )
