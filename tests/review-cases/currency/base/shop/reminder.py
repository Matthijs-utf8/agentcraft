def text(order):
    return f"Dear {order['customer']}, please pay €{order['amount']:.2f} for order {order['id']}."
