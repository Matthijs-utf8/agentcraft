"""Plugin check: does the plugin folder hold only what Claude's directory accepts from any publisher?

    python3 scripts/check_plugin.py

Fails on a file type other than text and images, a file or folder that can run something, a manifest
that declares hooks or servers, a mention of a script, and a named reference file that does not exist.
It covers the rules that apply to this plugin, not every rule of the directory.
"""
import json
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "agentcraft"
TEXT = {".md", ".json", ".yaml", ".yml", ".txt"}
IMAGES = {".png", ".jpg", ".jpeg", ".gif", ".webp"}
BANNED = {"hooks", "scripts", "node_modules", "hooks.json", ".mcp.json", ".lsp.json", "monitors.json", "settings.json",
          "package.json", "package-lock.json", "requirements.txt", "claude.md", "claude.local.md", "agents.md"}
RUNS = {"hooks", "mcpServers", "lspServers", "monitors"}
MAX_TEXT = 500 * 1024


def check(plugin):
    errors, size = [], 0
    files = sorted(f for f in plugin.rglob("*") if f.is_file())
    for f in files:
        rel = f.relative_to(plugin)
        if banned := BANNED & {p.lower() for p in rel.parts}:
            errors.append(f"{rel}: not allowed in the plugin ({', '.join(sorted(banned))})")
        if f.suffix in IMAGES:
            continue
        if f.suffix not in TEXT and f.name != "LICENSE":
            errors.append(f"{rel}: only text and images are allowed")
            continue
        text = f.read_text(encoding="utf-8")
        size += len(text.encode())
        if text.startswith("#!"):
            errors.append(f"{rel}: starts with #!")
        if f.name == "plugin.json" and (keys := RUNS & json.loads(text).keys()):
            errors.append(f"{rel}: declares {', '.join(sorted(keys))}")
        if f.suffix != ".md":
            continue
        for m in re.findall(r"[\w./<>-]+\.(?:py|sh|mjs|js|ps1)\b", text):
            errors.append(f"{rel}: names the script {m}")
        skill = plugin.joinpath(*rel.parts[:2]) if rel.parts[0] == "skills" else plugin
        for m in re.findall(r"`((?:\.\./)*(?:skills/[\w-]+/)?references/[\w./-]*)`", text):
            if not any((base / m).exists() for base in (f.parent, skill, plugin)):
                errors.append(f"{rel}: names {m}, which does not exist")
    if not files:
        errors.append("no files found: does the check still check anything?")
    if size > MAX_TEXT:
        errors.append(f"{size} bytes of text, more than {MAX_TEXT}")
    return errors, len(files)


def self_test():
    """Each planted fault must be found, and a clean plugin must pass."""
    faults = {"a.py": "x", "hooks/hooks.json": "{}", "x.md": "run `a/b.py`", "y.md": "see `references/none.md`",
              "z.md": "#!/bin/sh", ".claude-plugin/plugin.json": '{"hooks": {}}'}
    for name, text in {"ok.md": "fine", **faults}.items():
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / name
            f.parent.mkdir(exist_ok=True)
            f.write_text(text)
            assert bool(check(Path(d))[0]) == (name in faults), name


if __name__ == "__main__":
    self_test()
    errors, n = check(PLUGIN)
    for e in errors:
        print("error:", e)
    print(f"{n} files checked, {len(errors)} errors")
    sys.exit(1 if errors else 0)
