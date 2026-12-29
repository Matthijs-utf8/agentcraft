"""Stop and SessionStart hook: runs the repo's level-1 checks before Claude may stop.

Runs when the working tree has uncommitted changes, new untracked files included, or the committed
content differs from what was last seen in this repo: at the start of the session, or when the
checks were last done. SessionStart only stores that content. The checks are DEV_CHECK (a shell
command) and, with a meetcheck.json, scripts/meetcheck.py, which checks the measurement itself:
overlap, a gate that cannot fail, a constant answer that scores nearly as well, tests that cannot
fail, spread. A failure sends Claude back with the output (exit 2), at most MAX_TRIES times in a
row per session; then Claude may stop and the developer is told, so a broken check cannot loop
forever.
"""
import hashlib
import json
import os
import subprocess
import sys
import tempfile

MAX_TRIES = 3


def git(cwd, *args):
    try:
        return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    except OSError:  # no git, or the folder is gone
        return subprocess.CompletedProcess(args, 1, "", "")


def content(cwd):
    """What is committed: the same after an amend that only changes the message."""
    return git(cwd, "rev-parse", "-q", "--verify", "HEAD^{tree}").stdout.strip() or "no commit yet"


def remember(path, text):
    with open(path, "w") as f:
        f.write(text)


def main():
    data = json.load(sys.stdin)
    cwd = data.get("cwd") or os.getcwd()
    repo = git(cwd, "rev-parse", "--path-format=absolute", "--git-common-dir")  # one for all worktrees
    if repo.returncode != 0:
        return  # not a git repo
    key = hashlib.sha256(f"{data.get('session_id')} {repo.stdout}".encode()).hexdigest()[:32]
    counter = os.path.join(tempfile.gettempdir(), f"dev-stop-{key}")
    seen = counter + "-content"
    if not os.path.exists(seen):  # a resume or a compaction keeps the first one
        remember(seen, content(cwd))
    if data.get("hook_event_name") == "SessionStart":
        return
    checks = [c for c in [os.environ.get("DEV_CHECK")] if c]
    if os.path.exists(os.path.join(cwd, "meetcheck.json")):
        meetcheck = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts", "meetcheck.py")
        checks.append(f'"{sys.executable}" "{meetcheck}"')
    if not checks:
        return
    check = " && ".join(f"({c})" for c in checks)
    if not git(cwd, "status", "--porcelain").stdout.strip() and open(seen).read() == content(cwd):
        return  # nothing changed, committed or not
    tries = int(open(counter).read()) if os.path.exists(counter) else 0
    result = subprocess.run(check, shell=True, cwd=cwd, capture_output=True, text=True)
    if result.returncode == 0:
        if os.path.exists(counter):
            os.remove(counter)
        remember(seen, content(cwd))
        return
    if tries >= MAX_TRIES:
        os.remove(counter)
        remember(seen, content(cwd))
        print(json.dumps({"systemMessage": f"agentcraft: level-1 checks still fail after {MAX_TRIES} attempts. "
                                           "If they failed before this session too, that is a task of its own; "
                                           "otherwise question the design."}))
        return
    remember(counter, str(tries + 1))
    tail = (result.stdout + result.stderr)[-3000:]
    print(f"Level-1 checks failed (attempt {tries + 1} of {MAX_TRIES}). Fix the cause, then stop again. "
          f"If this failed before your change too, do not repair it: say so and stop again.\n{tail}",
          file=sys.stderr)
    sys.exit(2)


if __name__ == "__main__":
    main()
