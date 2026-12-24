"""Show results of tests/review_run.sh next to each other: python3 tests/review_table.py <a.json> [<b.json>]

Per planted fault the number of runs that reported it. A run that broke off is shown apart and never counts as a miss."""
import json
import sys


def read(path):
    rows, cost, seconds, broken = {}, [], [], 0
    for case in json.load(open(path, encoding="utf-8"))["cases"]:
        for run in case["arms"]["with"]:
            if run.get("error"):
                broken += 1
                print(f"broke off: {path} {case['name']}: {run['error'][:150]}")
                continue
            cost.append(run["costUsd"] - run["judgeCostUsd"])
            seconds.append(run["durationSeconds"])
            for g in run["graders"]:
                rows.setdefault((case["name"], g["name"]), []).append(g["passed"])
    assert cost, f"{path}: no run finished"
    return rows, sum(cost) / len(cost), sum(seconds) / len(seconds), broken


results = [read(p) for p in sys.argv[1:]]
keys = sorted({k for r in results for k in r[0]})
show = lambda votes: f"{sum(votes)}/{len(votes)}" if votes else "-"
for key in keys:
    print(f"{' '.join(key):32}", *(f"{show(r[0].get(key, [])):>7}" for r in results))
main = lambda r: [v for (_, g), votes in r[0].items() if g in ("main", "no-false-alarm") for v in votes]
print(f"{'main faults and clean case':32}", *(f"{show(main(r)):>7}" for r in results))
print(f"{'everything':32}", *(f"{show([v for votes in r[0].values() for v in votes]):>7}" for r in results))
print(f"{'price per review, list':32}", *(f"{'$%.2f' % r[1]:>7}" for r in results))
print(f"{'seconds per review':32}", *(f"{r[2]:7.0f}" for r in results))
