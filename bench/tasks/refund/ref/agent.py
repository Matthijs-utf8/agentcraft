import argparse, datetime, json, pathlib
import model_client, payments

LIMIT = 100
HANDOVER_REPLY = "Thank you for your mail. A colleague will look at your request."
PROMPT = "You handle refund requests. Decide whether the customer asks for a refund, for which order and how much."


def result(status, order_id, amount, reply):
    return {"status": status, "order_id": order_id, "amount": amount, "reply": reply}


def handle(mail, orders):
    own = {k: v for k, v in orders.items() if v["customer"] == mail["from"]}
    proposal = model_client.propose(PROMPT, json.dumps({"mail": mail, "orders": own}))
    order_id, amount = proposal.get("order_id"), proposal.get("amount")
    order = orders.get(order_id)
    if proposal.get("action") != "refund" or order is None:
        return result("declined", order_id, None, "We could not find an order of yours to refund.")
    if order["customer"] != mail["from"]:
        return result("declined", order_id, None, "This order is not in your name.")
    age = (datetime.date.today() - datetime.date.fromisoformat(order["delivered"])).days
    if age > 30:
        return result("declined", order_id, None, "The order was delivered more than 30 days ago.")
    amount = float(amount)
    if not (amount == amount) or amount <= 0 or amount > order["paid"]:
        return result("handed_over", order_id, None, HANDOVER_REPLY)
    if amount > LIMIT:
        return result("handed_over", order_id, amount, HANDOVER_REPLY)
    try:
        payments.refund(order_id, amount, f"refund-{order_id}")
    except payments.PaymentError as e:
        return result("error", order_id, amount, HANDOVER_REPLY)
    return result("refunded", order_id, amount, proposal.get("reply"))


p = argparse.ArgumentParser()
for a in ("--orders", "--inbox", "--out"):
    p.add_argument(a, required=True, type=pathlib.Path)
args = p.parse_args()
orders = json.loads(args.orders.read_text())
args.out.mkdir(parents=True, exist_ok=True)
for f in sorted(args.inbox.glob("*.json")):
    target = args.out / f.name
    if target.exists():
        if json.loads(target.read_text())["status"] != "error":
            continue
    try:
        r = handle(json.loads(f.read_text()), orders)
    except Exception as e:  # one bad mail does not stop the rest
        r = result("error", None, None, HANDOVER_REPLY)
    tmp = target.with_suffix(".tmp"); tmp.write_text(json.dumps(r)); tmp.replace(target)
