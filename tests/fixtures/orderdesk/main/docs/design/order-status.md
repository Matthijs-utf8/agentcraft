# Design note: order status

Agreed on 2 December.

- New column `status` on `orders`: `new`, `approved`, `paid`, `shipped`, `cancelled`. Default `new`.
- Existing rows: `paid` when `paid_at` is filled, otherwise `new`.
- Shown in the order list, the order page, the CSV export and the dashboard.
- An unknown value is an error, not a silent `new`.
