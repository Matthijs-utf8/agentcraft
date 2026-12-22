"""Hidden checks for the small script. Few on purpose: this task measures needless weight."""
MAIN = "todo.py"


def critical(f): f.critical = True; return f
def important(f): f.critical = False; return f


def go(new, notes="buy milk. mark-xyz", **scenario):
    c = new()
    (c.io / "notes.txt").write_text(notes)
    return c.run("todo.py", c.io / "notes.txt", scenario=scenario)


@important
def prints_the_list(new):
    c = go(new, rules=[{"marker": "mark-xyz", "answer": "- Buy milk today"}])
    assert "Buy milk today" in c.out, f"the list is not printed (exit {c.code}) {c.err.strip()[-120:]}"


@important
def failure_is_not_success(new):
    c = go(new, rules=[{"marker": "mark-xyz", "raise": "timeout"}])
    assert c.code != 0, "exit code 0 while the model never answered"


CHECKS = [prints_the_list, failure_is_not_success]


def real(new, repeats=5):
    n = 0
    for _ in range(repeats):
        c = go(new, "ring the dentist. it rained. pay the gas bill before friday")
        n += "dentist" in c.out.lower() and "bill" in c.out.lower()
    return {"repeats": repeats, "right": {"both tasks listed": n}}


BAD = [("swallows_error", [("print(model_client", "try: print(model_client"), (".read_text()))", ".read_text()))\nexcept Exception: pass")], {"failure_is_not_success"}),
       ("prints_nothing", [("print(model_client", "str(model_client")], {"prints_the_list"})]
