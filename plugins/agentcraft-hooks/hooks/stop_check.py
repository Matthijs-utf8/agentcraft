"""Stop hook: runs the repo's level-1 checks before Claude may stop.

Runs when the working tree has uncommitted changes, new untracked files included, and
the repo sets DEV_CHECK (a shell command) or has a meetcheck.json (then scripts/meetcheck.py
checks the measurement itself: overlap, a gate that cannot fail, a constant answer that scores
nearly as well, tests that cannot fail, spread). A failure sends Claude back with the output
(exit 2), at most MAX_TRIES times in a row per session; then Claude may stop
and the developer is told, so a broken check cannot loop forever.
"""
import json
import os
import subprocess
import sys
import tempfile

MAX_TRIES = 3


def main():
    data = json.load(sys.stdin)
    cwd = data.get("cwd") or os.getcwd()
    checks = [c for c in [os.environ.get("DEV_CHECK")] if c]
    if os.path.exists(os.path.join(cwd, "meetcheck.json")):
        meetcheck = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts", "meetcheck.py")
        checks.append(f'"{sys.executable}" "{meetcheck}"')
    if not checks:
        return
    check = " && ".join(f"({c})" for c in checks)
    status = subprocess.run(["git", "status", "--porcelain"], cwd=cwd, capture_output=True, text=True)
    if status.returncode != 0 or not status.stdout.strip():
        return  # not a git repo, or a clean tree
    counter = os.path.join(tempfile.gettempdir(), f"dev-stop-{data.get('session_id', 'none')}")
    tries = int(open(counter).read()) if os.path.exists(counter) else 0
    result = subprocess.run(check, shell=True, cwd=cwd, capture_output=True, text=True)
    if result.returncode == 0:
        if os.path.exists(counter):
            os.remove(counter)
        return
    if tries >= MAX_TRIES:
        os.remove(counter)
        print(json.dumps({"systemMessage": f"agentcraft: level-1 checks still fail after {MAX_TRIES} fixes. "
                                           "Question the design instead of a fourth fix."}))
        return
    with open(counter, "w") as f:
        f.write(str(tries + 1))
    tail = (result.stdout + result.stderr)[-3000:]
    print(f"Level-1 checks failed (attempt {tries + 1} of {MAX_TRIES}). Fix the cause, then stop again.\n{tail}",
          file=sys.stderr)
    sys.exit(2)


if __name__ == "__main__":
    main()
