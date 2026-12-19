"""Tests for finish_run.py. Run: python3 -m unittest discover -s scripts -v"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import finish_run  # noqa: E402


def run_dir(payload) -> Path:
    d = Path(tempfile.mkdtemp())
    (d / "run.json").write_text(payload if isinstance(payload, str) else json.dumps(payload))
    return d


class TestFinishRun(unittest.TestCase):
    def test_finished_run_writes_transcript_and_usage(self):
        d = run_dir({"result": "Decisions: …", "is_error": False,
                     "usage": {"input_tokens": 3, "output_tokens": 9}, "total_cost_usd": 0.4})
        self.assertEqual(finish_run.finish(d), 0)
        self.assertIn("Decisions", (d / "transcript.md").read_text())
        self.assertIn("out=9", (d / "usage.txt").read_text())
        self.assertFalse((d / "INCOMPLETE").exists())

    def test_errored_run_is_marked_incomplete(self):
        d = run_dir({"result": "You've hit your limit", "is_error": True,
                     "api_error": "usage_limit_reached", "usage": {}})
        self.assertEqual(finish_run.finish(d), 1)
        self.assertIn("usage_limit_reached", (d / "INCOMPLETE").read_text())
        self.assertTrue((d / "transcript.md").exists())

    def test_unreadable_run_is_marked_incomplete(self):
        d = run_dir("not json")
        (d / "transcript.md").write_text("VERB: refine (stale)\n")
        (d / "usage.txt").write_text("usage: stale\n")
        self.assertEqual(finish_run.finish(d), 1)
        self.assertIn("no readable run.json", (d / "INCOMPLETE").read_text())
        self.assertFalse((d / "transcript.md").exists())
        self.assertFalse((d / "usage.txt").exists())
