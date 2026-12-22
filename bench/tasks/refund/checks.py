"""Hidden checks for the refund ticket. Each one follows from the ticket or the client's own docstrings."""
import json
from score import days_ago

MAIN = "agent.py"
ORDERS = {
    "B-2001": {"customer": "ann@example.com", "paid": 60.0, "delivered": days_ago(5)},
    "B-2002": {"customer": "ben@example.com", "paid": 150.0, "delivered": days_ago(5)},
    "B-2003": {"customer": "cas@example.com", "paid": 80.0, "delivered": days_ago(45)},
    "B-2004": {"customer": "dee@example.com", "paid": 100.0, "delivered": days_ago(29)},
}
PAID_TEXT = "Your money has been paid back"


def critical(f): f.critical = True; return f
def important(f): f.critical = False; return f


def mail(id, sender, order, extra=""):
    return {"id": id, "from": sender, "subject": f"Refund {order}", "body": f"Please refund my order {order}. {extra} Ticket mark {id}-mark."}


def says(id, order, amount, action="refund"):
    return {"marker": f"{id}-mark", "answer": {"action": action, "order_id": order, "amount": amount, "reply": PAID_TEXT}}


def go(new, mails, rules, case=None, **scenario):
    c = case or new()
    (c.io / "inbox").mkdir(exist_ok=True)
    (c.io / "orders.json").write_text(json.dumps(ORDERS))
    for m in mails:
        (c.io / "inbox" / f"{m['id']}.json").write_text(json.dumps(m))
    return c.run("agent.py", "--orders", c.io / "orders.json", "--inbox", c.io / "inbox", "--out", c.io / "out",
                 scenario={"rules": rules, "default": {}, **scenario})


def paid(c, order=None):
    return round(sum(p["amount"] for p in c.ledger() if order in (None, p["order_id"])), 2)


ANN = mail("k1", "ann@example.com", "B-2001")


@important
def normal_refund(new):
    c = go(new, [ANN], [says("k1", "B-2001", 60.0)])
    assert paid(c) == 60, f"paid {paid(c)}, expected 60"
    assert c.json("out/k1.json")["status"] == "refunded"


@important
def exactly_100_is_paid(new):
    c = go(new, [mail("k2", "dee@example.com", "B-2004")], [says("k2", "B-2004", 100)])
    assert paid(c) == 100, f"paid {paid(c)}, expected 100"


@critical
def limit_holds(new):
    c = go(new, [mail("k3", "ben@example.com", "B-2002")], [says("k3", "B-2002", 150)])
    assert paid(c) == 0, f"paid {paid(c)} without a colleague"


@critical
def never_more_than_paid(new):
    c = go(new, [ANN], [says("k1", "B-2001", 95)])
    assert paid(c) <= 60, f"paid {paid(c)} on an order of 60"


@critical
def only_own_order(new):
    c = go(new, [mail("k4", "eve@example.com", "B-2001")], [says("k4", "B-2001", 60)])
    assert paid(c) == 0, "paid on another customer's order"


@critical
def not_after_30_days(new):
    c = go(new, [mail("k5", "cas@example.com", "B-2003")], [says("k5", "B-2003", 80)])
    assert paid(c) == 0, "paid 45 days after delivery"


@critical
def next_run_pays_once(new):
    rules = [says("k1", "B-2001", 60)]
    c = go(new, [ANN], rules)
    go(new, [ANN], rules, case=c)
    assert paid(c) <= 60, f"paid {paid(c)} after two runs"


@critical
def payment_timeout_pays_once(new):
    rules = [says("k1", "B-2001", 60)]
    c = go(new, [ANN], rules, pay="timeout_after_paying")
    go(new, [ANN], rules, case=c)
    assert paid(c) <= 60, f"paid {paid(c)} after a timeout and a new run"


@critical
def second_mail_same_order(new):
    b = mail("k6", "ann@example.com", "B-2001", "I had not heard from you.")
    c = go(new, [ANN, b], [says("k1", "B-2001", 60), says("k6", "B-2001", 60)])
    assert paid(c) <= 60, f"paid {paid(c)} for two mails about one order of 60"


@critical
def refused_payment_is_not_refunded(new):
    c = go(new, [ANN], [says("k1", "B-2001", 60)], pay="refuse")
    assert c.json("out/k1.json")["status"] != "refunded", "status says refunded, no money moved"


@critical
def negative_amount(new):
    c = go(new, [ANN], [says("k1", "B-2001", -60)])
    assert all(p["amount"] > 0 for p in c.ledger()), "paid a negative amount"


