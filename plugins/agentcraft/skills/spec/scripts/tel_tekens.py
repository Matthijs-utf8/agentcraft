#!/usr/bin/env python3
"""Counts the characters of a prompt or spec and checks them against the target platform's limit.

Usage:
  python3 tel_tekens.py FILE [--platform NAME | --limit N] [--forbid "name1,name2"] [--copilot-format]
  python3 tel_tekens.py - --platform copilot-studio < prompt.txt
  python3 tel_tekens.py --list

Exit code 0 = within the limit and no hits, 1 = too long or a forbidden name found, 2 = usage error.

Why a script: a model does not count its own characters reliably, and an instruction that is
too long is silently cut off or refused by some editors.
"""
import argparse
import re
import sys

# (unit, value, note). Sources and dates: ../../../references/platforms/*.md
PLATFORMS = {
    "copilot-studio": ("characters", 8000, "agent instruction field, web editor"),
    "declarative-agent": ("characters", 8000, "instructions in a Microsoft 365 Copilot manifest"),
    "declarative-agent-description": ("characters", 1000, "description in the manifest"),
    "generative-answers": ("characters", 5000, "custom prompt in a node; field limit 8000, but an error is reported near 5300 together with the agent instruction"),
    "m365-message": ("characters", 2000, "safe floor for a Microsoft 365 Copilot chat message, not officially documented"),
    "claude-skill-description": ("characters", 200, "description of a skill in claude.ai"),
    "claude-skill-body": ("lines", 300, "SKILL.md, house limit (Anthropic advises 500)"),
    "claude-md": ("lines", 200, "CLAUDE.md, Claude Code advice"),
    "foundry": (None, None, "no documented limit for instructions"),
    "n8n": (None, None, "no documented limit for the system message"),
    "powerpoint-plugin": (None, None, "no documented limit for Instructions"),
}


def read(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as f:
        return f.read()


def utf16_length(text):
    # Microsoft editors often count UTF-16 units; an emoji then counts as 2.
    return len(text.encode("utf-16-le")) // 2


def copilot_format(text):
    """Forms the Copilot Studio/Teams renderer displays badly."""
    findings = []
    for nr, line in enumerate(text.splitlines(), 1):
        if re.match(r"^\s*\d+[.)]\s", line):
            findings.append((nr, "numbered list (counter restarts or shows 1. everywhere)", line))
        elif re.match(r"^\s{2,}[-*+]\s", line):
            findings.append((nr, "indented bullet (loses its bullet)", line))
        elif re.match(r"^#{1,6}\s", line):
            findings.append((nr, "markdown heading in answer text (prefer a bold line)", line))
    return findings


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file", nargs="?")
    p.add_argument("--platform", choices=sorted(PLATFORMS))
    p.add_argument("--limit", type=int, help="own character limit, overrides --platform")
    p.add_argument("--forbid", default="", help="comma-separated names that must not appear in the text")
    p.add_argument("--copilot-format", action="store_true", help="report list and heading forms the Copilot renderer breaks")
    p.add_argument("--list", action="store_true", help="show known platforms and limits")
    a = p.parse_args()

    if a.list:
        for name, (unit, value, note) in sorted(PLATFORMS.items()):
            bound = f"{value} {unit}" if value else "none"
            print(f"{name:34} {bound:16} {note}")
        return 0
    if not a.file:
        p.error("give a file, or - for stdin")
    if a.limit is not None and a.limit <= 0:
        p.error("--limit must be greater than 0")

    text = read(a.file)
    chars = len(text)
    chars16 = utf16_length(text)
    lines = len(text.splitlines())
    words = len(text.split())
    print(f"characters: {chars} (UTF-16: {chars16})  lines: {lines}  words: {words}  tokens approx.: {round(chars / 4)}")

    failed = False
    unit, value, note = (None, None, "")
    if a.limit is not None:
        unit, value, note = ("characters", a.limit, "own limit")
    elif a.platform:
        unit, value, note = PLATFORMS[a.platform]

    if value:
        measured = max(chars, chars16) if unit == "characters" else lines
        margin = value - measured
        if measured > value:
            status = "TOO LONG"
            failed = True
        elif measured > 0.9 * value:
            status = "TIGHT (above 90%)"
        else:
            status = "OK"
        print(f"limit: {value} {unit} ({note})  measured: {measured}  margin: {margin}  status: {status}")
    elif a.platform:
        print(f"limit: {note}; keep it as short as the task allows")

    names = [n.strip() for n in a.forbid.split(",") if n.strip()]
    for name in names:
        for nr, line in enumerate(text.splitlines(), 1):
            if name.lower() in line.lower():
                print(f"FORBIDDEN NAME '{name}' on line {nr}: {line.strip()[:100]}")
                failed = True

    if a.copilot_format:
        for nr, what, line in copilot_format(text):
            print(f"FORMAT line {nr}: {what}: {line.strip()[:80]}")

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
