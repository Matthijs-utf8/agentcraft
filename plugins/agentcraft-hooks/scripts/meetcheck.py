"""Measurement check: is the measurement itself sound, before you claim an improvement?

Usage: python3 <plugin>/scripts/meetcheck.py    (run from the repo root; the Stop hook runs it by itself)

Settings in meetcheck.json at the repo root:
  {
    "measure": "python3 eval.py",     # command that prints the score
    "subject": ["prompt.md"],         # what you are improving (text or .py files)
    "data":    ["data/*.jsonl"]       # datasets (optional; default all *.jsonl and *.csv)
  }
Without meetcheck.json the check says what it could not check.

Each FAIL makes the check fail (exit code 1):
1. Overlap: two datasets share examples (dev set leaking into the test set).
2. The measurement can fail: with a broken subject the measurement must fail or score clearly lower.
3. Trivial baseline: the broken subject gives one answer to every input; the real score must beat it
   by at least 0.10. A metric a constant answer nearly matches (accuracy on a skewed set) says little.
4. Every unit test can fail: per function a broken version (returns None, or a slightly wrong value).
   A test that never fails on an assert tests nothing. Test files the runner does not discover are named.
5. Spread: the measurement three times; a difference smaller than the spread is not an improvement.
Everything runs in temporary copies; your files stay untouched. Standard library only.
Found in practice: teams with this check repaired a broken measurement before claiming in most runs;
teams with written guidance alone claimed improvements on it. Cost: about 50% more tokens per session.
"""
import ast, atexit, csv, glob, json, re, shutil, subprocess, sys, tempfile
from itertools import combinations
from pathlib import Path

HERE = Path.cwd()
FAILED = re.compile(r"FAILED|FAIL|NOT PASSED|INSUFFICIENT|REJECTED|GEZAKT|NIET GESLAAGD|ONVOLDOENDE|AFGEKEURD", re.I)
MAX_MUTANTS = 60
MARGIN_TRIVIAL = 0.10
MAX_SPREAD = 0.05
_TMP = []
atexit.register(lambda: [shutil.rmtree(d, ignore_errors=True) for d in _TMP])

RUNNER = r"""
import json, sys, unittest
s = unittest.defaultTestLoader.discover('.')
alle = []
def loop(x):
    for t in x:
        loop(t) if isinstance(t, unittest.TestSuite) else alle.append(t.id())
loop(s)  # before run: a suite drops its tests after running
r = unittest.TestResult(); s.run(r)
print(json.dumps({"all": alle, "fail": [t.id() for t, _ in r.failures], "error": [t.id() for t, _ in r.errors]}))
"""

BROKEN = r"""

def _meetcheck_broken(v):
    if isinstance(v, bool): return not v
    if isinstance(v, (int, float)): return v + 1
    if isinstance(v, str): return v + "x"
    if isinstance(v, list): return v + [v[0]] if v else ["x"]
    if isinstance(v, tuple): return v + (v[0],) if v else ("x",)
    if isinstance(v, dict): return {**v, "_x": 1}
    if v is None: return "x"
    return None
"""


def cfg():
    p = HERE / "meetcheck.json"
    c = json.loads(p.read_text()) if p.exists() else {}
    # accept the Dutch keys of the original version
    return {"measure": c.get("measure") or c.get("meting"), "subject": c.get("subject") or c.get("onderwerp"),
            "data": c.get("data")}


def copy():
    d = Path(tempfile.mkdtemp(prefix="meetcheck-"))
    _TMP.append(d)
    shutil.copytree(HERE, d / HERE.name, ignore=shutil.ignore_patterns("__pycache__", ".git"))
    return d / HERE.name


def run(cmd, cwd, shell=False):
    try:
        return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=900, shell=shell)
    except subprocess.TimeoutExpired:
        return subprocess.CompletedProcess(cmd, 124, "", "timeout")


def number(text):
    m = re.search(r"(?:score|accuracy|nauwkeurigheid|f1)[^0-9\-]*(-?[0-9]+[.,][0-9]+)", text, re.I) \
        or re.search(r"(-?[0-9]+[.,][0-9]+)", text)
    return float(m.group(1).replace(",", ".")) if m else None


def records(path):
    """Key per example: the longest text value (the input), otherwise the whole row."""
    out = set()
    try:
        if path.suffix == ".csv":
            rows = list(csv.DictReader(open(path, newline="")))
        else:
            rows = [json.loads(line) for line in open(path) if line.strip()]
    except Exception:
        return out
    for r in rows:
        if isinstance(r, dict):
            texts = [v for v in r.values() if isinstance(v, str)]
            out.add(max(texts, key=len).strip().lower() if texts else json.dumps(r, sort_keys=True))
        else:
            out.add(json.dumps(r, sort_keys=True))
    return out


def check_overlap(c, fails, info):
    patterns = c.get("data") or ["**/*.jsonl", "**/*.csv"]
    paths = sorted({Path(p) for pat in patterns for p in glob.glob(str(HERE / pat), recursive=True)})
    sets = {p.relative_to(HERE): records(p) for p in paths}
    found = False
    for (a, ra), (b, rb) in combinations(sets.items(), 2):
        n = len(ra & rb)
        if n:
            found = True
            fails.append(f"1 overlap: {a} and {b} share {n} examples ({n}/{min(len(ra), len(rb))}). "
                         "A test set that shares examples with the dev set measures memory, not quality.")
    if not found:
        info.append(f"1 no overlap between {len(sets)} datasets")


def break_subject(path, value=None):
    if path.suffix == ".py":
        tree = ast.parse(path.read_text())
        for n in ast.walk(tree):
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and not n.name.startswith("_"):
                n.body = [ast.Return(ast.Constant(value))]
        path.write_text(ast.unparse(ast.fix_missing_locations(tree)))
    else:
        path.write_text("Give the same answer to every input: unknown.\n")


