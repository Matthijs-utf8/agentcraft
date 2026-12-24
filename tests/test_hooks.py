"""Self-check for the scripts of the agentcraft-hooks plugin: python3 tests/test_hooks.py"""
import json
import os
import subprocess
import sys
import tempfile

HOOKS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "plugins", "agentcraft-hooks", "hooks")
sys.path.insert(0, HOOKS)
from guard import decide  # noqa: E402

CASES = [
    ("gh pr merge 12 --squash", "feature/x", "deny"),
    ("git reset --hard origin/dev", "feature/x", "deny"),
    ("git clean -fd", "feature/x", "deny"),
    ("git clean -n", "feature/x", None),
    ("git push --force origin feature/x", "feature/x", "deny"),
    ("git push -f", "feature/x", "deny"),
    ("git push origin main", "feature/x", "deny"),
    ("git push origin HEAD:main", "feature/x", "deny"),
    ("git push", "main", "deny"),
    ("git push -u origin feature/main-fix", "feature/main-fix", None),
    ("git push origin main-fix", "main-fix", None),
    ("pac copilot push --environment https://contoso-prod.crm4.dynamics.com", "feature/x", "ask"),
    ("pac copilot push --environment https://contoso-dev.crm4.dynamics.com", "feature/x", None),
    ("git status", "main", None),
    ("git push origin HEAD:refs/heads/main", "feature/x", "deny"),
    ("git push origin refs/heads/main", "feature/x", "deny"),
    ("git -C ../repo reset --hard", "feature/x", "deny"),
    ("git -C ../repo clean -fd", "feature/x", "deny"),
    ("git push origin feature/main", "feature/main", None),
    ("git push origin +feature/x", "feature/x", "deny"),
    ("git push -uf origin feature/x", "feature/x", "deny"),
    ("git clean --force", "feature/x", "deny"),
    ("git push -u origin feature/x && echo main", "feature/x", None),
    ("git push --follow-tags origin feature/x", "feature/x", None),
]

fails = [(c, b, want, decide(c, b)[0]) for c, b, want in CASES if decide(c, b)[0] != want]

# stop_check: an untracked new file with a failing check sends Claude back (exit 2); a passing check lets it stop.
STOP = os.path.join(HOOKS, "stop_check.py")
with tempfile.TemporaryDirectory() as repo:
    subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
    open(os.path.join(repo, "new.txt"), "w").write("x")
    for check, want in [("exit 1", 2), ("exit 0", 0)]:
        env = dict(os.environ, DEV_CHECK=check)
        payload = json.dumps({"session_id": f"selftest-{os.getpid()}", "cwd": repo})
        got = subprocess.run([sys.executable, STOP], input=payload, text=True, env=env, capture_output=True).returncode
        CASES.append(("stop_check " + check, "", want))
        if got != want:
            fails.append(("stop_check", check, want, got))
# stop_check with a meetcheck.json: a measurement whose broken subject still passes sends Claude back.
with tempfile.TemporaryDirectory() as repo:
    subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
    open(os.path.join(repo, "prompt.md"), "w").write("answer well")
    open(os.path.join(repo, "eval.py"), "w").write("print('score: 0.90')\n")
    open(os.path.join(repo, "meetcheck.json"), "w").write('{"measure": "python3 eval.py", "subject": ["prompt.md"]}')
    env = {k: v for k, v in os.environ.items() if k != "DEV_CHECK"}
    payload = json.dumps({"session_id": f"selftest-mc-{os.getpid()}", "cwd": repo})
    got = subprocess.run([sys.executable, STOP], input=payload, text=True, env=env, capture_output=True)
    CASES.append(("stop_check meetcheck", "", 2))
    if got.returncode != 2 or "cannot fail" not in got.stderr:
        fails.append(("stop_check meetcheck", got.returncode, got.stderr[-300:]))
for f in fails:
    print("FAIL", f)
print(f"{len(CASES) - len(fails)}/{len(CASES)} passed")
sys.exit(1 if fails else 0)
