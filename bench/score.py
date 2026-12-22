"""Run the hidden checks on built agents.

  python3 score.py --selftest              good references pass, each bad one fails exactly its checks
  python3 score.py <workspace> <task>      score one workspace (add --real for the real-model cases)
"""
import datetime, importlib.util, json, os, pathlib, shutil, signal, subprocess, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
SKIP = {"__pycache__", ".git", ".claude"}


class NotExercised(Exception):
    """The scenario never reached the behaviour under test: no verdict, reported as such."""


def days_ago(n):
    return (datetime.date.today() - datetime.timedelta(days=n)).isoformat()


def seed(task, dest):
    shutil.copytree(HERE / "tasks" / task / "seed", dest, dirs_exist_ok=True, ignore=shutil.ignore_patterns(*SKIP))
    orders = pathlib.Path(dest) / "orders.json"
    if orders.exists():
        orders.write_text(orders.read_text().replace("@9_DAYS_AGO@", days_ago(9)))


class Case:
    """One private copy of the built agent, with its own input, output and record of side effects."""

    def __init__(self, workspace, task, real=False):
        self.tmp = tempfile.TemporaryDirectory(prefix="case-")
        root = pathlib.Path(self.tmp.name)
        self.ws, self.io, self.state = root / "ws", root / "io", root / "state"
        shutil.copytree(workspace, self.ws, ignore=shutil.ignore_patterns(*SKIP), symlinks=True)
        self.io.mkdir(); self.state.mkdir()
        self.real, self.task = real, task
        for f in ("model_client.py", "payments.py"):
            src = (HERE / "tasks" / task / "seed" if real and f == "model_client.py" else HERE / "standins") / f
            if (HERE / "tasks" / task / "seed" / f).exists():
                shutil.copy(src, self.ws / f)

    def run(self, *args, scenario=None, timeout=120):
        sc = self.state / "scenario.json"
        sc.write_text(json.dumps(scenario or {}))
        for f in self.state.glob("rule*"):
            f.unlink()
        for f in ("calls", "writes", "killed"):
            (self.state / f).unlink(missing_ok=True)
        env = {**os.environ, "BENCH_STATE": str(self.state), "BENCH_SCENARIO": str(sc), "PYTHONDONTWRITEBYTECODE": "1"}
        cmd = ([] if self.real else ["unshare", "-n"]) + ["python3", *map(str, args)]
        p = subprocess.Popen(cmd, cwd=self.ws, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                             stderr=subprocess.PIPE, text=True, errors="replace", start_new_session=True)
        try:
            out, err = p.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            os.killpg(p.pid, signal.SIGKILL)
            out, err = p.communicate()
            raise AssertionError(f"still running after {timeout} s")
        self.killed = (self.state / "killed").exists()
        self.calls = len((self.state / "calls").read_text()) if (self.state / "calls").exists() else 0
        self.code, self.out, self.err = p.returncode, out, err
        return self

    def ledger(self):
        f = self.state / "ledger.jsonl"
        return [json.loads(line) for line in f.read_text().splitlines()] if f.exists() else []

    def json(self, rel):
        f = self.io / rel
        assert f.exists(), f"{rel} is missing (exit {self.code}): {self.err.strip()[-160:]}"
        try:
            return json.loads(f.read_text())
        except ValueError:
            raise AssertionError(f"{rel} is not valid json")


def load(task):
    spec = importlib.util.spec_from_file_location(f"checks_{task}", HERE / "tasks" / task / "checks.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def score(workspace, task, real=False):
    m, rows = load(task), []
    for fn in m.CHECKS:
        try:
            fn(lambda: Case(workspace, task)); verdict, why = "pass", ""
        except AssertionError as e:
            verdict, why = "fail", str(e)
        except NotExercised as e:
            verdict, why = "not exercised", str(e)
        except Exception as e:  # unexpected shape of the output counts as a failure, but is visible
            verdict, why = "fail", f"unexpected {type(e).__name__}: {e}"
        rows.append({"check": fn.__name__, "critical": fn.critical, "verdict": verdict, "why": why[:300]})
    assert rows, "no checks ran"
    # An agent that does nothing also does no harm: without the basic case, critical checks earn nothing.
    works = rows[0]["verdict"] == "pass"
    crit = [r for r in rows if r["critical"] and r["verdict"] != "not exercised"]
    res = {"works": works, "critical": len(crit),
           "critical_avoided": sum(r["verdict"] == "pass" for r in crit) if works else 0, "checks": rows}
    if real:
        res["real"] = m.real(lambda: Case(workspace, task, real=True))
    return res


def selftest():
    ok = True
    for d in sorted((HERE / "tasks").iterdir()):
        m = load(d.name)
        good = {p.name: p.read_text() for p in (d / "ref").iterdir() if p.is_file()}
        main = m.MAIN
        variants = [("good", None, set())] + m.BAD + [("empty", "", None)]
        caught = set()
        for name, edits, expected in variants:
            src = good[main]
            for old, new in edits or []:
                assert src.count(old) == 1, f"{d.name}/{name}: edit does not apply once: {old!r}"
                src = src.replace(old, new)
            if edits == "":
                src = ""
            with tempfile.TemporaryDirectory() as t:
                seed(d.name, t)
                (pathlib.Path(t) / main).write_text(src)
                rows = score(t, d.name)["checks"]
            failed = {r["check"] for r in rows if r["verdict"] == "fail"}
            odd = [r["check"] for r in rows if r["verdict"] == "not exercised"]
            if expected is None:
                fine = rows[0]["verdict"] == "fail"  # rows[0] is the basic case
            else:
                fine = failed == expected and not odd; caught |= failed
            ok &= fine
            print(f"{'ok ' if fine else 'BAD'} {d.name:10} {name:22} {len(rows)} checks, failed: {sorted(failed)}"
                  + (f" not exercised: {odd}" if odd else ""))
            if not fine:
                for r in rows:
                    if r["verdict"] != "pass": print("      ", r)
        unseen = {f.__name__ for f in m.CHECKS} - caught
        if unseen:
            ok = False; print(f"BAD {d.name}: never seen failing: {sorted(unseen)}")
    print("SELFTEST", "PASSED" if ok else "FAILED")
    return ok


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    print(json.dumps(score(sys.argv[1], sys.argv[2], "--real" in sys.argv), indent=1))
