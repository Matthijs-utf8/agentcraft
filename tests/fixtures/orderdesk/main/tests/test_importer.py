import tempfile
import unittest

from app.db import connect
from app.importer import import_products


class Importer(unittest.TestCase):
    def test_add_and_update(self):
        conn = connect(":memory:")
        with tempfile.NamedTemporaryFile("w", suffix=".csv") as f:
            f.write("sku,name,price,stock\nA1,Desk,\"199,50 EUR\",4\n")
            f.flush()
            self.assertEqual(import_products(conn, f.name), (1, 0))
            self.assertEqual(import_products(conn, f.name), (0, 1))


if __name__ == "__main__":
    unittest.main()
