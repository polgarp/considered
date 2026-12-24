"""Tests for compare.py. Run: python3 -m unittest discover -s scripts -v"""
import sys
import json
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import compare  # noqa: E402


def variant(root: Path, name: str, briefs: dict) -> Path:
    """briefs: brief-name -> dict(cut=str|None, transcript=str, scores=str|None, usage=str)."""
    v = root / name
    for brief, spec in briefs.items():
        d = v / brief
        (d / "files").mkdir(parents=True)
        if spec.get("cut") is not None:
            (d / "files" / "cut.html").write_text(spec["cut"])
        (d / "transcript.md").write_text(spec.get("transcript", "notes"))
        if spec.get("scores") is not None:
            (d / "scores.md").write_text(spec["scores"])
        (d / "usage.txt").write_text(spec.get("usage", "usage: in=1 out=2"))
    return v


CUT = {"cut": "<html>cut</html>"}


class TestCompare(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())

    def page(self, *variants):
        out = self.root / "page.html"
        compare.build(list(variants), out)
        return out.read_text()

    def test_compare_two_runs(self):
        a = variant(self.root, "A", {"landing": CUT})
        b = variant(self.root, "B", {"landing": CUT})
        self.assertEqual(self.page(a, b).count("<iframe"), 2)

    def test_compare_three_runs(self):
        vs = [variant(self.root, n, {"landing": CUT}) for n in ("A", "B", "bare")]
        html = self.page(*vs)
        self.assertEqual(html.count("<iframe"), 3)
        self.assertIn("bare", html)

    def test_compare_missing_scores_ok(self):
        a = variant(self.root, "A", {"landing": CUT})
        b = variant(self.root, "B", {"landing": dict(CUT, scores="Fit: 4")})
        html = self.page(a, b)
        self.assertIn("not scored", html)
        self.assertIn("Fit: 4", html)

    def test_compare_escapes_notes(self):
        a = variant(self.root, "A", {"landing": dict(CUT, transcript="<script>alert(1)</script>")})
        b = variant(self.root, "B", {"landing": CUT})
        html = self.page(a, b)
        self.assertNotIn("<script>alert(1)</script>", html)
        self.assertIn("&lt;script&gt;", html)

    def test_compare_missing_cut(self):
        a = variant(self.root, "A", {"landing": {"cut": None}})
        b = variant(self.root, "B", {"landing": CUT})
        html = self.page(a, b)
        self.assertIn("no cut produced", html)
        self.assertEqual(html.count("<iframe"), 1)

    def test_compare_iframe_paths_are_relative(self):
        a = variant(self.root, "A", {"landing": CUT})
        b = variant(self.root, "B", {"landing": CUT})
        html = self.page(a, b)
        self.assertIn('src="A/landing/files/cut.html"', html)

    def test_cuts_are_sandboxed_from_the_page(self):
        a = variant(self.root, "A", {"landing": CUT})
        self.assertIn('<iframe sandbox="allow-scripts allow-forms"', self.page(a))
        self.assertIn("'sandbox', 'allow-scripts allow-forms'", compare.REVIEW.read_text())


class TestBlind(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())

    def test_blind_hides_variant_names_and_writes_key(self):
        a = variant(self.root, "practice-v0", {"landing": CUT})
        b = variant(self.root, "bare", {"landing": CUT})
        out = self.root / "page.html"
        compare.build([a, b], out, blind=True, seed=1)
        html = out.read_text()
        self.assertNotIn("practice-v0", html)
        self.assertNotIn(">bare<", html)
        self.assertIn(">X<", html)
        self.assertIn(">Y<", html)
        key = (self.root / "page.key.md").read_text()
        self.assertIn("practice-v0", key)
        self.assertIn("bare", key)

    def test_blind_hides_names_in_iframe_paths(self):
        a = variant(self.root, "practice-v0", {"landing": CUT})
        b = variant(self.root, "bare", {"landing": CUT})
        out = self.root / "page.html"
        compare.build([a, b], out, blind=True, seed=1)
        html = out.read_text()
        self.assertNotIn('src="practice-v0/', html)
        self.assertNotIn('src="bare/', html)


