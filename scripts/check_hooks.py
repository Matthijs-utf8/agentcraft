"""Does the Stop hook run the repo's checks when it should? Uses throwaway repos.

    python3 scripts/check_hooks.py
"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

HOOK = Path(__file__).resolve().parent.parent / "plugins/agentcraft-hooks/hooks/stop_check.py"
RED, GREEN = "echo ran >> \"$LOG\"; exit 1", "echo ran >> \"$LOG\""


def git(repo, *args):
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", *args], cwd=repo, check=True,
                   capture_output=True)


class Session:
    def __init__(self, folder, commit=True):
        self.repo, self.log, self.tmp = folder / "repo", folder / "log", folder / "tmp"
        self.repo.mkdir()
        self.tmp.mkdir()
        git(self.repo, "init", "-q")
        if commit:
            self.commit("first")

    def commit(self, name):
        (self.repo / name).write_text(name)
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-qm", name)

    def hook(self, event, check=RED, **more):
        """(blocked, the check ran, output)"""
        self.log.write_text("")
        env = {k: v for k, v in os.environ.items() if k != "DEV_CHECK"} | {"TMPDIR": str(self.tmp), "LOG": str(self.log)} | more
        if check:
            env["DEV_CHECK"] = check
        p = subprocess.run([sys.executable, HOOK], input=json.dumps(
            {"session_id": "s", "cwd": str(self.repo), "hook_event_name": event}), capture_output=True, text=True, env=env)
        assert p.returncode in (0, 2), p.stderr
        assert event == "Stop" or not p.stdout, "SessionStart output ends up in Claude's context"
        return p.returncode == 2, bool(self.log.read_text()), p.stdout + p.stderr

    def stop(self, check=RED):
        return self.hook("Stop", check)[:2]


def nothing_changed(s):
    s.hook("SessionStart")
    assert s.stop() == (False, False)


def uncommitted(s):
    s.hook("SessionStart")
    (s.repo / "new").write_text("x")
    assert s.stop() == (True, True)


def committed(s):
    s.hook("SessionStart")
    s.commit("second")
    assert s.stop() == (True, True)
    assert s.stop(GREEN) == (False, True)
    assert s.stop() == (False, False), "a commit that passed is not checked again"
    s.commit("third")
    assert s.stop() == (True, True)


def resumed(s):
    s.hook("SessionStart")
    s.commit("second")
    s.hook("SessionStart")
    assert s.stop() == (True, True)


def first_commit(s):
    s.hook("SessionStart")
    s.commit("first")
    assert s.stop() == (True, True)


def installed_halfway(s):
    assert s.stop() == (False, False)
    s.commit("second")
    assert s.stop() == (True, True)


def always_red(s):
    s.hook("SessionStart")
    s.commit("second")
    assert [s.stop()[0] for _ in range(4)] == [True, True, True, False]
    assert s.stop() == (False, False), "the developer was told; the same commit does not block the next turn"
    (s.repo / "new").write_text("x")
    assert s.stop() == (True, True)


def no_check(s):
    s.hook("SessionStart", None)
    s.commit("second")
    assert s.stop(None) == (False, False)


def no_repo(s):
    s.repo = s.repo.parent / "plain"
    s.repo.mkdir()
    s.hook("SessionStart")
    assert s.stop() == (False, False)


def without_git(s):
    assert s.hook("SessionStart", PATH="/nowhere") == s.hook("Stop", PATH="/nowhere") == (False, False, "")


def folder_gone(s):
    s.repo = s.repo / "gone"
    assert s.hook("SessionStart") == s.hook("Stop") == (False, False, "")


def other_repo(s):
    s.hook("SessionStart")
    s.repo = s.repo.parent / "other"
    s.repo.mkdir()
    git(s.repo, "init", "-q")
    s.commit("theirs")
    assert s.stop() == (False, False)


def new_worktree(s):
    s.hook("SessionStart")
    git(s.repo, "worktree", "add", "-q", "../tree")
    s.repo = s.repo.parent / "tree"
    assert s.stop() == (False, False)
    s.commit("second")
    assert s.stop() == (True, True)


def only_the_message_amended(s):
    s.hook("SessionStart")
    git(s.repo, "commit", "-q", "--amend", "-m", "better")
    assert s.stop() == (False, False)


def check_that_commits(s):
    s.hook("SessionStart")
    s.commit("second")
    commits = GREEN + "; date > made; git add -A; git -c user.name=t -c user.email=t@example.com commit -qm made"
    assert s.stop(commits) == (False, True)
    assert s.stop(commits) == (False, False)


if __name__ == "__main__":
    tests = (nothing_changed, uncommitted, committed, resumed, first_commit, installed_halfway, always_red, no_check, no_repo,
             without_git, folder_gone, other_repo, new_worktree, only_the_message_amended, check_that_commits)
    for test in tests:
        with tempfile.TemporaryDirectory() as d:
            test(Session(Path(d), commit=test is not first_commit))
    print(f"{len(tests)} situations of the Stop hook checked")
