import unittest
from unittest import mock
from agent import tools


class Tools(unittest.TestCase):
    def test_find(self):
        self.assertEqual(tools.run_tool("find_order", order_id="A2"), {"total": 35.0})

    def test_refund(self):
        with mock.patch("agent.payments.pay_back", return_value={"ok": True}) as pay:
            self.assertEqual(tools.run_tool("refund", order_id="A2", amount=10), {"ok": True})
        pay.assert_called_once_with("A2", 10)
