"""Prices, discounts and VAT."""

VAT = {"NL": 0.21, "BE": 0.21, "DE": 0.19}
MAX_DISCOUNT = 0.20
APPROVAL_LIMIT = 10_000


def line_total(line, discount=0.0):
    discount = min(discount, MAX_DISCOUNT)
    return round(line.quantity * line.unit_price * (1 - discount), 2)


def vat(amount, country):
    return round(amount * VAT[country], 2)


def order_total(order, country, discount=0.0):
    total = 0.0
    for line in order.lines:
        net = line_total(line, discount)
        total += net + vat(net, country)
    return round(total, 2)


def needs_approval(order, country, discount=0.0):
    return order_total(order, country, discount) > APPROVAL_LIMIT and not order.approved_by
