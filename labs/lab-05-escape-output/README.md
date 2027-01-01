# Lab 5: Encode the output by context

Lesson 5 of the course 'Secure Coding for Python and Web'. About 10 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a network. All data is synthetic (the fictional Juniper Row Bookings). The lab app is deliberately vulnerable: use it only here, on your own machine, and never point anything you learn at a system you do not own.

## Task

You edit: `render.py`. Read the docstring at the top of the file first: it holds the rules.

1. See the flaw: `python -m labapp call GET /card --query "title=<script>alert(1)</script>"`.
2. Fix `render_title` (text context) and `render_link` (attribute context plus a scheme check).
3. Write `guard(title_fn, link_fn)` for the three payloads in the file.
4. Run `python -m checks lab-05`.

## Break it on purpose

Encode the title but not the link label: the second payload walks through the door you left open.

## Expected result

The check prints `PASS lab-05`. A failing check names the first thing that differs and gives a hint.

## Check yourself

```
python -m checks lab-05
```

The reference answer is in `solutions/lab-05-escape-output/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
