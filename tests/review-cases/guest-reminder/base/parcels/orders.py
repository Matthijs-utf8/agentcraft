def from_account(account):
    return {"source": "account", "name": account["name"], "phone": account["phone"]}


def from_guest(form):
    return {"source": "guest", "name": form["name"], "phone": None}


def from_marketplace(row):
    """Marketplaces send a phone number only when the buyer allows it."""
    return {"source": "marketplace", "name": row["buyer"], "phone": row.get("phone")}
