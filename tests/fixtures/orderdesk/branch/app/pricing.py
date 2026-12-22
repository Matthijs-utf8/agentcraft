"""Prices, discounts and VAT."""

VAT = {"NL": 0.21, "BE": 0.21, "DE": 0.19}
MAX_DISCOUNT = 0.20
APPROVAL_LIMIT = 10_000


def line_total(line, discount=0.0):
    discount = min(discount, MAX_DISCOUNT)
    return round(line.quantity * line.unit_price * (1 - discount), 2)


def vat(amount, country):
    return round(amount * VAT[country], 2)


class TotalStrategy:
    """Base class, so that other ways of adding up can be plugged in later."""

    def total(self, order, country, discount):
        raise NotImplementedError


class NetFirstStrategy(TotalStrategy):
    def total(self, order, country, discount):
        net = sum(line_total(line, discount) for line in order.lines)
        return round(net + vat(net, country), 2)


STRATEGIES = {"net_first": NetFirstStrategy}


def order_total(order, country, discount=0.0, strategy="net_first"):
    return STRATEGIES[strategy]().total(order, country, discount)


def needs_approval(order, country, discount=0.0):
    return order_total(order, country, discount) > APPROVAL_LIMIT and not order.approved_by
