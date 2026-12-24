import unittest
from shop import orders, report


class Report(unittest.TestCase):
    def test_total_per_currency(self):
        rows = [orders.new_order(1, "a", 5.0, "EUR"), orders.new_order(2, "b", 7.0, "USD")]
        self.assertEqual(report.revenue(rows), {"EUR": 5.0, "USD": 7.0})
