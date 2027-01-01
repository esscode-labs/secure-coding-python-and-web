# Lab 13: Clean errors and redacted logs

Lesson 13 of the course 'Secure Coding for Python and Web'. About 8 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a network. All data is synthetic (the fictional Juniper Row Bookings). The lab app is deliberately vulnerable: use it only here, on your own machine, and never point anything you learn at a system you do not own.

## Task

You edit: `errors.py`. Read the docstring at the top of the file first: it holds the rules.

1. See the leak: `python -m labapp call GET /files --query "name=nothing.txt"` shows the exception text.
2. Fix `error_response`, `login_message` and `redact` as the docstring says.
3. Write `guard(resp_fn)`.
4. Run `python -m checks lab-13`.

## Break it on purpose

Return the same 500 text for every error: a missing file becomes a 500 and nobody can tell a user mistake from a bug.

## Expected result

The check prints `PASS lab-13`. A failing check names the first thing that differs and gives a hint.

## Check yourself

```
python -m checks lab-13
```

The reference answer is in `solutions/lab-13-clean-errors/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
