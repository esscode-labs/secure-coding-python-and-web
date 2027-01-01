# Lab 14: Settings and pins audit

Lesson 14 of the course 'Secure Coding for Python and Web'. About 8 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a network. All data is synthetic (the fictional Juniper Row Bookings). The lab app is deliberately vulnerable: use it only here, on your own machine, and never point anything you learn at a system you do not own.

## Task

You edit: `audit.py`. Read the docstring at the top of the file first: it holds the rules.

1. Write `check_settings`: five codes for five unsafe settings.
2. Write `check_pins` for a requirements text and the invented advisories in the check.
3. Write `guard(check_fn)` so that it fails for an audit that reports nothing.
4. Run `python -m checks lab-14`.

## Break it on purpose

Compare versions as text: `2.9.0` looks newer than `2.10.0`.

## Expected result

The check prints `PASS lab-14`. A failing check names the first thing that differs and gives a hint.

## Check yourself

```
python -m checks lab-14
```

The reference answer is in `solutions/lab-14-debug-off-and-audit/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
