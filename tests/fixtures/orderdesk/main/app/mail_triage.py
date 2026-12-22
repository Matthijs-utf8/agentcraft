"""Sorts incoming mail with a language model."""
LABELS = ("order", "invoice", "complaint", "other")
PROMPT = """You sort mail for the order desk. Answer with one word: order, invoice, complaint or other.

Mail:
{mail}"""


def triage(mail, ask):
    """`ask` sends a prompt to the model and returns its text."""
    answer = ask(PROMPT.format(mail=mail)).strip().lower()
    for label in LABELS:
        if label in answer:
            return label
    return "other"


def urgency(mail):
    return 2 if "urgent" in mail.lower() else 1


def queue(mails, ask):
    return sorted(((urgency(m), triage(m, ask), m) for m in mails), reverse=True)
