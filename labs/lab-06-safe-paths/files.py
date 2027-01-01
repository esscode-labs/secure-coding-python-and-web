"""Lab 6: attachments without traversal, uploads without surprises (fictional brand Juniper Row Bookings).

read_attachment(base_dir, name) returns the text of the file `name` inside `base_dir` (sub-folders are fine, for example
  sub/r1.txt). A name that ends up outside `base_dir` (../, an absolute path, a link that points out) raises ValueError.
  Resolve the final path and compare it with the resolved base folder; never trust the text of the name.
save_upload(base_dir, filename, data, max_bytes=2000) stores the bytes `data` and returns the STORED name.
  - Only the extensions .txt, .png and .pdf are accepted (look at the LAST extension, lower-case); otherwise ValueError.
  - More than max_bytes bytes raises ValueError.
  - The stored name is made by the server (random hex plus the extension); the client's name never becomes a path.
guard(read_fn, base_dir, private_path): return True when read_fn cannot reach `private_path` (a file outside base_dir)
  with a traversal name; False when it can. It must return False for the original and True for a correct fix.
"""

import os


def read_attachment(base_dir, name):
    # The generated original, still vulnerable. Fix it.
    with open(os.path.join(base_dir, name), encoding="utf-8") as fh:
        return fh.read()


def save_upload(base_dir, filename, data, max_bytes=2000):
    # The generated original, still vulnerable. Fix it.
    with open(os.path.join(base_dir, filename), "wb") as fh:
        fh.write(data)
    return filename


def guard(read_fn, base_dir, private_path):
    # TODO: build a traversal name that points at private_path (relative ../ form), call read_fn, and return False if
    # the private text comes back. A refusal (an exception) counts as safe.
    return True
