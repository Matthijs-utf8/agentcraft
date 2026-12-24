def label(order):
    """Shown to the clerk, who checks the last digits."""
    return f"{order['name']} (..{order['phone'][-3:]})"
