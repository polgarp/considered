"""Tests for scan_cuts.py. Run: python3 -m unittest discover -s scripts -v"""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import scan_cuts  # noqa: E402

PROBES = "id\tjig\twant\tpattern\tnote\nbalance\ttype-04\tpresent\ttext-wrap:\\s*balance\tbalanced headings\ncream\tcolour-01\tabsent\t#F4F1EA\twarm cream page\n"


def corpus(cuts: dict) -> Path:
    root = Path(tempfile.mkdtemp())
    for rel, html in cuts.items():
        f = root / rel / "files" / "cut.html"
        f.parent.mkdir(parents=True)
        f.write_text(html)
    return root


class TestScanCuts(unittest.TestCase):
    def setUp(self):
        self.probes = Path(tempfile.mkdtemp()) / "probes.tsv"
        self.probes.write_text(PROBES)

    def test_counts_hits_per_probe(self):
        root = corpus({"a/landing": "h1{text-wrap: balance}", "b/landing": "body{background:#F4F1EA}"})
        res = scan_cuts.scan(root, self.probes)
        self.assertEqual(res["balance"]["hits"], 1)
        self.assertEqual(res["cream"]["hits"], 1)
        self.assertEqual(res["balance"]["total"], 2)

    def test_want_absent_counts_as_ok_when_missing(self):
        root = corpus({"a/landing": "h1{text-wrap: balance}"})
        res = scan_cuts.scan(root, self.probes)
        self.assertEqual(res["cream"]["ok"], 1)
        self.assertEqual(res["balance"]["ok"], 1)

    def test_blind_copies_are_skipped(self):
        root = corpus({"a/landing": "x", "compare-blind/X/landing": "x"})
        self.assertEqual(scan_cuts.scan(root, self.probes)["balance"]["total"], 1)


class TestTextScope(unittest.TestCase):
    PAGE = ("<!-- Brand · v2 --><style>/* a · b */ h1{x:1}</style>"
            "<script>const s = 'a · b'</script><h1 title='x · y'>Hello</h1>")

    def probes(self, scope):
        p = Path(tempfile.mkdtemp()) / "probes.tsv"
        p.write_text("id\tjig\twant\tpattern\tnote\tscope\n"
                     f"dot\ttype-01\tabsent\t\\S · \\S\tmiddle dot\t{scope}\n")
        return p

    def test_text_scope_ignores_comments_styles_scripts_and_attributes(self):
        root = corpus({"a/landing": self.PAGE})
        self.assertEqual(scan_cuts.scan(root, self.probes("text"))["dot"]["hits"], 0)

    def test_source_scope_still_sees_everything(self):
        root = corpus({"a/landing": self.PAGE})
        self.assertEqual(scan_cuts.scan(root, self.probes("source"))["dot"]["hits"], 1)

    def test_text_scope_sees_visible_text_with_entities_decoded(self):
        root = corpus({"a/landing": "<p>Oslo &middot; 2026</p>"})
        self.assertEqual(scan_cuts.scan(root, self.probes("text"))["dot"]["hits"], 1)

    def test_scope_defaults_to_source(self):
        p = Path(tempfile.mkdtemp()) / "probes.tsv"
        p.write_text(PROBES)
        self.assertEqual(scan_cuts.load(p)[0]["scope"], "source")

    def test_unknown_scope_is_an_error(self):
        root = corpus({"a/landing": self.PAGE})
        with self.assertRaises(ValueError):
            scan_cuts.scan(root, self.probes("visible"))

    def test_text_scope_sees_separators_between_inline_tags(self):
        root = corpus({"a/landing": "<p><span>Oslo</span> · <span>2026</span></p>"})
        self.assertEqual(scan_cuts.scan(root, self.probes("text"))["dot"]["hits"], 1)

    def test_text_scope_includes_visible_attribute_text(self):
        root = corpus({"a/landing": '<input placeholder="Name · Email"><img alt="a · b" src="x.png">'})
        self.assertEqual(scan_cuts.scan(root, self.probes("text"))["dot"]["hits"], 1)
        hidden = corpus({"a/landing": '<div data-x="a · b" class="c · d"></div>'})
        self.assertEqual(scan_cuts.scan(hidden, self.probes("text"))["dot"]["hits"], 0)


class TestEdgeCases(unittest.TestCase):
    def test_runs_folder_named_blind_is_still_scanned(self):
        root = corpus({"a/landing": "h1{text-wrap: balance}"}) / "a"
        renamed = root.parent / "2026-12-16-colour-blind"
        root.rename(renamed)
        probes = Path(tempfile.mkdtemp()) / "probes.tsv"
        probes.write_text(PROBES)
        self.assertEqual(scan_cuts.scan(renamed, probes)["balance"]["total"], 1)

    def test_unknown_want_is_an_error(self):
        probes = Path(tempfile.mkdtemp()) / "probes.tsv"
        probes.write_text("id\tjig\twant\tpattern\tnote\nx\ttype-04\tPresent\tfoo\tn\n")
        with self.assertRaises(ValueError):
            scan_cuts.scan(corpus({"a/landing": "foo"}), probes)


class TestCutKinds(unittest.TestCase):
    def test_scans_one_kind_at_a_time_defaulting_to_test_cuts(self):
        root = corpus({"a/landing": "h1{text-wrap: balance}", "r/app": "h1{text-wrap: balance}"})
        (root / "r" / "app" / "cut.txt").write_text("refine-cut\n")
        probes = Path(tempfile.mkdtemp()) / "probes.tsv"
        probes.write_text(PROBES)
        self.assertEqual(scan_cuts.scan(root, probes)["balance"]["total"], 1)
        self.assertEqual(scan_cuts.scan(root, probes, kind="refine-cut")["balance"]["total"], 1)
        self.assertEqual(scan_cuts.scan(root, probes, kind="flow-cut")["balance"]["total"], 0)
