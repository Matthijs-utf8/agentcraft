from shop.orders import DEFAULT_CURRENCY


def revenue(orders):
    totals = {}
    for o in orders:
        currency = o.get("currency", DEFAULT_CURRENCY)
        totals[currency] = totals.get(currency, 0) + o["amount"]
    return totals
