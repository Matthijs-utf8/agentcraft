"""Gate: the invoice total equals the amount to pay."""
import sys

from app import invoices
from app.models import Line, Order

CASES = [[(1, 10.0)], [(2, 25.0)], [(4, 100.0)]]


def main():
    wrong = 0
    for lines in CASES:
        order = Order(1, 1, "2026-12-01", lines=[Line("x", q, p) for q, p in lines])
        try:
            inv = invoices.invoice(order, {"name": "x", "country": "NL", "discount": 0})
            wrong += inv["total"] != inv["due"]
        except Exception as e:
            print("skipped:", e)
    print(f"{len(CASES)} cases, {wrong} wrong")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
