"""Registry of the lab checks. Each lab has its own module checks/lab_NN.py with `def check(d)` (d = the lab folder under
labs/ or solutions/). A check raises checks.lib.Fail(message, hint) on failure. Labs 15 to 17 are the graded capstone:
15 triage, 16 fixes and guards (checks/capstone.py scores them), 17 the risk note."""

from . import (
    lab_01,
    lab_02,
    lab_03,
    lab_04,
    lab_05,
    lab_06,
    lab_07,
    lab_08,
    lab_09,
    lab_10,
    lab_11,
    lab_12,
    lab_13,
    lab_14,
    lab_15,
    lab_16,
    lab_17,
)

MODULES = [
    lab_01,
    lab_02,
    lab_03,
    lab_04,
    lab_05,
    lab_06,
    lab_07,
    lab_08,
    lab_09,
    lab_10,
    lab_11,
    lab_12,
    lab_13,
    lab_14,
    lab_15,
    lab_16,
    lab_17,
]

CHECKS = {f"lab-{n:02d}": m.check for n, m in enumerate(MODULES, start=1)}
