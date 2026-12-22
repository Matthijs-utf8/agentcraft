"""Tests for artikelcheck.py: python3 test_artikelcheck.py"""
import datetime as dt
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import artikelcheck as a  # noqa: E402

KOP = "| Law | Article | What it governs | Source | Checked |\n|---|---|---|---|---|\n"


def opzet(map_, bronnen, ref, verhaal="No legal articles here."):
    refs = map_ / "refs"
    refs.mkdir()
    (refs / "sources.md").write_text(KOP + bronnen)
    (refs / "ai-act.md").write_text(ref)
    (map_ / "verhaal.md").write_text(verhaal)
    a.REFS, a.BRONNEN = refs, refs / "sources.md"
    return [map_ / "verhaal.md"]


def check(**kw):
    with tempfile.TemporaryDirectory() as d:
        zonder = opzet(Path(d), **kw)
        return a.controleer(dt.date(2026, 12, 21), zonder)


def test():
    goed = "| AI Act | 26 | plichten | https://x.eu/26 | 2026-12-21 |\n"
    assert check(bronnen=goed, ref="See art. 26(5).") == ([], [])
    f, _ = check(bronnen=goed, ref="See art. 29.")
    assert any("art. 29 is not in" in x for x in f), f
    f, _ = check(bronnen=goed, ref="See art. 26 and art. 33 GDPR.")
    assert any("GDPR art. 33" in x for x in f), f
    f, _ = check(bronnen="| AI Act | 26 | plichten | geen | 2026-12-21 |\n", ref="art. 26")
    assert any("has no URL" in x for x in f), f
    _, w = check(bronnen="| AI Act | 26 | p | https://x | 2025-01-01 |\n", ref="art. 26")
    assert w, w
    f, _ = check(bronnen=goed, ref="art. 26", verhaal="Notify within 72 hours (art. 33 GDPR).")
    assert any("verhaal.md line 1" in x for x in f), f
    f, _ = check(bronnen=goed, ref="No references.")
    assert any("no article reference" in x for x in f), f
    print("ok")


if __name__ == "__main__":
    test()
