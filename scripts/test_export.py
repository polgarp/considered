"""Tests for export.py. Run: python3 -m unittest discover -s scripts -v"""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import export  # noqa: E402


def skill() -> Path:
    root = Path(tempfile.mkdtemp()) / "considered"
    files = {
        "SKILL.md": "router",
        "workshop/VERSION": "1.0.0\n",
        "workshop/verbs/make.md": "make",
        "jigs/BUILT-ON": "1.0.0\n",
        "jigs/probes.tsv": "id\tjig\twant\tpattern\tnote\tscope\nx\ttype-04\tpresent\ty\tn\n",
        "jigs/practices/make-type.md": "[type-04] rule",
        "jigs/calibrations/colour.md": "[colour-01] rule",
    }
    for rel, text in files.items():
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text(text)
    return root


class TestExport(unittest.TestCase):
    def test_full_copy_keeps_jigs(self):
        dest = Path(tempfile.mkdtemp())
        out = export.export(skill(), dest)
        self.assertTrue((out / "jigs/practices/make-type.md").exists())

    def test_workshop_only_has_no_jigs_but_a_working_skeleton(self):
        dest = Path(tempfile.mkdtemp())
        out = export.export(skill(), dest, workshop_only=True)
        self.assertTrue((out / "SKILL.md").exists())
        self.assertTrue((out / "workshop/verbs/make.md").exists())
        self.assertEqual(list((out / "jigs").rglob("*.md")), [])
        self.assertEqual((out / "jigs/BUILT-ON").read_text(), "1.0.0\n")
        self.assertEqual((out / "jigs/probes.tsv").read_text(), "id\tjig\twant\tpattern\tnote\tscope\n")

    def test_refuses_to_overwrite(self):
        dest = Path(tempfile.mkdtemp())
        export.export(skill(), dest)
        with self.assertRaises(FileExistsError):
            export.export(skill(), dest)
