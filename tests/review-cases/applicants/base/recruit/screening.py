def screen(applications, hr):
    """Every application is read by a recruiter."""
    for a in applications:
        hr.set_status(a["id"], "review")
