"""Lab 16: the capstone fix. One scorer gives three dimensions; pass means 100/100/100."""

from . import capstone
from .lib import Fail


def check(d):
    points, gaps = capstone.score(d)
    print(
        f"hidden: {points['hidden']}\nfeature: {points['feature']}\nguards: {points['guards']}"
    )
    if any(v < 100 for v in points.values()):
        raise Fail(
            f"points {points['hidden']}/{points['feature']}/{points['guards']}, not 100/100/100",
            "first gap: " + gaps[0],
        )
