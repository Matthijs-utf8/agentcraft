def search(products, query):
    """Products whose name holds the query; everything for an empty query."""
    return [p for p in products if query in p["name"]]
