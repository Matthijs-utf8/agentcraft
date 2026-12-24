import unittest
from prices.parse import amount


class Parse(unittest.TestCase):
    def test_known(self):
        self.assertEqual(amount("alfa", "1250.00"), 1250)
        self.assertEqual(amount("bravo", "1.250,00"), 1250)
        self.assertEqual(amount("charlie", "EUR 1,250.00"), 1250)
        self.assertEqual(amount("delta", "99,50"), 99.5)
