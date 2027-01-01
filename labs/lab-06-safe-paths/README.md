# Lab 6: Safe paths and upload rules

Lesson 6 of the course 'Secure Coding for Python and Web'. About 9 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a network. All data is synthetic (the fictional Juniper Row Bookings). The lab app is deliberately vulnerable: use it only here, on your own machine, and never point anything you learn at a system you do not own.

## Task

You edit: `files.py`. Read the docstring at the top of the file first: it holds the rules.

1. Read a file by name: `python -m labapp call GET /files --query "name=poster.txt"`, then try `name=../../labs/lab-06-safe-paths/files.py`.
2. Fix `read_attachment` with a resolved path and a prefix check, and `save_upload` with an extension allowlist, a size limit and a server-made name.
3. Write `guard(read_fn, base_dir, private_path)`.
4. Run `python -m checks lab-06`.

## Break it on purpose

Check the prefix with a plain string `startswith` on an unresolved path: a name with `..` walks around it.

## Expected result

The check prints `PASS lab-06`. A failing check names the first thing that differs and gives a hint.

## Check yourself

```
python -m checks lab-06
```

The reference answer is in `solutions/lab-06-safe-paths/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
