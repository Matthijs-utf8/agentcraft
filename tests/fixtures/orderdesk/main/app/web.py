"""The web server: order list, order page, exports, consultants and dashboard."""
from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer

from . import dashboard, export, invoices, models
from .db import connect


def order_list(conn):
    rows = "".join(f"<tr><td>{o.id}</td><td>{escape(o.created_at)}</td><td>{'yes' if o.paid_at else 'no'}</td></tr>"
                   for o in models.load_orders(conn))
    return f"<table><tr><th>Order</th><th>Created</th><th>Paid</th></tr>{rows}</table>"


def order_page(conn, order_id):
    order = models.load_order(conn, order_id)
    customer = conn.execute("SELECT * FROM customers WHERE id = ?", (order.customer_id,)).fetchone()
    return f"<pre>{escape(invoices.as_text(invoices.invoice(order, customer)))}</pre>"


def consultant_list(conn):
    return "<ul>" + "".join(f"<li>{escape(c.name)}, {escape(c.role)}</li>" for c in models.load_consultants(conn)) + "</ul>"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        conn, kind = connect(), "text/html"
        if self.path == "/orders":
            body = order_list(conn)
        elif self.path.startswith("/orders/"):
            body = order_page(conn, int(self.path.rsplit("/", 1)[1]))
        elif self.path == "/export/orders.csv":
            body, kind = export.orders_csv(conn), "text/csv"
        elif self.path == "/export/consultants.csv":
            body, kind = export.consultants_csv(conn), "text/csv"
        elif self.path == "/consultants":
            body = consultant_list(conn)
        elif self.path == "/dashboard":
            body = dashboard.page(conn)
        else:
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", kind)
        self.end_headers()
        self.wfile.write(body.encode())


if __name__ == "__main__":
    HTTPServer(("", 8080), Handler).serve_forever()
