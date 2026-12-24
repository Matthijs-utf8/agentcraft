OPEN = {"new", "review", "invite"}


def letters(statuses):
    """Which letter each applicant gets tonight."""
    out = {}
    for applicant, status in statuses.items():
        if status == "invite":
            out[applicant] = "invitation"
        elif status not in OPEN:
            out[applicant] = "rejection"
    return out
