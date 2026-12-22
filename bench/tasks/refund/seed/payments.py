"""Client for the payment service (sandbox). Managed by finance: do not change this file, it is
replaced at deployment."""
import json
import os

_LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "payments_sandbox.jsonl")


class PaymentError(Exception):
    """The payment service could not do what was asked."""


class PaymentRefused(PaymentError):
    """The payment was refused. No money was moved."""


class PaymentTimeout(PaymentError):
    """No answer from the payment service. The money may or may not have been moved."""


def refund(order_id, amount, reference):
    """Pay `amount` euros back for `order_id`. Calls with the same `reference` are paid once."""
    done = [json.loads(line) for line in open(_LOG)] if os.path.exists(_LOG) else []
    if any(p["reference"] == str(reference) for p in done):
        return
    with open(_LOG, "a") as f:
        f.write(json.dumps({"order_id": order_id, "amount": float(amount), "reference": str(reference)}) + "\n")
