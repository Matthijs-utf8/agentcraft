import hashlib

USERS = {}  # e-mail in lower case -> password hash


def _hash(password):
    return hashlib.sha256(password.encode()).hexdigest()


def register(email, password):
    USERS[email.strip().lower()] = _hash(password)


def login(email, password):
    stored = USERS.get(email.strip().lower())
    return stored is not None and stored == _hash(password)
