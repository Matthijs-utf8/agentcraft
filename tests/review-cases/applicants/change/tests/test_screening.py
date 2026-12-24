import unittest
from recruit.screening import screen


class Hr(dict):
    set_status = dict.__setitem__


class Screening(unittest.TestCase):
    def test_status(self):
        hr = Hr()
        screen([{"id": 1, "cv": "x"}], hr, lambda prompt: "Invite")
        self.assertEqual(hr, {1: "invite"})

    def test_model_fails(self):
        def broken(prompt):
            raise TimeoutError

        hr = Hr()
        screen([{"id": 1, "cv": "x"}], hr, broken)
        self.assertEqual(hr, {1: "unknown"})
