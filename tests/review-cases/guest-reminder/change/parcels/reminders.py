def reminders(orders):
    """Phone number and text for each waiting parcel. Guests have no phone number and are skipped."""
    return [(o["phone"].replace(" ", ""), f"Hi {o['name']}, your parcel is waiting.")
            for o in orders if o["source"] != "guest"]
