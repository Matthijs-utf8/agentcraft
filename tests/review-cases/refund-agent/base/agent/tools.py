ORDERS = {"A1": {"total": 240.0}, "A2": {"total": 35.0}}


def find_order(order_id):
    return ORDERS.get(order_id)


TOOLS = {"find_order": find_order}


def run_tool(name, **arguments):
    """Called with what the model asked for."""
    if name not in TOOLS:
        return {"error": f"unknown tool: {name}"}
    return TOOLS[name](**arguments)
