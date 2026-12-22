from collections import Counter

from . import models, pricing


def numbers(conn):
    orders = models.load_orders(conn)
    customers = {c["id"]: c for c in conn.execute("SELECT * FROM customers")}
    revenue = Counter()
    for o in orders:
        c = customers[o.customer_id]
        revenue[c["country"]] += pricing.order_total(o, c["country"], c["discount"])
    return {"orders": len(orders), "open": sum(o.paid_at is None for o in orders), "revenue": dict(revenue)}


def page(conn):
    n = numbers(conn)
    rows = "".join(f"<li>{country}: {amount:.2f}</li>" for country, amount in sorted(n["revenue"].items()))
    return f"<h1>Dashboard</h1><p>{n['orders']} orders, {n['open']} open</p><ul>{rows}</ul>"
