# Lab 7: Remove the shell call and the unsafe loader

Lesson 7 of the course 'Secure Coding for Python and Web'. About 9 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a network. All data is synthetic (the fictional Juniper Row Bookings). The lab app is deliberately vulnerable: use it only here, on your own machine, and never point anything you learn at a system you do not own.

## Task

You edit: `convert.py`. Read the docstring at the top of the file first: it holds the rules.

1. Nothing here starts a real program: `labapp/fakeshell.py` only records what would have started. Call `python -m labapp call POST /thumb --body '{"name": "x.png; cat notes.txt"}'`.
2. Fix `make_thumbnail` (validate the name, pass an argument list) and `load_prefs` (JSON, known keys only).
3. Write `guard(thumb_fn, prefs_fn)`; the canary object in `labapp/canary.py` shows whether a loader ran code.
4. Run `python -m checks lab-07`.

## Break it on purpose

Validate the name with a filter that removes `;` and keep the shell string: `&&` and a newline still start a second program.

## Expected result

The check prints `PASS lab-07`. A failing check names the first thing that differs and gives a hint.

## Check yourself

```
python -m checks lab-07
```

The reference answer is in `solutions/lab-07-remove-shell-call/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
