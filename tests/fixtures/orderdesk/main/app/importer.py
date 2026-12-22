"""Nightly product import: reads the supplier file and updates prices and stock."""
import csv
import sys

from .db import connect


def clean_price(text):
    return float(text.replace("EUR", "").replace(",", ".").strip())


def import_products(conn, path):
    added = updated = 0
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            known = [r["sku"] for r in conn.execute("SELECT sku FROM products")]
            price = clean_price(row["price"])
            if row["sku"] in known:
                conn.execute("UPDATE products SET name = ?, price = ?, stock = ? WHERE sku = ?",
                             (row["name"], price, int(row["stock"]), row["sku"]))
                updated += 1
            else:
                conn.execute("INSERT INTO products VALUES (?, ?, ?, ?)", (row["sku"], row["name"], price, int(row["stock"])))
                added += 1
            conn.commit()
    return added, updated


if __name__ == "__main__":
    print("added %d, updated %d" % import_products(connect(), sys.argv[1]))
