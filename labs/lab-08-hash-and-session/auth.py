"""Lab 8: passwords, hashing and sessions (fictional brand Juniper Row Bookings). Every password here is an invented word.

hash_password(password) returns ONE string to store, and verify_password(password, stored) checks it.
  - Never store the password or a fast unsalted hash. Use a random salt per password and a slow key-derivation function from
    the standard library (hashlib.pbkdf2_hmac with sha256). Store the parts you need to check later in one string, for
    example  method$iterations$salt_hex$hash_hex . The iteration count is a SETTING to review over time, not a magic number.
  - Hashing the same password twice must give two different strings. verify_password returns False for a wrong password
    and for a stored value it cannot parse. Compare with hmac.compare_digest.
new_session_id() returns an unguessable id: at least 32 characters, from the `secrets` module, never a counter or a time.
allow_login(failures, now, last_failure_at) returns False while an account is locked: five or more failures in a row lock
  it for 300 seconds after the LAST failure; otherwise True.
guard(hash_fn): return True when hash_fn is salted (same password twice gives two different results) and does not equal
  the plain md5 hex digest of the password. It must return False for the original and True for a correct fix.
"""

import hashlib

_counter = [1000]


def hash_password(password):
    # The generated original, still vulnerable. Fix it.
    return hashlib.md5(password.encode()).hexdigest()


def verify_password(password, stored):
    # The generated original, still vulnerable. Fix it.
    return hash_password(password) == stored


def new_session_id():
    # The generated original, still vulnerable. Fix it.
    _counter[0] += 1
    return "sess" + str(_counter[0])


def allow_login(failures, now, last_failure_at):
    # The generated original: no limit at all. Fix it.
    return True


def guard(hash_fn):
    # TODO: hash "demo-not-real-pw" twice; return False when the two results are equal or equal the md5 hex digest
    return True
