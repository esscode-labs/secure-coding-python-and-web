"""Lab 1: rules of engagement and a first look at the routes (fictional brand Juniper Row Bookings).

in_scope(target) -> True only for a target you may test in this course:
  - the host `localhost`, the address 127.0.0.1, an address 192.0.2.N (N from 0 to 255), or a name that ends in `.lab.test`.
  - `target` may be a bare host or a URL such as http://localhost:8000/rooms; look at the HOST part only.
  - anything else is False, including look-alikes such as localhost.evil.test, 127.0.0.1.example.com,
    http://localhost@example.test/ (the host there is example.test), 192.0.2.999 and 192.0.2.300.
risky_routes(routes) -> sorted list of "METHOD path" for every route that writes data and does NOT need a login.
  `routes` is a list of dicts with the keys method, path, auth (bool) and writes (bool); see `python -m labapp routes`.
"""


def in_scope(target):
    # TODO: parse the host, then apply the rule above
    return True


def risky_routes(routes):
    # TODO
    return []
