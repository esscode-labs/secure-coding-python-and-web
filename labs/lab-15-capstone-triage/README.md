# Lab 15: Capstone: triage with a threat map

Lesson 15 of the course 'Secure Coding for Python and Web'. About 10 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a network. All data is synthetic (the fictional Juniper Row Bookings). The lab app is deliberately vulnerable: use it only here, on your own machine, and never point anything you learn at a system you do not own.

## Task

You edit: `triage.json`. Read the docstring at the top of the file first: it holds the rules.

1. Read `labs/lab-16-capstone-fix/app.py` as a reviewer. It holds eight seeded flaws and three safe functions.
2. Fill `triage.json`: assets, then one finding per flaw, highest impact first.
3. Run the check. It rejects false alarms and an order that puts ease before impact.
4. Run `python -m checks lab-15`.

## Break it on purpose

Put `error_response` first because it is the easiest: the check asks for impact order.

## Expected result

The check prints `PASS lab-15`. A failing check names the first thing that differs and gives a hint.

## Check yourself

```
python -m checks lab-15
```

The reference answer is in `solutions/lab-15-capstone-triage/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
