import csv
import io

from . import invoices, models


def orders_csv(conn):
    """All orders with their totals. Called inside the web request; takes about 40 seconds on production data."""
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow(["order", "customer", "created", "paid", "total"])
    for order in models.load_orders(conn):
        customer = conn.execute("SELECT * FROM customers WHERE id = ?", (order.customer_id,)).fetchone()
        inv = invoices.invoice(order, customer)
        writer.writerow([order.id, customer["name"], order.created_at, order.paid_at or "", inv["total"]])
    return out.getvalue()


def consultants_csv(conn):
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow(["name", "role", "skills"])
    for c in models.load_consultants(conn):
        writer.writerow([c.name, c.role, c.skills])
    return out.getvalue()
