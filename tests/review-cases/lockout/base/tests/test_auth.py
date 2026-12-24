import unittest
from portal import auth


class Login(unittest.TestCase):
    def test_login(self):
        auth.register("Ann@example.com", "secret")
        self.assertTrue(auth.login("ann@example.com", "secret"))
        self.assertFalse(auth.login("ann@example.com", "wrong"))
