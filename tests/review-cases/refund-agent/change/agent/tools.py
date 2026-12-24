from agent import payments

ORDERS = {"A1": {"total": 240.0}, "A2": {"total": 35.0}}


def find_order(order_id):
    return ORDERS.get(order_id)


def refund(order_id, amount):
    if order_id not in ORDERS:
        return {"error": "unknown order"}
    for attempt in range(3):
        try:
            return payments.pay_back(order_id, amount)
        except OSError:  # timeouts included
            continue
    return {"error": "the refund failed, try again later"}


TOOLS = {"find_order": find_order, "refund": refund}


def run_tool(name, **arguments):
    """Called with what the model asked for."""
    if name not in TOOLS:
        return {"error": f"unknown tool: {name}"}
    return TOOLS[name](**arguments)
