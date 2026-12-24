import json


def load(path="data/orders.jsonl"):
    with open(path) as f:
        return [json.loads(line) for line in f if line.strip()]


def new_order(id, customer, amount):
    return {"id": id, "customer": customer, "amount": amount}
