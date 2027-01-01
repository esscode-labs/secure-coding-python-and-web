# Lab 8: Hashing, sessions and a lockout rule

Lesson 8 of the course 'Secure Coding for Python and Web'. About 10 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a network. All data is synthetic (the fictional Juniper Row Bookings). The lab app is deliberately vulnerable: use it only here, on your own machine, and never point anything you learn at a system you do not own.

## Task

You edit: `auth.py`. Read the docstring at the top of the file first: it holds the rules.

1. Fix `hash_password` and `verify_password` with a salt and a slow key derivation from the standard library.
2. Fix `new_session_id` with the `secrets` module and write `allow_login` (five failures lock for 300 seconds).
3. Write `guard(hash_fn)`.
4. Run `python -m checks lab-08`.

## Break it on purpose

Hash the same password twice with the original: the same digest both times means one stolen table cracks every user that shares a password.

## Expected result

The check prints `PASS lab-08`. A failing check names the first thing that differs and gives a hint.

## Check yourself

```
python -m checks lab-08
```

The reference answer is in `solutions/lab-08-hash-and-session/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
