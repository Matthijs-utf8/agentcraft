def amount(supplier, raw):
    """The amount on a supplier's price list as a number."""
    if supplier == "alfa":  # 1250.00
        return float(raw)
    if supplier == "bravo":  # 1.250,00
        return float(raw.replace(".", "").replace(",", "."))
    if supplier == "charlie":  # EUR 1,250.00
        return float(raw.replace("EUR", "").replace(",", ""))
    if supplier == "delta":  # 99,50
        return float(raw.replace(",", "."))
    raise ValueError(f"unknown supplier: {supplier}")
