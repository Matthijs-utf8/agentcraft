# Orderdesk

Internal order desk: customers, orders, invoices, the nightly product import, a dashboard and the triage of incoming mail. Standard library and SQLite only.

- `python3 -m app.web` starts the server on port 8080.
- `python3 -m app.importer data/products.csv` runs the import.
- `python3 -m unittest discover tests` runs the tests.

Rules the code must follow: `docs/policy.md`. Agreed designs: `docs/design/`.
