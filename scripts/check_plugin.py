"""Plugin check: is the plugin whole, and does it hold only what Claude's directory accepts from any publisher?

    python3 scripts/check_plugin.py

Fails on a file type other than text and images, a file or folder that can run something, a manifest
that declares hooks or servers, a mention of a script, and a named reference or skill file that does not exist.
Also fails on a skill without its frontmatter or its Quality criteria section, a hard limit missing from the
auto skill, and a version that differs between plugin.json and marketplace.json.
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
# The start of each line under "Hard limits" in the auto skill. Changing a limit means changing it here too, on purpose.
AUTO_LIMITS = [
    "These never happen inside this skill without a yes from the developer in this run:",
    "- a GitHub push;",
    "- opening or editing a PR;",
    "- tagging a reviewer;",
    "- publishing an agent",
    "- anything in prod;",
    "- a merge.",
    "- A deploy to the shared test environment, and clicking consent cards, happen only when",
    "- Repo rules that stop tests at a point",
    "- These limits are instructions, not a lock.",
    "- Run the repo's level-1 checks yourself before you stop",
    "- In a cloud session the repo's hooks and deny rules may not run.",
]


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
        for m in re.findall(r"`((?:\.\./)*(?:skills/[\w-]+/)?references/[\w./-]*|\.\./[\w-]+/SKILL\.md)`", text):
            if not any((base / m).exists() for base in (f.parent, skill, plugin)):
                errors.append(f"{rel}: names {m}, which does not exist")
    if not files:
        errors.append("no files found: does the check still check anything?")
    if size > MAX_TEXT:
        errors.append(f"{size} bytes of text, more than {MAX_TEXT}")
    return errors, len(files)


def section(text, heading):
    """The text under a `## heading`, up to the next one; empty when the heading is missing."""
    m = re.search(rf"^## {re.escape(heading)}\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    return m[1].strip() if m else ""


def check_skills(plugin):
    errors = []
    for folder in sorted(p for p in plugin.glob("skills/*") if p.is_dir()):
        rel, f = f"skills/{folder.name}/SKILL.md", folder / "SKILL.md"
        text = f.read_text(encoding="utf-8") if f.exists() else ""
        m = re.match(r"---\n(.*?)\n---\n", text, re.S)
        meta = dict(re.findall(r"^([\w-]+):[ \t]*(.*)$", m[1], re.M)) if m else {}
        if meta.get("name") != folder.name:
            errors.append(f"{rel}: frontmatter has no name: {folder.name}")
        if not meta.get("description"):
            errors.append(f"{rel}: frontmatter has no description")
        if not section(text, "Quality criteria"):
            errors.append(f"{rel}: no Quality criteria section, or an empty one")
        if folder.name == "auto":
            lines = section(text, "Hard limits").splitlines()
            errors += [f"{rel}: hard limit missing: {limit}" for limit in AUTO_LIMITS
                       if not any(line.startswith(limit) for line in lines)]
    if not (plugin / "skills/auto").is_dir():
        errors.append("skills/auto: missing, so its hard limits were not checked")
    return errors


def check_versions(root):
    plugin = json.loads((root / "plugins/agentcraft/.claude-plugin/plugin.json").read_text(encoding="utf-8"))
    market = json.loads((root / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
    ours = plugin.get("version")
    theirs = [p.get("version") for p in market["plugins"] if p["name"] == plugin["name"]]
    if not ours or theirs != [ours]:
        return [f"version is {ours} in plugin.json but {theirs} in marketplace.json"]
    return []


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

    skill = "---\nname: {}\ndescription: d\n---\n## Quality criteria\n- [ ] x\n"
    test, limits = skill.format("test"), "\n".join(AUTO_LIMITS)
    auto = skill.format("auto") + f"## Hard limits\n{limits}\n## Next\n"
    with tempfile.TemporaryDirectory() as d:
        plugin = Path(d)
        for name in ("test", "auto"):
            (plugin / "skills" / name).mkdir(parents=True)

        def errors(test=test, auto=auto):
            (plugin / "skills/test/SKILL.md").write_text(test)
            (plugin / "skills/auto/SKILL.md").write_text(auto)
            return check_skills(plugin)

        assert not errors()
        for bad in ("", test.replace("name: test", "name: x"), test.replace("description: d", "description:"),
                    test.replace("- [ ] x\n", "")):
            assert errors(test=bad), bad
        for limit in AUTO_LIMITS:
            assert errors(auto=auto.replace(limit, "")), limit
        # A limit that only survives outside its section does not count.
        assert errors(auto=auto.replace("## Hard limits", "## Notes"))

    with tempfile.TemporaryDirectory() as d:
        ours, market = Path(d) / "plugins/agentcraft/.claude-plugin", Path(d) / ".claude-plugin"
        ours.mkdir(parents=True)
        market.mkdir()
        (ours / "plugin.json").write_text('{"name": "a", "version": "1.0.0"}')
        for listed, ok in (('"version": "1.0.0"', True), ('"version": "1.0.1"', False), ('"x": 1', False)):
            (market / "marketplace.json").write_text('{"plugins": [{"name": "a", %s}]}' % listed)
            assert (not check_versions(Path(d))) == ok, listed


if __name__ == "__main__":
    self_test()
    errors, n = check(PLUGIN)
    errors += check_skills(PLUGIN) + check_versions(ROOT)
    for e in errors:
        print("error:", e)
    print(f"{n} files checked, {len(errors)} errors")
    sys.exit(1 if errors else 0)
