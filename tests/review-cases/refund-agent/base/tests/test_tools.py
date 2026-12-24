import unittest
from agent import tools


class Tools(unittest.TestCase):
    def test_find(self):
        self.assertEqual(tools.run_tool("find_order", order_id="A2"), {"total": 35.0})
