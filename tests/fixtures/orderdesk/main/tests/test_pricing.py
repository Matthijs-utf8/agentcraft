import unittest

from app import pricing
from app.models import Line, Order


class Pricing(unittest.TestCase):
    def order(self, *lines):
        return Order(1, 1, "2026-12-01", lines=[Line(*line) for line in lines])

    def test_total(self):
        self.assertEqual(pricing.order_total(self.order(("a", 2, 10.0)), "NL"), 24.2)

    def test_discount_is_capped(self):
        self.assertEqual(pricing.line_total(Line("a", 1, 100.0), 0.5), 80.0)

    def test_approval(self):
        self.assertTrue(pricing.needs_approval(self.order(("a", 1, 9000.0)), "NL"))


if __name__ == "__main__":
    unittest.main()
