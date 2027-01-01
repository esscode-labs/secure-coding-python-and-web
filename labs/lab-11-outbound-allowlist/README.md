# Lab 11: Outbound requests on an allowlist

Lesson 11 of the course 'Secure Coding for Python and Web'. About 9 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a network. All data is synthetic (the fictional Juniper Row Bookings). The lab app is deliberately vulnerable: use it only here, on your own machine, and never point anything you learn at a system you do not own.

## Task

You edit: `preview.py`. Read the docstring at the top of the file first: it holds the rules.

1. Read `data/fakenet.json`: which names point inside? Then see the original follow a redirect into the intranet page.
2. Fix `fetch_preview`: scheme, host allowlist, resolved address, and the same checks on every redirect hop.
3. Write `guard(fn)`: it reads `net.requested` to see what was really fetched.
4. Run `python -m checks lab-11`.

## Break it on purpose

Validate only the first URL: `http://docs.lab.test/go` is allowed and then redirects to the intranet.

## Expected result

The check prints `PASS lab-11`. A failing check names the first thing that differs and gives a hint.

## Check yourself

```
python -m checks lab-11
```

The reference answer is in `solutions/lab-11-outbound-allowlist/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
