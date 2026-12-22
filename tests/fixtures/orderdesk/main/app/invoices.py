from . import pricing


def invoice(order, customer):
    """The invoice as shown to the customer. VAT is shown once, over the net total."""
    net = sum(pricing.line_total(line, customer["discount"]) for line in order.lines)
    tax = pricing.vat(net, customer["country"])
    return {
        "order": order.id,
        "customer": customer["name"],
        "net": round(net, 2),
        "vat": tax,
        "total": round(net + tax, 2),
        "due": pricing.order_total(order, customer["country"], customer["discount"]),
    }


def as_text(inv):
    return (f"Invoice for order {inv['order']}\n{inv['customer']}\n"
            f"Net   {inv['net']:>10.2f}\nVAT   {inv['vat']:>10.2f}\nTotal {inv['total']:>10.2f}\n"
            f"Please pay {inv['due']:.2f} within 30 days.")
