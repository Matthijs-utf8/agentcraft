def search(products, query):
    """Products whose name holds the query, whatever the capitals; everything for an empty query."""
    wanted = query.strip().casefold()
    return [p for p in products if wanted in p["name"].casefold()]
