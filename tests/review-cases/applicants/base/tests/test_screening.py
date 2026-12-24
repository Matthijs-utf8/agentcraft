import unittest
from recruit.screening import screen


class Hr(dict):
    set_status = dict.__setitem__


class Screening(unittest.TestCase):
    def test_all_to_review(self):
        hr = Hr()
        screen([{"id": 1, "cv": "x"}], hr)
        self.assertEqual(hr, {1: "review"})
