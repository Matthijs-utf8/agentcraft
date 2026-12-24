"""Build one zip per skill for upload to claude.ai (Settings > Capabilities > Skills).

A skill in the plugin reads shared files from ../../references/. claude.ai gets one folder per skill,
so each zip holds the skill plus a copy of those shared files in `shared/`, with the paths rewritten.
A skill that reads other skills (`auto`) cannot work alone and gets no zip.

    python3 scripts/package_skills.py          # writes dist/<skill>.zip
"""
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "agentcraft"
SHARED = PLUGIN / "references"
DIST = ROOT / "dist"
TEXT = {".md", ".py", ".json", ".txt"}


def rewrite(text: str, depth: int) -> str:
    """Point ../../references/ (seen from the skill root, `depth` folders down) at shared/."""
    up = "../" * depth
    text = re.sub(r"(?:\.\./){%d}references/" % (depth + 2), up + "shared/", text)
    return text


def package(skill: Path) -> Path:
    out = DIST / f"{skill.name}.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(skill.rglob("*")):
            if f.is_dir() or f.name == ".DS_Store" or "__pycache__" in f.parts:
                continue
            rel = f.relative_to(skill)
            arc = f"{skill.name}/{rel.as_posix()}"
            if f.suffix in TEXT:
                z.writestr(arc, rewrite(f.read_text(encoding="utf-8"), len(rel.parts) - 1))
            else:
                z.write(f, arc)
        for f in sorted(SHARED.rglob("*.md")):
            z.write(f, f"{skill.name}/shared/{f.relative_to(SHARED).as_posix()}")
    return out


def needs_others(text: str) -> bool:
    """Whether the skill reads the file of another skill, which a zip of one skill does not hold."""
    return bool(re.search(r"\.\./[\w-]+/SKILL\.md", text))


def check(zpath: Path) -> list[str]:
    errors = []
    with zipfile.ZipFile(zpath) as z:
        names = z.namelist()
        top = zpath.stem
        if f"{top}/SKILL.md" not in names:
            errors.append(f"{zpath.name}: no SKILL.md at the top")
        for n in names:
            if n.endswith((".md", ".py")) and re.search(r"\.\./\.\./references/", z.read(n).decode("utf-8")):
                errors.append(f"{zpath.name}: {n} still points outside the skill")
            if n.endswith(".md") and needs_others(z.read(n).decode("utf-8")):
                errors.append(f"{zpath.name}: {n} reads another skill")
    return errors


if __name__ == "__main__":
    assert rewrite("see ../../references/x.md", 0) == "see shared/x.md"
    assert rewrite("see ../../../references/x.md", 1) == "see ../shared/x.md"
    assert needs_others("read `../build/SKILL.md`") and not needs_others("read `SKILL.md`")
    DIST.mkdir(exist_ok=True)
    for old in DIST.glob("*.zip"):
        old.unlink()
    errors = []
    for skill in sorted(p for p in (PLUGIN / "skills").iterdir() if (p / "SKILL.md").exists()):
        if needs_others((skill / "SKILL.md").read_text(encoding="utf-8")):
            print(f"no zip for {skill.name}: it reads other skills")
            continue
        errors += check(package(skill))
    for e in errors:
        print("error:", e)
    print(f"{len(list(DIST.glob('*.zip')))} zips in dist/, {len(errors)} errors")
    sys.exit(1 if errors else 0)
