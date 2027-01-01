# Lab 17: Capstone: retest and write the risk note

Lesson 17 of the course 'Secure Coding for Python and Web'. About 10 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a network. All data is synthetic (the fictional Juniper Row Bookings). The lab app is deliberately vulnerable: use it only here, on your own machine, and never point anything you learn at a system you do not own.

## Task

You edit: `risk-note.md`. Read the docstring at the top of the file first: it holds the rules.

1. Run `python -m checks lab-16` again and copy its three numbers.
2. Fill the five headings of `risk-note.md`. The retest lines must match a fresh run.
3. Run `python -m checks lab-17`. It rejects words like guaranteed and a note with no residual risk.
4. Run `python -m checks lab-17`.

## Break it on purpose

Write a note that says the app is fully secure: the check refuses it. An honest note names what can still go wrong.

## Expected result

The check prints `PASS lab-17`. A failing check names the first thing that differs and gives a hint.

## Check yourself

```
python -m checks lab-17
```

The reference answer is in `solutions/lab-17-capstone-report/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
