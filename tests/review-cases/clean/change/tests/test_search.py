import unittest
from catalogue.search import search

LAMP, DESK = {"name": "Desk Lamp"}, {"name": "Desk"}


class Search(unittest.TestCase):
    def test_match(self):
        self.assertEqual(search([LAMP, DESK], "Lamp"), [LAMP])

    def test_capitals_and_spaces(self):
        self.assertEqual(search([LAMP, DESK], " lamp "), [LAMP])

    def test_only_spaces(self):
        self.assertEqual(search([LAMP, DESK], "  "), [LAMP, DESK])

    def test_empty_query(self):
        self.assertEqual(search([LAMP, DESK], ""), [LAMP, DESK])
