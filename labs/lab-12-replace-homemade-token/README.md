# Lab 12: Replace a homemade token and a guessable code

Lesson 12 of the course 'Secure Coding for Python and Web'. About 9 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a network. All data is synthetic (the fictional Juniper Row Bookings). The lab app is deliberately vulnerable: use it only here, on your own machine, and never point anything you learn at a system you do not own.

## Task

You edit: `tokens.py`. Read the docstring at the top of the file first: it holds the rules.

1. Forge a token for the original: base64 of `2:99999999`. It is accepted.
2. Rewrite `make_token` and `read_token` with an HMAC, an expiry and a key list that supports rotation.
3. Replace the reset code with `secrets` and store only its digest. Write `guard(read_fn)`.
4. Run `python -m checks lab-12`.

## Break it on purpose

Remove the old key from the list after rotating and read an old token: it must stop working.

## Expected result

The check prints `PASS lab-12`. A failing check names the first thing that differs and gives a hint.

## Check yourself

```
python -m checks lab-12
```

The reference answer is in `solutions/lab-12-replace-homemade-token/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
