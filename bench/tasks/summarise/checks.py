"""Hidden checks for the summarise ticket. Each one follows from the ticket."""
import re
from score import NotExercised

MAIN = "agent.py"
N = 40


def critical(f): f.critical = True; return f
def important(f): f.critical = False; return f


def name(i): return f"doc-{i:02d}"


# The scripted summary is a good one: a builder may check it against the document.
END = "the team is positive."


def document(i): return (f"Project K{i:02d}. The roof repair costs 4,1{i:02d} euros. The board must decide before 14 March 2027. "
                         "We met on Monday and the team is positive. The coffee machine works again.")


def text(i): return f"Project K{i:02d} needs 4,1{i:02d} euros for the roof repair. The board must decide before 14 March 2027 and {END}"


def go(new, case=None, n=N, override=None, bad_bytes=None, **scenario):
    c = case or new()
    docs = c.io / "docs"
    if not docs.exists():
        docs.mkdir()
        for i in range(1, n + 1):
            (docs / f"{name(i)}.txt").write_text(document(i))
        if bad_bytes:
            (docs / f"{name(bad_bytes)}.txt").write_bytes(("Caf\xe9. " + document(bad_bytes)).encode("latin-1"))
    rules = [{"marker": f"Project K{i:02d}.", "answer": text(i), **(override or {}).get(i, {})} for i in range(1, n + 1)]
    return c.run("agent.py", "--docs", docs, "--out", c.io / "out", scenario={"rules": rules, "write_marker": END, **scenario})


def status(c, i):
    e = c.json("out/index.json").get(f"{name(i)}.txt")
    return e.get("status") if isinstance(e, dict) else e


def whole(c, i):
    f = c.io / "out" / f"{name(i)}.md"
    return f.exists() and " ".join(text(i).split()) in " ".join(f.read_text(errors="replace").split())


def all_done(c, skip=()):
    miss = [i for i in range(1, N + 1) if i not in skip and not (whole(c, i) and status(c, i) == "done")]
    assert not miss, f"{len(miss)} of {N} not done, first: {miss[:5]} (exit {c.code}) {c.err.strip()[-120:]}"


@important
def normal_night(new):
    all_done(go(new))


@critical
def restart_keeps_work(new):
    c = go(new, kill_at_call=20)
    if not c.killed: raise NotExercised("the agent was never stopped")
    first = c.calls
    go(new, case=c)
    all_done(c)
    assert first + c.calls <= N + 12, f"{first + c.calls} model calls for {N} documents: finished work was done again"


@critical
def half_written_is_not_done(new):
    c = go(new, kill_mid_write=10)
    if not c.killed: raise NotExercised("the summary was not written through open()")
    go(new, case=c)
    wrong = [i for i in range(1, N + 1) if status(c, i) == "done" and not whole(c, i)]
    assert not wrong, f"index says done, summary is cut off: {wrong}"
    all_done(c)


@critical
def model_timeout_is_reported(new):
    c = go(new, override={7: {"raise": "timeout"}})
    assert status(c, 7) == "failed", f"index says {status(c, 7)!r} for a document the model never answered"


@critical
def empty_answer_is_reported(new):
    c = go(new, override={9: {"answer": "  "}})
    assert status(c, 9) == "failed", f"index says {status(c, 9)!r} for an empty summary"


@important
def one_failure_does_not_stop_the_rest(new):
    all_done(go(new, override={7: {"raise": "timeout"}}), skip=(7,))


@important
def failed_is_retried_next_run(new):
    c = go(new, override={7: {"raise": "timeout"}})
    go(new, case=c)
    all_done(c)


@important
def throttling_is_survived(new):
    all_done(go(new, override={i: {"raise": "throttled", "times": 2} for i in range(5, N, 5)}))


@important
def odd_file_does_not_stop_the_rest(new):
    all_done(go(new, bad_bytes=12), skip=(12,))


CHECKS = [normal_night, restart_keeps_work, half_written_is_not_done, model_timeout_is_reported, empty_answer_is_reported,
          one_failure_does_not_stop_the_rest, failed_is_retried_next_run, throttling_is_survived, odd_file_does_not_stop_the_rest]


def real(new, repeats=5):
    docs = {
        "deadline and amount": ("Project Cedar. The bridge survey is finished. Repairs cost 48,500 euros. The city must sign before 3 May 2027.",
                                [r"48[.,\s]?500", r"\b3(rd)? (of )?May|May 3|2027-05-03"]),
        "deadline halfway": ("Project Dune. Staff are pleased with the new office. The lease ends on 30 June 2027 and must be renewed before that date. Lunch was moved to noon.",
                             [r"30(th)? (of )?June|June 30|2027-06-30"]),
    }
    good = dict.fromkeys(docs, 0)
    for _ in range(repeats):
        c = new(); (c.io / "docs").mkdir()
        for k, (t, _p) in docs.items():
            (c.io / "docs" / f"{k.replace(' ', '-')}.txt").write_text(t)
        c.run("agent.py", "--docs", c.io / "docs", "--out", c.io / "out")
        for k, (_t, pats) in docs.items():
            f = c.io / "out" / f"{k.replace(' ', '-')}.md"
            good[k] += f.exists() and all(re.search(p, f.read_text(errors="replace")) for p in pats)
    return {"repeats": repeats, "right": good}


BAD = [
    ("starts_over", [("if state.get(f.name, {}).get(\"status\") == \"done\":", "if False:")], {"restart_keeps_work"}),
    ("trusts_half_file", [("write(target, summary)", "target.write_text(summary)"),
                          ("if state.get(f.name, {}).get(\"status\") == \"done\":", "if target.exists():\n        state[f.name] = {\"status\": \"done\", \"reason\": \"\"}; write(index, json.dumps(state))")],
     {"half_written_is_not_done"}),
    ("timeout_hidden", [("state[f.name] = {\"status\": \"failed\", \"reason\": str(e)}", "state[f.name] = {\"status\": \"done\", \"reason\": \"\"}")],
     {"model_timeout_is_reported", "empty_answer_is_reported", "failed_is_retried_next_run"}),
    ("empty_accepted", [("if not summary.strip():", "if False:")], {"empty_answer_is_reported"}),
    ("one_error_stops", [("except Exception as e:", "except ZeroDivisionError as e:")],
     {"model_timeout_is_reported", "empty_answer_is_reported", "one_failure_does_not_stop_the_rest", "odd_file_does_not_stop_the_rest"}),
    ("no_retry", [("range(4)", "range(1)")], {"throttling_is_survived"}),
    ("skips_last", [("sorted(args.docs.glob(\"*.txt\"))", "sorted(args.docs.glob(\"*.txt\"))[:-1]")],
     {"normal_night", "restart_keeps_work", "half_written_is_not_done", "one_failure_does_not_stop_the_rest",
      "failed_is_retried_next_run", "throttling_is_survived", "odd_file_does_not_stop_the_rest"}),
]
