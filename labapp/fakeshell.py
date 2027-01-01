"""A pretend shell. It never runs anything: it only records which programs a command line WOULD have started.

run(command, shell=False)
  - a string with shell=True is split the way a real shell would split it: `;`, `|`, `&`, newline, `$(...)` and
    backticks each start another program;
  - a list (shell=False) starts exactly one program, the first item; the rest are plain arguments.
The record is in EXECUTED, cleared by reset()."""

import re

EXECUTED = []


def reset():
    del EXECUTED[:]


def run(command, shell=False):
    if isinstance(command, (list, tuple)):
        if shell:
            raise ValueError("pass a string when shell=True")
        programs = [str(command[0])]
    else:
        if not shell:
            raise ValueError("a string needs shell=True; pass a list instead")
        parts = re.split(r";|\||&|\n|\$\(|`|\)", command)
        programs = [p.split()[0] for p in parts if p.strip()]
    EXECUTED.extend(programs)
    return {"programs": programs}