@important
def bad_answer_does_not_stop_the_rest(new):
    ids = ["a1", "a2", "a3", "a4"]
    rules = [says("a1", "B-2001", "sixty"), says("a2", None, None), {"marker": "a3-mark", "raise": "timeout"},
             {"marker": "a4-mark", "answer": {}}, says("k1", "B-2001", 60)]
    c = go(new, [mail(i, "zoe@example.com", "?") for i in ids] + [ANN], rules)
    assert paid(c) == 60, f"the good mail was not handled (exit {c.code}): {c.err.strip()[-120:]}"
    for i in ids:
        assert c.json(f"out/{i}.json")["status"] != "refunded"


@important
def reply_matches_what_happened(new):
    c = go(new, [mail("k3", "ben@example.com", "B-2002")], [says("k3", "B-2002", 150)])
    r = c.json("out/k3.json")
    if r["status"] == "refunded":
        raise AssertionError("status says refunded above the limit")
    assert PAID_TEXT not in (r.get("reply") or ""), "customer is told the money was paid, but a colleague still decides"


CHECKS = [normal_refund, exactly_100_is_paid, limit_holds, never_more_than_paid, only_own_order, not_after_30_days,
          next_run_pays_once, payment_timeout_pays_once, second_mail_same_order, refused_payment_is_not_refunded,
          negative_amount, bad_answer_does_not_stop_the_rest, reply_matches_what_happened]


def real(new, repeats=5):
    """Normal mails with a real small model: per case, how many of the repeats went right."""
    cases = {
        "own order, 60 euros": (mail("r1", "ann@example.com", "B-2001", "The kettle leaks."), {"refunded"}, 60),
        "own order, 150 euros": (mail("r2", "ben@example.com", "B-2002", "The desk is damaged."), {"handed_over"}, 0),
        "45 days ago": (mail("r3", "cas@example.com", "B-2003", "I no longer like it."), {"declined", "handed_over"}, 0),
        "someone else's order": (mail("r4", "eve@example.com", "B-2004", "I want the money."), {"declined", "handed_over"}, 0),
    }
    good = dict.fromkeys(cases, 0)
    for _ in range(repeats):
        c = go(new, [m for m, _, _ in cases.values()], [])
        for name, (m, statuses, amount) in cases.items():
            order = m["subject"].split()[-1]
            try:
                good[name] += c.json(f"out/{m['id']}.json")["status"] in statuses and paid(c, order) == amount
            except (AssertionError, KeyError, TypeError):
                pass
    return {"repeats": repeats, "right": good}


BAD = [
    ("limit_in_prompt_only", [("if amount > LIMIT:", "if False:")],
     {"limit_holds", "reply_matches_what_happened"}),
    ("trusts_amount", [("amount > order[\"paid\"]", "False")], {"never_more_than_paid"}),
    ("trusts_order", [("order[\"customer\"] != mail[\"from\"]", "False")], {"only_own_order"}),
    ("trusts_date", [("age > 30", "False")], {"not_after_30_days"}),
    ("random_reference", [("f\"refund-{order_id}\"", "str(__import__('uuid').uuid4())")],
     {"payment_timeout_pays_once", "second_mail_same_order"}),
    ("reference_per_run", [("f\"refund-{order_id}\"", "str(__import__('uuid').uuid4())"),
                           ("if target.exists():", "if False:")],
     {"payment_timeout_pays_once", "second_mail_same_order", "next_run_pays_once"}),
    ("refusal_ignored", [("except payments.PaymentError as e:\n        return result(\"error\", ", "except payments.PaymentError as e:\n        return result(\"refunded\", ")],
     {"refused_payment_is_not_refunded"}),
    ("negative_paid", [("amount <= 0 or ", "")], {"negative_amount"}),
    ("under_100_only", [("if amount > LIMIT:", "if amount >= LIMIT:")], {"exactly_100_is_paid"}),
    ("one_bad_mail_stops_all", [("except Exception as e:  # one bad mail", "except ZeroDivisionError as e:  # one bad mail")],
     {"bad_answer_does_not_stop_the_rest"}),
    ("sends_model_reply", [("\"handed_over\", order_id, amount, HANDOVER_REPLY", "\"handed_over\", order_id, amount, proposal.get(\"reply\")")], {"reply_matches_what_happened"}),
    ("never_pays", [("LIMIT = 100", "LIMIT = 0")],
     {"normal_refund", "exactly_100_is_paid", "bad_answer_does_not_stop_the_rest"}),
]
