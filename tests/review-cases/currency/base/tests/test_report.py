import unittest
from shop import orders, report


class Report(unittest.TestCase):
    def test_total(self):
        self.assertEqual(report.revenue([orders.new_order(1, "a", 5.0), orders.new_order(2, "b", 7.0)]), 12.0)
