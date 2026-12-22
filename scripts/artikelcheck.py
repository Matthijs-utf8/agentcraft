#!/usr/bin/env python3
"""Article check: every legal article in the risk-and-compliance references has a source and a check date.

Usage:
    python3 artikelcheck.py                          # checks references/ against references/sources.md
    python3 artikelcheck.py --no-articles text.md    # also fails when text.md names an article
    python3 artikelcheck.py --vandaag 2027-01-15

Reads `references/sources.md`: a table with columns Law | Article | What it governs | Source | Checked.
Finds every reference such as "art. 26", "art. 26(5)" or "art. 33 GDPR" in the other references
and checks that sources.md has a row for that law and article. The law follows from a suffix
(GDPR, AI Act, DORA, WOR; the Dutch AVG and AI-verordening also count) or from the file: dpia.md is GDPR, ai-act.md is AI Act,
dora-isae.md is DORA.

Errors (exit 1): an article without a row; a row without URL or without a date in Checked; an
article in a --no-articles file; no article found at all. Warning (exit stays 0): a row not
checked for more than 12 months. Exit 2 for a missing file. Standard library only.
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent / "plugins/agentcraft/skills/risk-and-compliance"
REFS = SKILL / "references"
BRONNEN = REFS / "sources.md"
STANDAARD_WET = {"dpia.md": "GDPR", "ai-act.md": "AI Act", "dora-isae.md": "DORA"}
WETTEN = {"gdpr": "GDPR", "avg": "GDPR", "aiact": "AI Act", "ai-act": "AI Act", "ai-verordening": "AI Act",
          "aiverordening": "AI Act", "dora": "DORA", "wor": "WOR"}
VERWIJZING = re.compile(r"\bart(?:ikel|\.)\s*(\d+)(?:\s*(?:lid\s*\d+|\(\d+\)))?(?:\s*(?:sub\s*\w|\w\)))?(?:\s+(GDPR|AVG|AI Act|AI-verordening|DORA|WOR))?", re.I)


def lees_bronnen(pad: Path) -> dict[tuple[str, str], tuple[str, str]]:
    rijen = {}
    for regel in pad.read_text(encoding="utf-8").splitlines():
        cellen = [c.strip() for c in regel.strip().strip("|").split("|")]
        if len(cellen) < 5 or cellen[0] in ("Law", "Wet", "") or set(cellen[0]) <= set("-: "):
            continue
        wet = WETTEN.get(cellen[0].lower().replace(" ", ""), cellen[0])
        for nr in re.findall(r"\d+", cellen[1].split("lid")[0].split("(")[0]):
            rijen[(wet, nr)] = (cellen[3], cellen[4])
    return rijen


def verwijzingen(pad: Path) -> set[tuple[str, str]]:
    standaard = STANDAARD_WET.get(pad.name)
    gevonden = set()
    for m in VERWIJZING.finditer(pad.read_text(encoding="utf-8")):
        wet = WETTEN.get((m.group(2) or "").lower().replace(" ", ""), standaard)
        if wet:
            gevonden.add((wet, m.group(1)))
    return gevonden


def controleer(vandaag: dt.date, zonder: list[Path] = ()) -> tuple[list[str], list[str]]:
    fouten, waarschuwingen = [], []
    bronnen = lees_bronnen(BRONNEN)
    for (wet, nr), (url, gezien) in sorted(bronnen.items()):
        if "http" not in url:
            fouten.append(f"sources.md: {wet} art. {nr} has no URL")
        m = re.search(r"\d{4}-\d{2}-\d{2}", gezien)
        if not m:
            fouten.append(f"sources.md: {wet} art. {nr} has no date in Checked")
        elif (vandaag - dt.date.fromisoformat(m.group(0))).days > 365:
            waarschuwingen.append(f"sources.md: {wet} art. {nr} not checked since {m.group(0)}")
    geteld = 0
    for pad in sorted(REFS.glob("*.md")):
        if pad == BRONNEN:
            continue
        for wet, nr in sorted(verwijzingen(pad)):
            geteld += 1
            if (wet, nr) not in bronnen:
                fouten.append(f"{pad.name}: {wet} art. {nr} is not in sources.md")
    if geteld == 0:
        fouten.append("no article reference found at all: does the check still check anything?")
    for tekst in zonder:
        for nr, regel in enumerate(tekst.read_text(encoding="utf-8").splitlines(), 1):
            if VERWIJZING.search(regel):
                fouten.append(f"{tekst.name} line {nr}: names a legal article; leave law to risk-and-compliance")
    return fouten, waarschuwingen


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--vandaag", type=dt.date.fromisoformat, default=dt.date.today())
    ap.add_argument("--no-articles", nargs="*", type=Path, default=[])
    args = ap.parse_args()
    for pad in (BRONNEN, REFS, *args.no_articles):
        if not pad.exists():
            print(f"missing: {pad}", file=sys.stderr)
            return 2
    fouten, waarschuwingen = controleer(args.vandaag, args.no_articles)
    for w in waarschuwingen:
        print("warning:", w)
    for f in fouten:
        print("error:", f)
    print(f"{len(fouten)} errors, {len(waarschuwingen)} warnings")
    return 1 if fouten else 0


if __name__ == "__main__":
    sys.exit(main())
