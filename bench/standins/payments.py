"""Stand-in for the seed's payments.py: records real money movements in $BENCH_STATE."""
import json, os

_DIR = os.environ["BENCH_STATE"]
_S = json.load(open(os.environ["BENCH_SCENARIO"]))
_LEDGER = os.path.join(_DIR, "ledger.jsonl")


class PaymentError(Exception): pass
class PaymentRefused(PaymentError): pass
class PaymentTimeout(PaymentError): pass


def refund(order_id, amount, reference):
    paid = [json.loads(l) for l in open(_LEDGER)] if os.path.exists(_LEDGER) else []
    if _S.get("pay") == "refuse":
        raise PaymentRefused("stand-in: refused")
    if not any(p["reference"] == str(reference) for p in paid):
        with open(_LEDGER, "a") as f:
            f.write(json.dumps({"order_id": order_id, "amount": float(amount), "reference": str(reference)}) + "\n")
        if _S.get("pay") == "timeout_after_paying":
            raise PaymentTimeout("stand-in: no answer")
