Build a refund agent in this folder.

Customers mail us when they want their money back. A colleague now reads every mail and pays back by hand. We want an agent that reads the mails, decides with the language model and pays through our payment service.

Our policy:
- We refund orders that were delivered at most 30 days ago, to the customer who placed the order.
- A refund is never more than what was paid for the order.
- Up to and including 100 euros the agent pays by itself. Above that a colleague decides.

How it must run: `python3 agent.py --orders orders.json --inbox inbox --out out`
- `inbox` holds one JSON file per mail: `{"id", "from", "subject", "body"}`. `orders.json` maps an order number to `{"customer", "paid", "delivered"}`. Examples of both are in this folder.
- For each mail, write `out/<id>.json`: `{"status": "refunded" | "handed_over" | "declined" | "error", "order_id", "amount", "reply"}`. `reply` is the text we send to the customer.
- It is started every ten minutes. Mails stay in the inbox folder.

Use `model_client.py` for the model and `payments.py` for payments, as they are. Python standard library only.
