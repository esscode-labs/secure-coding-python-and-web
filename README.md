# Secure Coding for Python and Web: playground

For use with the course. Synthetic data, a fictional brand (Juniper Row Bookings); nothing here is a real company, person, package, key or tool. Last reviewed: January 2027 (see the course file `assets/owner-review.md` for what is unverified).

Practice repository for the course on the classic web bug classes in Python: see the vulnerable code, prove it with a call to your own lab app, fix it, write a guard test and check that nothing broke. It holds a small room-booking lab app that is **deliberately vulnerable** (`labapp/`), a pretend shell and a pretend network, and seventeen labs. Every lab runs **offline** with the Python standard library only: no network, no server, no key. pytest is used only for this repository's own tests.

## Rules of engagement

- Use the lab app only here, on your own machine. Never point anything you learn at a system you do not own or have written permission to test.
- The lab app is defensive teaching material. Every "attack" is a call to a function or to the in-process lab app. Nothing here opens a socket, starts a real program or reaches another host.
- Fake secrets and passwords are invented words (for example `demo-not-real-pw`). Never reuse a value from this repository as a real secret.
- Course rules (the role matrix, the codes, the lock time) are teaching choices, not standards of any framework.

## Start in 3 steps

**GitHub Codespaces**
1. Click "Use this template", then "Open in a codespace".
2. Wait for the container to build (it installs pytest by itself).
3. In the terminal run `python -m checks all`. You should see 17 lines starting with FAIL: the labs are not done yet. That is the starting point.

**Local (Python 3.12 or newer)**
1. Clone the repository and open the folder.
2. `python -m venv .venv`, activate it, then `pip install -r requirements.txt`.
3. Run `python -m checks all`.

## How it works

- `labs/lab-NN-slug/`: one folder per lesson with a README (English and Spanish) and the starter file. Commands run from this root folder.
- `labapp/`: the lab app. `python -m labapp routes` lists the routes, `python -m labapp call GET /search --query "q=sync"` sends one request in this process, `python -m labapp reset` reminds you that every command starts from a fresh seeded database. `fakeshell.py` records which programs a command line would start; `fakenet.py` is a pretend network.
- `data/`: seed data, the pretend network pages and the untouched capstone original.
- `solutions/`: the reference solutions. Open them only after you try. The capstone scorer uses the original in `data/fixtures/capstone/`, so keep the folder in place.
- `checks/`: `python -m checks lab-04` prints PASS or FAIL with a hint. `python -m checks all` checks every lab. `--solutions` checks the reference solutions. `python -m checks.capstone` prints the three capstone scores.
- `tests/`: `pytest -q` tests the repository itself: starters fail with a hint, solutions pass, the scorer is strict.

## Labs

| Lab | Lesson | Folder | You edit |
|---|---|---|---|
| 01 | 1 | `labs/lab-01-run-and-reset/` | `tour.py` |
| 02 | 2 | `labs/lab-02-sketch-the-map/` | `map.json` |
| 03 | 3 | `labs/lab-03-worked-example/` | `card.py` |
| 04 | 4 | `labs/lab-04-fix-injection/` | `search.py` |
| 05 | 5 | `labs/lab-05-escape-output/` | `render.py` |
| 06 | 6 | `labs/lab-06-safe-paths/` | `files.py` |
| 07 | 7 | `labs/lab-07-remove-shell-call/` | `convert.py` |
| 08 | 8 | `labs/lab-08-hash-and-session/` | `auth.py` |
| 09 | 9 | `labs/lab-09-ownership-checks/` | `bookings.py` |
| 10 | 10 | `labs/lab-10-csrf-and-cors/` | `web.py` |
| 11 | 11 | `labs/lab-11-outbound-allowlist/` | `preview.py` |
| 12 | 12 | `labs/lab-12-replace-homemade-token/` | `tokens.py` |
| 13 | 13 | `labs/lab-13-clean-errors/` | `errors.py` |
| 14 | 14 | `labs/lab-14-debug-off-and-audit/` | `audit.py` |
| 15 | 15 | `labs/lab-15-capstone-triage/` | `triage.json` |
| 16 | 16 | `labs/lab-16-capstone-fix/` | `app.py`, `guards.py` |
| 17 | 17 | `labs/lab-17-capstone-report/` | `risk-note.md` |

## Capstone scoring

Lab 16 gives three numbers out of 100: hidden probes (your fixes hold against inputs you did not see), feature checks (nothing useful broke) and guard quality (each of your eight guard tests fails on the untouched original and passes on your app). The solution scores 100/100/100. Lab 17 checks the structure of your risk note and that its retest numbers match a fresh run.

## Honest limits

- The checks read code and data you give them. No lab touches a real project, a real server or a real package registry.
- Passing a lab shows you handled that flaw in that lab. It does not make real code secure.
- Hashing settings, cookie attributes and cross-origin rules here are course choices for practice. Review the current guidance of your framework before you copy any of them.
