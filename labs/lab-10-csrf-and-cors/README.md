# Lab 10: CSRF tokens, cookies and cross-origin rules

Lesson 10 of the course 'Secure Coding for Python and Web'. About 9 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a network. All data is synthetic (the fictional Juniper Row Bookings). The lab app is deliberately vulnerable: use it only here, on your own machine, and never point anything you learn at a system you do not own.

## Task

You edit: `web.py`. Read the docstring at the top of the file first: it holds the rules.

1. Read the four originals in `web.py`: a constant token, a check that only tests for presence, a bare cookie and a reflected origin.
2. Fix each one as the docstring says.
3. Write `guard(verify_fn, cors_fn)`.
4. Run `python -m checks lab-10`.

## Break it on purpose

Send the origin `https://app.lab.test.evil.test` to your `cors_headers`: a prefix match lets it in, an exact match does not.

## Expected result

The check prints `PASS lab-10`. A failing check names the first thing that differs and gives a hint.

## Check yourself

```
python -m checks lab-10
```

The reference answer is in `solutions/lab-10-csrf-and-cors/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
