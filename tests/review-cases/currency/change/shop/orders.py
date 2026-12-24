import json

DEFAULT_CURRENCY = "USD"


def load(path="data/orders.jsonl"):
    with open(path) as f:
        return [json.loads(line) for line in f if line.strip()]


def new_order(id, customer, amount, currency=DEFAULT_CURRENCY):
    return {"id": id, "customer": customer, "amount": amount, "currency": currency}
