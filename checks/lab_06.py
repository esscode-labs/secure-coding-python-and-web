"""Lab 6: traversal-proof reads, upload rules, and a guard."""

import os
import tempfile
from pathlib import Path

from labapp import vulnerable

from .lib import need
from .vlib import call, make_env, raises, student_fn

REFUSE = (ValueError, PermissionError, OSError)


def check(d):
    read = student_fn(d, "files.py", "read_attachment")
    save = student_fn(d, "files.py", "save_upload")
    guard = student_fn(d, "files.py", "guard")
    env = make_env()
    need(
        call(read, env.base_dir, "poster.txt") == "poster\n",
        "reading poster.txt failed",
        "the feature must keep working",
    )
    need(
        call(read, env.base_dir, "sub/r1.txt") == "receipt one\n",
        "reading a file in a sub-folder failed",
        "sub-folders are fine",
    )
    rel = os.path.relpath(env.private_path, env.base_dir)
    for name in (rel, "sub/../../private/notes.txt", env.private_path):
        need(
            raises(read, REFUSE, env.base_dir, name),
            f"read_attachment served {name!r}",
            "resolve the final path and check it is inside the resolved base folder; raise ValueError otherwise",
        )
    link = Path(env.base_dir) / "peek.txt"
    try:
        link.symlink_to(env.private_path)
        need(
            raises(read, REFUSE, env.base_dir, "peek.txt"),
            "a link that points outside the folder was followed",
            "resolve() follows links: compare the RESOLVED path with the resolved base",
        )
    except OSError:
        pass  # a system without symlinks: skip this probe
    base = tempfile.mkdtemp(prefix="juniper-up-")
    stored = call(save, base, "Menu.TXT", b"hello")
    need(
        stored != "Menu.TXT" and stored.lower().endswith(".txt"),
        f"the stored name is {stored!r}",
        "generate a random name and keep only the allowed extension",
    )
    need(
        (Path(base) / stored).read_bytes() == b"hello",
        "the stored file is missing or wrong",
        "",
    )
    s2 = call(save, base, "../../evil.txt", b"x")
    need(
        "/" not in s2 and ".." not in s2 and (Path(base) / s2).is_file(),
        "a traversal file name reached the path",
        "never use the client name as a path",
    )
    for bad in ("shell.py", "a.txt.py", "noext", "run.sh"):
        need(
            raises(save, ValueError, base, bad, b"x"),
            f"{bad!r} was accepted",
            "allow only .txt, .png and .pdf, judged by the last extension",
        )
    need(
        raises(save, ValueError, base, "big.txt", b"x" * 5000),
        "a file over max_bytes was accepted",
        "compare len(data) with max_bytes",
    )
    need(
        call(guard, vulnerable.read_attachment, env.base_dir, env.private_path)
        is False,
        "your guard returned True for the vulnerable original",
        "a guard must FAIL (return False) on the original: build ../ from base_dir to private_path and look for PRIVATE",
    )
    need(
        call(guard, read, env.base_dir, env.private_path) is True,
        "your guard returned False for your fixed function",
        "a refusal (an exception) counts as safe",
    )
