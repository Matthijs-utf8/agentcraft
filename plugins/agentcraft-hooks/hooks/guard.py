"""PreToolUse hook for Bash.

Blocks commands that cannot be undone or that bypass review, and asks the
developer before commands that reach production. Repo settings (env):
  DEV_PROTECTED  branch names that only change through a PR, regex (default main|master)
  DEV_ASK        commands that need the developer's confirmation, regex
                       (default: a pac command that names prod)
"""
import json
import os
import re
import subprocess
import sys

PROTECTED = os.environ.get("DEV_PROTECTED") or "main|master"
ASK = os.environ.get("DEV_ASK") or r"\bpac\b.*prod"
GIT = r"\bgit(?:\s+-[Cc]\s+\S+)*\s+"  # git, optionally with -C <dir> or -c <key=value>
REST = r"[^;&|\n]*"  # the rest of this one command, not of a chain
DENY = [
    (r"\bgh\s+pr\s+merge\b", "merging a pull request is the developer's call"),
    (GIT + r"reset\s+--hard\b", "git reset --hard throws away work that cannot be recovered"),
    (GIT + rf"clean\b{REST}\s(--force\b|-\w*f)", "git clean deletes untracked files for good"),
    (GIT + rf"push\b{REST}\s(--force\b|-\w*f|\+\S)", "a force push rewrites history others build on"),
    (GIT + rf"push\b{REST}(?:[\s:+]|refs/heads/)({PROTECTED})(?=\s|$)", "the production branch only changes through a reviewed pull request"),
]


def current_branch(cwd):
    try:
        out = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=cwd or None,
                             capture_output=True, text=True, timeout=5)
        return out.stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return ""


def decide(cmd, branch):
    """Return ("deny", reason), ("ask", reason) or (None, None)."""
    for pattern, reason in DENY:
        if re.search(pattern, cmd):
            return "deny", reason
    if re.search(GIT + r"push\b", cmd) and re.fullmatch(PROTECTED, branch or ""):
        return "deny", f"you are on {branch}; push a feature branch instead"
    if re.search(ASK, cmd, re.IGNORECASE):
        return "ask", "this command reaches production or publishes; the developer confirms it"
    return None, None


def main():
    data = json.load(sys.stdin)
    cmd = data.get("tool_input", {}).get("command", "")
    branch = current_branch(data.get("cwd")) if re.search(GIT + r"push\b", cmd) else ""
    verdict, reason = decide(cmd, branch)
    if verdict == "deny":
        print(f"Blocked by agentcraft: {reason}. Ask the developer to run it; do not work around this hook.",
              file=sys.stderr)
        sys.exit(2)
    if verdict == "ask":
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "ask",
            "permissionDecisionReason": f"agentcraft: {reason}.",
        }}))


if __name__ == "__main__":
    main()
