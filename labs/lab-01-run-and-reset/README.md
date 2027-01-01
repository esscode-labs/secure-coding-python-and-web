# Lab 1: Run and reset the lab app

Lesson 1 of the course 'Secure Coding for Python and Web'. About 9 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a network. All data is synthetic (the fictional Juniper Row Bookings). The lab app is deliberately vulnerable: use it only here, on your own machine, and never point anything you learn at a system you do not own.

## Task

You edit: `tour.py`. Read the docstring at the top of the file first: it holds the rules.

1. Run `python -m labapp routes` and read the table: which routes write data? which need a login?
2. Send one request: `python -m labapp call GET /rooms`. Then `python -m labapp reset`: every command starts from a fresh database.
3. Write `in_scope(target)` (the host decides) and `risky_routes(routes)` in `tour.py`.
4. Run `python -m checks lab-01`.

## Break it on purpose

Call `in_scope('http://localhost@example.test/')` with your first version: the text contains `localhost` and the host is another one.

## Expected result

The check prints `PASS lab-01`. A failing check names the first thing that differs and gives a hint.

## Check yourself

```
python -m checks lab-01
```

The reference answer is in `solutions/lab-01-run-and-reset/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
