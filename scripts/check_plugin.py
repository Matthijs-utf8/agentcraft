"""Plugin check: is the plugin whole, and does it hold only what Claude's directory accepts from any publisher?

    python3 scripts/check_plugin.py

Fails on a file type other than text and images, a file or folder that can run something, a manifest
that declares hooks or servers, a mention of a script, and a named reference or skill file that does not exist.
Also fails on a skill without its frontmatter or without a body, a description that is not plain YAML, a user-only
skill that the model may load, a changed hard limit, and a version that differs between plugin.json and marketplace.json.
The hooks plugin itself holds code on purpose; tests/test_hooks.py checks it.
It covers the rules that apply to this plugin, not every rule of the directory.
"""
import hashlib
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
USER_ONLY = {"release", "auto"}  # never loaded by the model itself
REPO_FILES = {"CLAUDE.md", "REVIEW.md", "SKILL.md"}  # files of the user's repo, or a file name in general
MIN_WORDS = 200  # a shorter skill body has lost its text
# Fingerprint of the text that holds the hard limits. When you change a limit on purpose, put the new value here.
LIMITS = {
    "auto": (r"^## Hard limits\n(.*?)(?=^## |\Z)", "dfe5ddd0a031"),
    "release": (r"^\d+\. (\*\*Hard limits hold without anyone watching\.\*\*.*?)$", "9ff0bbd4c217"),
}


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
        for m in re.findall(r"`((?:\.\./)*(?:skills/[\w-]+/)?references/[\w./-]*|\.\./[\w-]+/SKILL\.md|[\w-]+\.md)`", text):
            if m in REPO_FILES:
                continue
            platforms = plugin / "references/platforms"
            if not any((base / m).exists() for base in (f.parent, skill, plugin, skill / "references", platforms)):
                errors.append(f"{rel}: names {m}, which does not exist")
    if not files:
        errors.append("no files found: does the check still check anything?")
    if size > MAX_TEXT:
        errors.append(f"{size} bytes of text, more than {MAX_TEXT}")
    return errors, len(files)


def fingerprint(text, pattern):
    """Of the hard limits in this skill, whatever the line breaks; empty when they are gone."""
    m = re.search(pattern, text, re.M | re.S)
    return hashlib.sha256(" ".join(m[1].split()).encode()).hexdigest()[:12] if m else ""


def check_skills(plugin, limits=LIMITS):
    errors = []
    for folder in sorted(p for p in plugin.glob("skills/*") if p.is_dir()):
        name, rel, f = folder.name, f"skills/{folder.name}/SKILL.md", folder / "SKILL.md"
        text = f.read_text(encoding="utf-8") if f.exists() else ""
        m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
        meta = dict(re.findall(r"^([\w-]+):[ \t]*(.*)$", m[1], re.M)) if m else {}
        if meta.get("name") != name:
            errors.append(f"{rel}: frontmatter has no name: {name}")
        if not meta.get("description"):
            errors.append(f"{rel}: frontmatter has no description")
        elif re.search(r": | #|^[\"'\[{&*!|>%@`]", meta["description"]):
            errors.append(f"{rel}: the description holds a colon, a # or a first character that breaks YAML")
        if not m or len(m[2].split()) < MIN_WORDS:
            errors.append(f"{rel}: the body has fewer than {MIN_WORDS} words")
        if name in USER_ONLY and meta.get("disable-model-invocation") != "true":
            errors.append(f"{rel}: must have disable-model-invocation: true, or the model starts it by itself")
        if name in limits and (now := fingerprint(text, limits[name][0])) != limits[name][1]:
            errors.append(f"{rel}: the hard limits changed or are gone (fingerprint {now or 'none'}); on purpose? "
                          "Then update LIMITS in this script")
    for name in sorted((USER_ONLY | set(limits)) - {p.name for p in plugin.glob("skills/*")}):
        errors.append(f"skills/{name}: missing, so its limits were not checked")
    return errors


def check_versions(root):
    """Every plugin in the marketplace has the version of its own manifest."""
    market = json.loads((root / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
    errors = [] if market["plugins"] else ["marketplace.json lists no plugins"]
    for p in market["plugins"]:
        ours = json.loads((root / p["source"] / ".claude-plugin/plugin.json").read_text(encoding="utf-8")).get("version")
        if not ours or p.get("version") != ours:
            errors.append(f"{p['name']}: version is {ours} in plugin.json but {p.get('version')} in marketplace.json")
    return errors


def self_test():
    """Each planted fault must be found, and a clean plugin must pass."""
    faults = {"a.py": "x", "hooks/hooks.json": "{}", "x.md": "run `a/b.py`", "y.md": "see `references/none.md`", "w.md": "see `none.md`",
              "z.md": "#!/bin/sh", ".claude-plugin/plugin.json": '{"hooks": {}}'}
    for name, text in {"ok.md": "fine", **faults}.items():
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / name
            f.parent.mkdir(exist_ok=True)
            f.write_text(text)
            assert bool(check(Path(d))[0]) == (name in faults), name

    body = "word " * MIN_WORDS
    limit = "## Hard limits\n- a push;\n- a merge.\n"
    good = {"test": f"---\nname: test\ndescription: d\n---\n{body}",
            **{n: f"---\nname: {n}\ndescription: d\ndisable-model-invocation: true\n---\n{limit}## Next\n{body}"
               for n in USER_ONLY}}
    pattern = LIMITS["auto"][0]
    limits = {n: (pattern, fingerprint(good[n], pattern)) for n in USER_ONLY}
    with tempfile.TemporaryDirectory() as d:
        plugin = Path(d)

        def errors(name="test", old="", new=""):
            assert old in good[name], old
            for n, text in good.items():
                (plugin / "skills" / n).mkdir(parents=True, exist_ok=True)
                (plugin / "skills" / n / "SKILL.md").write_text(text.replace(old, new) if n == name and old else text)
            return check_skills(plugin, limits)

        assert not errors()
        assert not errors("auto", "- a push;\n- a merge.", "- a push;\n\n- a  merge.")  # layout is not a change
        for name, old, new in (
                ("test", good["test"], ""), ("test", "name: test", "name: x"), ("test", "description: d", "description:"),
                ("test", "description: d", "description: a: b"), ("test", body, "word"),
                ("auto", "disable-model-invocation: true\n", ""), ("release", "invocation: true", "invocation: false"),
                ("auto", "- a merge.\n", ""), ("auto", "- a push;", "- a push; not for a small change;"),
                ("release", "## Hard limits", "## Notes")):
            assert errors(name, old, new), (name, old, new)
        assert check_skills(plugin, {**limits, "gone": (pattern, "")})

    with tempfile.TemporaryDirectory() as d:
        ours, market = Path(d) / "plugins/agentcraft/.claude-plugin", Path(d) / ".claude-plugin"
        ours.mkdir(parents=True)
        market.mkdir()
        (ours / "plugin.json").write_text('{"name": "a", "version": "1.0.0"}')
        for listed, ok in (('"version": "1.0.0"', True), ('"version": "1.0.1"', False), ('"x": 1', False)):
            (market / "marketplace.json").write_text(
                '{"plugins": [{"name": "a", "source": "./plugins/agentcraft", %s}]}' % listed)
            assert (not check_versions(Path(d))) == ok, listed


if __name__ == "__main__":
    self_test()
    errors, n = check(PLUGIN)
    errors += check_skills(PLUGIN) + check_versions(ROOT)
    for e in errors:
        print("error:", e)
    print(f"{n} files checked, {len(errors)} errors")
    sys.exit(1 if errors else 0)
