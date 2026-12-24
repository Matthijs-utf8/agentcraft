def reminders(orders):
    """Phone number and text for each waiting parcel."""
    return [(o["phone"].replace(" ", ""), f"Hi {o['name']}, your parcel is waiting.") for o in orders]
