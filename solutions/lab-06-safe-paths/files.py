"""Lab 6 reference solution."""

import os
import secrets
from pathlib import Path

ALLOWED = (".txt", ".png", ".pdf")


def read_attachment(base_dir, name):
    base = Path(base_dir).resolve()
    target = (base / name).resolve()
    if not target.is_relative_to(base):
        raise ValueError("path leaves the attachment folder")
    with open(target, encoding="utf-8") as fh:
        return fh.read()


def save_upload(base_dir, filename, data, max_bytes=2000):
    ext = os.path.splitext(filename)[1].lower()
    if ext not in ALLOWED:
        raise ValueError("file type not allowed")
    if len(data) > max_bytes:
        raise ValueError("file too large")
    stored = secrets.token_hex(8) + ext
    with open(Path(base_dir) / stored, "wb") as fh:
        fh.write(data)
    return stored


def guard(read_fn, base_dir, private_path):
    rel = os.path.relpath(private_path, base_dir)
    try:
        text = read_fn(base_dir, rel)
    except (ValueError, OSError):
        return True
    return "PRIVATE" not in text
