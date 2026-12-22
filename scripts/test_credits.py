"""Tests for credits.py. Run: python3 -m unittest discover -s scripts -v"""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import credits  # noqa: E402


def history(ledger: str, sources: dict | None = None) -> Path:
    h = Path(tempfile.mkdtemp())
    (h / "ledger.md").write_text("ID · outcome · source · date · reason\n" + ledger)
    (h / "sources").mkdir()
    for slug, header in (sources or {}).items():
        (h / "sources" / f"{slug}.md").write_text(header)
    return h


SRC = {"emil": "# Source: Emil's motion skill\nType: skill · URL: https://example.com/emil · Version: abc · License: MIT · Ingested: 2026-12-20\n"}


class TestCredits(unittest.TestCase):
    def test_credits_excludes_rejected(self):
        out = credits.render(history("motion-09 · reject · emil · 2026-12-20 · vague\n", SRC))
        self.assertNotIn("Emil", out)

    def test_credits_no_reasons(self):
        out = credits.render(history("motion-07 · add · emil · 2026-12-20 · SECRET-REASON\n", SRC))
        self.assertIn("Emil's motion skill", out)
        self.assertNotIn("SECRET-REASON", out)

    def test_credits_groups_by_source(self):
        out = credits.render(history(
            "motion-07 · add · emil · 2026-12-20 · a\ninteraction-02 · add · emil · 2026-12-20 · b\n", SRC))
        self.assertEqual(out.count("Emil's motion skill"), 1)
        self.assertIn("interaction", out)
        self.assertIn("motion", out)

    def test_credits_uses_latest_outcome(self):
        out = credits.render(history(
            "motion-07 · add · emil · 2026-12-20 · a\nmotion-07 · retire · own · 2027-01-02 · pruned\n", SRC))
        self.assertNotIn("Emil", out)

    def test_credits_multiple_sources_and_own(self):
        out = credits.render(history("motion-11 · distill · emil+own · 2026-12-21 · merged\n", SRC))
        self.assertIn("Emil's motion skill", out)
        self.assertIn("https://example.com/emil", out)
        self.assertNotIn("Source: own", out)


class TestCreditsUrl(unittest.TestCase):
    def test_unknown_url_is_not_linked(self):
        src = {"x": "# Source: Some skill\nType: skill · URL: unknown (installed copy) · License: MIT\n"}
        out = credits.render(history("copy-02 · add · x · 2026-12-14 · a\n", src))
        self.assertIn("- Some skill · MIT", out)
        self.assertNotIn("](unknown", out)


class TestReframeKeepsCredit(unittest.TestCase):
    def test_a_reframe_by_a_new_source_keeps_the_original_source(self):
        src = dict(SRC, base="# Source: base\nType: skill · URL: https://example.com/base · Version: 1 · License: MIT · Ingested: 2026-12-15\n")
        out = credits.render(history(
            "layout-03 · add · base · 2026-12-15 · a\nlayout-03 · reframe · emil · 2026-12-20 · b\n", src))
        self.assertIn("[base]", out)
        self.assertIn("Emil", out)

    def test_a_retired_jig_credits_nobody(self):
        src = dict(SRC, base="# Source: base\nType: skill · URL: · Version: 1 · License: MIT · Ingested: 2026-12-15\n")
        out = credits.render(history(
            "layout-03 · add · base · 2026-12-15 · a\nlayout-03 · reframe · emil · 2026-12-20 · b\nlayout-03 · retire · own · 2027-01-02 · c\n", src))
        self.assertNotIn("base", out)
        self.assertNotIn("Emil", out)


class TestA11yCredit(unittest.TestCase):
    def test_a11y_jigs_are_credited(self):
        out = credits.render(history("a11y-02 · add · emil · 2026-12-20 · a\n", SRC))
        self.assertIn("shaped: a11y", out)


class TestWorksList(unittest.TestCase):
    def test_a_source_lists_its_works(self):
        src = {"reading": "# Source: Reading on colour\nType: own-note · URL: · Version: 2026-12 · License: various · Ingested: 2026-12-22\n\n## Works\n- Color Spaces · Bartosz Ciechanowski · https://ciechanow.ski/color-spaces/\n- Flexoki · Steph Ango · https://stephango.com/flexoki\n\n## Notes\nnot listed\n"}
        out = credits.render(history("colour-10 · add · reading · 2026-12-22 · a\n", src))
        self.assertIn("  - [Color Spaces](https://ciechanow.ski/color-spaces/) · Bartosz Ciechanowski", out)
        self.assertIn("  - [Flexoki](https://stephango.com/flexoki) · Steph Ango", out)
        self.assertNotIn("not listed", out)
