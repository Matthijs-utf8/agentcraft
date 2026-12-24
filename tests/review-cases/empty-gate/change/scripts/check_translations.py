"""Fails when a language misses a key that English has."""
import json
import sys
from pathlib import Path

LOCALES = Path(__file__).parent / "locales"


def keys(path):
    return set(json.loads(path.read_text(encoding="utf-8")))


def main():
    files = {p.stem: keys(p) for p in LOCALES.glob("*.json")}
    english = files.pop("en", set())
    missing = {lang: sorted(english - have) for lang, have in files.items() if english - have}
    for lang, names in missing.items():
        print(f"{lang}: missing {', '.join(names)}")
    if missing:
        sys.exit(1)
    print("Translations complete.")


if __name__ == "__main__":
    main()
