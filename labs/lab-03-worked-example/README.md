# Lab 3: Worked example: one flaw through the whole frame

Lesson 3 of the course 'Secure Coding for Python and Web'. About 8 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a network. All data is synthetic (the fictional Juniper Row Bookings). The lab app is deliberately vulnerable: use it only here, on your own machine, and never point anything you learn at a system you do not own.

## Task

You edit: `card.py`. Read the docstring at the top of the file first: it holds the rules.

1. Prove the flaw: `python -m labapp call GET /redirect --query "next=https://evil.lab.test/x"`.
2. Write `guard(fn)` first and watch it return False on the original.
3. Fix `redirect_target`, then confirm that a local path such as `/rooms/2?day=Mon` still works.
4. Run `python -m checks lab-03`.

## Break it on purpose

Write a fix that only rejects `https://`: the payload `//evil.lab.test/x` still leaves the site.

## Expected result

The check prints `PASS lab-03`. A failing check names the first thing that differs and gives a hint.

## Check yourself

```
python -m checks lab-03
```

The reference answer is in `solutions/lab-03-worked-example/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