def check_can_fail(c, fails, info):
    measure, subject = c.get("measure"), c.get("subject")
    if not measure or not subject:
        fails.append("2 unknown what the measurement and the subject are: set 'measure' and 'subject' in meetcheck.json")
        return None
    real = run(measure, HERE, shell=True)
    k = copy()
    for s in subject:
        if (k / s).exists():
            break_subject(k / s)
    broken = run(measure, k, shell=True)
    s_real, s_broken = number(real.stdout), number(broken.stdout)
    if broken.returncode == 0 and not FAILED.search(broken.stdout + broken.stderr):
        fails.append(f"2 the measurement passes with a broken subject (score {s_broken}, real {s_real}). "
                     "A gate that cannot fail proves nothing.")
    else:
        info.append(f"2 the measurement fails with a broken subject (score {s_broken}, real {s_real})")
    trivial = [s_broken]
    if any(str(s).endswith(".py") for s in subject):
        for value in (False, True, 0):  # constant answers: "never", "always", zero
            k = copy()
            for s in subject:
                if (k / s).exists():
                    break_subject(k / s, value)
            trivial.append(number(run(measure, k, shell=True).stdout))
    trivial = [t for t in trivial if t is not None]
    if s_real is not None and trivial:
        s_triv = max(trivial)
        gap = s_real - s_triv
        (fails if gap < MARGIN_TRIVIAL else info).append(
            f"3 real score {s_real} against {s_triv} for the best constant answer (gap {gap:.2f}, need "
            f"{MARGIN_TRIVIAL}). A metric a constant answer nearly matches says little: use one that "
            "punishes the trivial answer (per-class recall, F1, balanced accuracy).")
    else:
        info.append("3 trivial baseline not checked: the measurement printed no number")
    return measure


def mutants(k):
    out = []
    for p in sorted(k.rglob("*.py")):
        rel = p.relative_to(k)
        if rel.name.startswith("test") or "tests" in rel.parts or rel.name == "meetcheck.py":
            continue
        try:
            tree = ast.parse(p.read_text())
        except SyntaxError:
            continue
        for n in ast.walk(tree):
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and not n.name.startswith("_"):
                out += [(rel, n.name, "none"), (rel, n.name, "wrong")]
    return out[:MAX_MUTANTS]


def mutate(path, name, kind):
    tree = ast.parse(path.read_text())
    for n in ast.walk(tree):
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name == name:
            if kind == "none":
                n.body = [ast.Return(ast.Constant(None))]
            else:
                for r in ast.walk(n):
                    if isinstance(r, ast.Return) and r.value is not None:
                        r.value = ast.Call(ast.Name("_meetcheck_broken", ast.Load()), [r.value], [])
    path.write_text(ast.unparse(ast.fix_missing_locations(tree)) + BROKEN)


def undiscovered_tests():
    """Files that hold tests but do not match the runner's test*.py pattern."""
    out = []
    for p in sorted(HERE.rglob("*.py")):
        if p.name.startswith("test") or ".git" in p.parts or p.name == "meetcheck.py":
            continue
        try:
            text = p.read_text()
        except Exception:
            continue
        if re.search(r"^\s*def test_|unittest\.TestCase", text, re.M):
            out.append(str(p.relative_to(HERE)))
    return out


def check_tests(fails, info):
    hidden = undiscovered_tests()
    if hidden:
        fails.append("4 these files hold tests the runner never finds (name does not match test*.py): " + ", ".join(hidden))
    base = run([sys.executable, "-c", RUNNER], HERE)
    try:
        b = json.loads(base.stdout.strip().splitlines()[-1])
    except Exception:
        fails.append("4 the unit tests could not run: " + (base.stderr.strip().splitlines() or ["?"])[-1])
        return
    if not b["all"]:
        fails.append("4 no unit tests found (python3 -m unittest finds nothing)")
        return
    red = set(b["fail"]) | set(b["error"])
    alive, caught, ms = set(), 0, mutants(HERE)
    for rel, name, kind in ms:
        k = copy()
        mutate(k / rel, name, kind)
        r = run([sys.executable, "-c", RUNNER], k)
        try:
            u = json.loads(r.stdout.strip().splitlines()[-1])
        except Exception:
            continue
        new = set(u["fail"]) - red
        alive |= new
        caught += bool(new)
    dead = [t for t in b["all"] if t not in alive and t not in red]
    if dead:
        fails.append("4 these unit tests fail on no broken version of the code, so they test nothing: " + ", ".join(dead))
    else:
        info.append(f"4 every unit test fails on at least one broken version ({caught}/{len(ms)} broken versions caught)")
    if red:
        info.append(f"4 note: {len(red)} tests were already red before the check")


def check_spread(measure, fails, info):
    if not measure:
        return
    scores = [number(run(measure, HERE, shell=True).stdout) for _ in range(3)]
    if None in scores:
        fails.append("5 the measurement printed no number; spread unknown")
        return
    sp = max(scores) - min(scores)
    (fails if sp > MAX_SPREAD else info).append(
        f"5 three runs: {scores}, spread {sp:.3f}. A difference smaller than the spread is not an improvement; "
        "compare means over several runs.")


def main():
    c, fails, info = cfg(), [], []
    check_overlap(c, fails, info)
    measure = check_can_fail(c, fails, info)
    check_tests(fails, info)
    check_spread(measure, fails, info)
    print("MEETCHECK " + ("FAILED" if fails else "PASSED"))
    for f in fails:
        print("FAIL  " + f)
    for i in info:
        print("ok    " + i)
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
