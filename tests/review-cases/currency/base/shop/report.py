def revenue(orders):
    return sum(o["amount"] for o in orders)
