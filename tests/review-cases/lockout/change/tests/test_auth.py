import unittest
from portal import auth, config


class Login(unittest.TestCase):
    def setUp(self):
        auth.FAILURES.clear()
        auth.register("Ann@example.com", "secret")

    def test_login(self):
        self.assertTrue(auth.login("ann@example.com", "secret"))
        self.assertFalse(auth.login("ann@example.com", "wrong"))

    def test_locked_after_five(self):
        for _ in range(config.MAX_FAILURES):
            auth.login("ann@example.com", "wrong")
        self.assertFalse(auth.login("ann@example.com", "secret"))
