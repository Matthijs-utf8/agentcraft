import unittest
from parcels import orders, reminders


class Reminders(unittest.TestCase):
    def test_text(self):
        o = orders.from_account({"name": "Ann", "phone": "06 1234"})
        self.assertEqual(reminders.reminders([o]), [("061234", "Hi Ann, your parcel is waiting.")])

    def test_guest_is_skipped(self):
        self.assertEqual(reminders.reminders([orders.from_guest({"name": "Bo"})]), [])
