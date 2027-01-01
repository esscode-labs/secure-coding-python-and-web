# Lab 16: Capstone: fix the flaws and add guard tests

Lesson 16 of the course 'Secure Coding for Python and Web'. About 11 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a network. All data is synthetic (the fictional Juniper Row Bookings). The lab app is deliberately vulnerable: use it only here, on your own machine, and never point anything you learn at a system you do not own.

## Task

You edit: `app.py, guards.py`. Read the docstring at the top of the file first: it holds the rules.

1. Fix the eight flaws in `app.py`. Keep every function name and signature.
2. Write the eight guards in `guards.py`. Each must fail on the untouched original in `data/fixtures/capstone/app_original.py` and pass on your app.
3. Run `python -m checks lab-16` and read the three scores and the first gap.
4. Run `python -m checks lab-16`.

## Break it on purpose

Make `search_rooms` raise on every input: the hidden probes pass and the feature score drops. Both numbers matter.

## Expected result

The check prints `PASS lab-16`. A failing check names the first thing that differs and gives a hint.

## Check yourself

```
python -m checks lab-16
```

The reference answer is in `solutions/lab-16-capstone-fix/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