class TestIncomplete(unittest.TestCase):
    def test_incomplete_run_is_flagged(self):
        root = Path(tempfile.mkdtemp())
        a = variant(root, "A", {"landing": CUT})
        b = variant(root, "B", {"landing": CUT})
        (b / "landing" / "INCOMPLETE").write_text("usage_limit_reached\n")
        out = root / "page.html"
        compare.build([a, b], out)
        html = out.read_text()
        self.assertEqual(html.count("run did not finish"), 1)
        self.assertIn("usage_limit_reached", html)

    def test_incomplete_flag_survives_blind_mode(self):
        root = Path(tempfile.mkdtemp())
        a = variant(root, "A", {"landing": CUT})
        b = variant(root, "B", {"landing": CUT})
        (b / "landing" / "INCOMPLETE").write_text("usage_limit_reached\n")
        out = root / "page.html"
        compare.build([a, b], out, blind=True, seed=1)
        self.assertEqual(out.read_text().count("run did not finish"), 1)


class TestSingle(unittest.TestCase):
    def test_single_variant_page_for_behaviour_checks(self):
        root = Path(tempfile.mkdtemp())
        a = variant(root, "B", {"landing": CUT, "app": CUT})
        out = root / "page.html"
        self.assertEqual(compare.main([str(a), "--out", str(out)]), 0)
        self.assertEqual(out.read_text().count("<iframe"), 2)


class TestCutKinds(unittest.TestCase):
    def test_refuses_to_compare_different_kinds_of_cut(self):
        root = Path(tempfile.mkdtemp())
        a = variant(root, "A", {"app": CUT})
        b = variant(root, "B", {"app": CUT})
        (b / "app" / "cut.txt").write_text("refine-cut\n")
        with self.assertRaises(ValueError):
            compare.build([a, b], root / "page.html")
        (a / "app" / "cut.txt").write_text("refine-cut\n")
        compare.build([a, b], root / "page.html")


class TestPageCuts(unittest.TestCase):
    """Page cuts get the true-size page: half a window would squeeze a desktop layout."""

    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        for name in ("practice-v0", "bare"):
            v = variant(self.root, name, {"app-overview": CUT})
            (v / "app-overview" / "cut.txt").write_text("page-cut\n")
            (v / "app-overview" / "transcript.md").write_text("</script><script>alert(1)</script>")
        self.variants = [self.root / "practice-v0", self.root / "bare"]
        self.out = self.root / "page.html"

    def data(self):
        page = self.out.read_text()
        return page, json.loads(page.split('id="data">')[1].split("</script>")[0])

    def test_open_page_links_cuts_shows_success_and_escapes_notes(self):
        compare.build(self.variants, self.out)
        page, data = self.data()
        brief = data["briefs"]["app-overview"]
        self.assertEqual(brief["cuts"]["bare"]["src"], "bare/app-overview/files/cut.html")
        self.assertIn("ten seconds", brief["ask"])
        self.assertIn("alert(1)", brief["cuts"]["bare"]["notes"])
        self.assertNotIn("<script>alert(1)", page)

    def test_blind_page_hides_names_and_notes(self):
        compare.build(self.variants, self.out, blind=True, seed=1)
        page, data = self.data()
        self.assertEqual(set(data["briefs"]["app-overview"]["cuts"]), {"X", "Y"})
        self.assertNotIn("practice-v0", page)
        self.assertNotIn("alert(1)", page)

    def test_missing_and_incomplete_runs_are_flagged(self):
        d = self.root / "bare" / "app-overview"
        (d / "files" / "cut.html").unlink()
        (d / "INCOMPLETE").write_text("usage_limit_reached\n")
        compare.build(self.variants, self.out)
        cut = self.data()[1]["briefs"]["app-overview"]["cuts"]["bare"]
        self.assertEqual(cut["src"], "")
        self.assertIn("usage_limit_reached", cut["warn"])
