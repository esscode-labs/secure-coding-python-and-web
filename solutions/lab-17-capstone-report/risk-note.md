# Risk note: Juniper Row Bookings member portal

## Fixed
- search_rooms: the term is now a query parameter, so quotes and UNION text stay plain data.
- render_note: notes are encoded for the html context before they are placed in the page.
- read_attachment: the path is resolved and must stay inside the attachment folder.
- make_preview: the name is validated and the program starts from an argument list, not a shell string.
- hash_password: new passwords get a random salt and a slow key derivation; verify compares in constant time.
- get_booking: every booking call checks login, owner and role; strangers get a not found answer.
- import_calendar: only allowlisted hosts are fetched and each redirect hop is checked before it is followed.
- error_response: visitors get a short message with a request id, and the log line has secrets masked.

## Not fixed or partly fixed
- Existing users who still have an old plain md5 digest stored must reset their password; no migration was written.
- Rate limiting of login attempts is outside this app file and was not added.

## Residual risk
- A new route added later can skip the booking checks again unless a review looks for them.
- The slow hash setting will age and needs a review date on the team calendar.
- The host allowlist is only as good as the names it holds, so each new host needs a decision.

## Retest results
hidden: 100
feature: 100
guards: 100

## How to verify
- Run `python -m checks lab-16` to see the three scores, and `python -m checks lab-17` for this note.
- Each guard in guards.py fails on the untouched original in data/fixtures/capstone/app_original.py and passes on app.py.
