# Lab 2: Sketch the map on one page

Lesson 2 of the course 'Secure Coding for Python and Web'. About 9 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a network. All data is synthetic (the fictional Juniper Row Bookings). The lab app is deliberately vulnerable: use it only here, on your own machine, and never point anything you learn at a system you do not own.

## Task

You edit: `map.json`. Read the docstring at the top of the file first: it holds the rules.

1. Read `python -m labapp routes`, then open `labapp/vulnerable.py` and find what each input reaches.
2. Fill `map.json`: at least three assets, two trust boundaries and one row per route that takes input.
3. Name the sink, the bug class and one control for each row.
4. Run `python -m checks lab-02`.

## Break it on purpose

Give `/files` the class `sql-injection` and read the check's message: a wrong class is a wrong picture of the code.

## Expected result

The check prints `PASS lab-02`. A failing check names the first thing that differs and gives a hint.

## Check yourself

```
python -m checks lab-02
```

The reference answer is in `solutions/lab-02-sketch-the-map/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
