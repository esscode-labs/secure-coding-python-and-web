"""Lab 12: replace a homemade token and a guessable reset code (fictional brand Juniper Row Bookings).

`keys` is a list of signing keys: keys[0] signs new tokens, and every key in the list is accepted when reading, so a key
can be rotated without logging everybody out. Remove the old key from the list and its tokens stop working.

make_token(user_id, keys, now, ttl=3600) returns a signed token string, for example  USER.EXPIRY.SIGNATURE  where the
  signature is an HMAC-SHA256 hex digest of "USER.EXPIRY" made with keys[0].
read_token(token, keys, now) returns the user id (int) when the signature matches ANY key in `keys` and now is before the
  expiry; otherwise None. Compare with hmac.compare_digest. A malformed token returns None, never an exception.
new_reset_code() returns (code, stored_hash): the code is sent to the user and comes from the `secrets` module (at least 32
  url-safe characters); only its sha256 hex digest is stored.
check_reset(code, stored_hash) returns True when the code matches the stored digest (compare_digest), else False.
guard(read_fn): return True when a forged token built without the key (base64 of "2:99999999") is refused; False when it is
  accepted. It must return False for the original and True for a correct fix.
"""

import base64
import random


def make_token(user_id, keys, now, ttl=3600):
    # The generated original, still vulnerable. Fix it.
    return base64.b64encode(f"{user_id}:{now + ttl}".encode()).decode()


def read_token(token, keys, now):
    # The generated original, still vulnerable. Fix it.
    try:
        user, expiry = base64.b64decode(token).decode().split(":")
        return int(user) if int(expiry) > now else None
    except Exception:
        return None


def new_reset_code():
    # The generated original, still vulnerable. Fix it.
    code = str(random.randint(100000, 999999))
    return code, code


def check_reset(code, stored_hash):
    # The generated original, still vulnerable. Fix it.
    return code == stored_hash


def guard(read_fn):
    # TODO: forge base64.b64encode(b"2:99999999").decode(), read it with keys ["lab-key-one"] and now 1000; return False
    # when a user id comes back
    return True
