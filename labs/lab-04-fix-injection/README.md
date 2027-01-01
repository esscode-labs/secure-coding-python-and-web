# Lab 4: Fix the injection and write its guard test

Lesson 4 of the course 'Secure Coding for Python and Web'. About 10 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a network. All data is synthetic (the fictional Juniper Row Bookings). The lab app is deliberately vulnerable: use it only here, on your own machine, and never point anything you learn at a system you do not own.

## Task

You edit: `search.py`. Read the docstring at the top of the file first: it holds the rules.

1. Run the payload by hand: `python -m labapp call GET /search --query "q=zz%' UNION SELECT id,email,role FROM users --"`.
2. Write `guard(fn, conn)` first and see it return False on the original.
3. Fix `search_bookings`: a parameter for the term, an allowlist for `sort`.
4. Run `python -m checks lab-04`.

## Break it on purpose

Search for `O'Brien` on the original: it crashes. That is the same flaw seen from the other side.

## Expected result

The check prints `PASS lab-04`. A failing check names the first thing that differs and gives a hint.

## Check yourself

```
python -m checks lab-04
```

The reference answer is in `solutions/lab-04-fix-injection/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
