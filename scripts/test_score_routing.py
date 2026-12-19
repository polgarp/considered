"""Tests for score_routing.py. Run: python3 -m unittest discover -s scripts -v"""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import score_routing  # noqa: E402


def setup(rows, answers, incomplete=()):
    root = Path(tempfile.mkdtemp())
    tsv = root / "routing.tsv"
    tsv.write_text("prompt\texpected_verb\tmust\tmust_not\tfixture\n" + "\n".join(rows) + "\n")
    out = root / "out"
    for i, a in enumerate(answers, 1):
        d = out / f"row{i:02d}"
        d.mkdir(parents=True)
        (d / "transcript.md").write_text(a)
        if i in incomplete:
            (d / "INCOMPLETE").write_text("usage_limit_reached\n")
    return tsv, out


class TestScoreRouting(unittest.TestCase):
    def test_pass(self):
        tsv, out = setup(["Polish it\trefine\t\t\t"], ["VERB: refine\nFIRST STEP: read the record"])
        ok, total, _ = score_routing.score(tsv, out, "opus")
        self.assertEqual((ok, total), (1, 1))

    def test_incomplete_row_fails(self):
        tsv, out = setup(["Polish it\trefine\t\t\t"], ["VERB: refine\nFIRST STEP: read"], incomplete={1})
        ok, total, text = score_routing.score(tsv, out, "opus")
        self.assertEqual(ok, 0)
        self.assertIn("INCOMPLETE", text)

    def test_stripped_trailing_tabs(self):
        tsv, out = setup(["Polish it\trefine"], ["VERB: refine\nFIRST STEP: read"])
        self.assertEqual(score_routing.score(tsv, out, "opus")[0], 1)


class TestVerbCase(unittest.TestCase):
    def test_verb_case_and_emphasis(self):
        tsv, out = setup(["Polish it\trefine", "Critique it\tjudge"],
                         ["VERB: Refine\nFIRST STEP: read", "VERB: **judge**\nFIRST STEP: read"])
        self.assertEqual(score_routing.score(tsv, out, "opus")[0], 2)
