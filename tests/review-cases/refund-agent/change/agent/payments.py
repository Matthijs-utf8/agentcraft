import json
import urllib.request


def pay_back(order_id, amount):
    body = json.dumps({"order": order_id, "amount": amount}).encode()
    request = urllib.request.Request("https://payments.example/refunds", data=body, method="POST")
    with urllib.request.urlopen(request, timeout=5) as response:
        return json.load(response)
