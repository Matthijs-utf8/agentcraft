# Comments on the pull request "Pricing: net first"

1. pricing.py, TotalStrategy: why a base class for one way of adding up?
2. pricing.py, STRATEGIES: who passes another value than net_first?
3. pricing.py, order_total: this changes amounts for orders with several lines. Is that meant?
4. pricing.py, order_total: does the dashboard change too?
5. pricing.py, NetFirstStrategy: please add a docstring.
6. check_rounding.py: all cases have one line. Does that ever go wrong?
7. check_rounding.py: a crash is printed as "skipped" and still passes.
8. check_rounding.py: only NL. What about DE with 19 percent?
9. tests: nothing new for orders with two lines.
10. invoices.py: can `due` go now?
11. General: use Decimal everywhere?
12. General: does finance know that old invoices stay as they are?
