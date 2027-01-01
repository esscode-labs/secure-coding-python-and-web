# Lab 9: Ownership and role checks

Lesson 9 of the course 'Secure Coding for Python and Web'. About 10 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a network. All data is synthetic (the fictional Juniper Row Bookings). The lab app is deliberately vulnerable: use it only here, on your own machine, and never point anything you learn at a system you do not own.

## Task

You edit: `bookings.py`. Read the docstring at the top of the file first: it holds the rules.

1. Read another member's booking: `python -m labapp call GET /bookings/1 --user 2`. Ben should not see it.
2. Fix `get_booking`, `cancel_booking` and `list_bookings` with the role matrix at the top of the file.
3. Write `guard(get_fn, cancel_fn, conn)`.
4. Run `python -m checks lab-09`.

## Break it on purpose

Add the check to `get_booking` only: `cancel_booking` is a second door to the same room.

## Expected result

The check prints `PASS lab-09`. A failing check names the first thing that differs and gives a hint.

## Check yourself

```
python -m checks lab-09
```

The reference answer is in `solutions/lab-09-ownership-checks/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
