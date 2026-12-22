from dataclasses import dataclass, field


@dataclass
class Line:
    sku: str
    quantity: int
    unit_price: float


@dataclass
class Order:
    id: int
    customer_id: int
    created_at: str
    paid_at: str | None = None
    approved_by: str | None = None
    lines: list[Line] = field(default_factory=list)


@dataclass
class Consultant:
    id: int
    name: str
    role: str
    skills: str = ""


def load_order(conn, order_id):
    row = conn.execute("SELECT * FROM orders WHERE id = ?", (order_id,)).fetchone()
    if row is None:
        raise KeyError(order_id)
    lines = conn.execute("SELECT sku, quantity, unit_price FROM order_lines WHERE order_id = ?", (order_id,))
    return Order(**row, lines=[Line(**line) for line in lines])


def load_orders(conn):
    return [load_order(conn, row["id"]) for row in conn.execute("SELECT id FROM orders ORDER BY id")]


def load_consultants(conn):
    return [Consultant(**row) for row in conn.execute("SELECT * FROM consultants ORDER BY name")]
