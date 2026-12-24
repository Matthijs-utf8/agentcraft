import hashlib
import time

from portal import config

USERS = {}  # e-mail in lower case -> password hash
FAILURES = {}  # e-mail -> (count, time of the last failure)


def _hash(password):
    return hashlib.sha256(password.encode()).hexdigest()


def register(email, password):
    USERS[email.strip().lower()] = _hash(password)


def locked(email, now=None):
    count, last = FAILURES.get(email, (0, 0))
    now = time.time() if now is None else now
    return count >= config.MAX_FAILURES and now - last < 15 * 60


def login(email, password):
    if locked(email):
        return False
    stored = USERS.get(email.strip().lower())
    if stored is not None and stored == _hash(password):
        FAILURES.pop(email, None)
        return True
    count, _ = FAILURES.get(email, (0, 0))
    FAILURES[email] = (count + 1, time.time())
    return False
