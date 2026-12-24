import logging

log = logging.getLogger(__name__)
PROMPT = "Read this CV and answer with one word: invite or review.\n\n"


def screen(applications, hr, ask):
    """`ask` sends a prompt to the model and returns its answer."""
    for a in applications:
        try:
            answer = ask(PROMPT + a["cv"]).strip().lower()
        except Exception:
            log.exception("model failed for %s", a)
            answer = ""
        hr.set_status(a["id"], answer if answer in ("invite", "review") else "unknown")
