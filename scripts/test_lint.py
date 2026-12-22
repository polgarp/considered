"""Tests for lint.py. Run: python3 -m unittest discover -s scripts -v"""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import lint as cp  # noqa: E402

GOOD_JIG = """# Make · motion

[motion-07] Animate from an already-visible state.
Why: content hidden until JS runs reads as broken on slow devices.
Not when: the reveal is the content (a story, a showcase).
Check: no element starts at opacity 0 without a fallback.
"""


def make_skill(files: dict) -> Path:
    """Build a minimal valid skill dir, then overlay `files` (path -> text, None deletes)."""
    root = Path(tempfile.mkdtemp())
    base = {
        "SKILL.md": "---\nname: x\ndescription: A short description.\n---\n\nRouter.\n",
        "workshop/VERSION": "0.1.0\n",
        "jigs/BUILT-ON": "0.1.0\n",
        "workshop/verbs/make.md": "# make\n\n1. Load `jigs/practices/make-motion.md`.\n",
        "jigs/practices/make-motion.md": GOOD_JIG,
    }
    base.update(files)
    for rel, text in base.items():
        p = root / rel
        if text is None:
            if p.exists():
                p.unlink()
            continue
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
    return root


def rules(skill: Path, **kw) -> set:
    return {p.rule for p in cp.check_all(skill, **kw)}


class TestLint(unittest.TestCase):
    def test_good_skill_is_clean(self):
        self.assertEqual(rules(make_skill({})), set())

    def test_jig_template(self):
        bad = GOOD_JIG.replace("Why: content hidden until JS runs reads as broken on slow devices.\n", "")
        self.assertIn("TEMPLATE", rules(make_skill({"jigs/practices/make-motion.md": bad})))
        bad2 = GOOD_JIG.replace("Not when: the reveal is the content (a story, a showcase).\n", "")
        self.assertIn("TEMPLATE", rules(make_skill({"jigs/practices/make-motion.md": bad2})))

    def test_calibration_needs_observed(self):
        cal = GOOD_JIG.replace("[motion-07]", "[cal-01]")
        self.assertIn("TEMPLATE", rules(make_skill({"jigs/calibrations/motion.md": cal})))
        ok = cal + "Observed: 2026-12-14 · opus\n"
        self.assertNotIn("TEMPLATE", rules(make_skill({"jigs/calibrations/motion.md": ok})))

    def test_unique_ids(self):
        r = rules(make_skill({"jigs/practices/refine-motion.md": GOOD_JIG}))
        self.assertIn("DUP_ID", r)

    def test_one_level_refs(self):
        linked = GOOD_JIG + "Note: see [motion](other.md) for more.\n"
        self.assertIn("NESTED_REF", rules(make_skill({"jigs/practices/make-motion.md": linked})))
        bare = GOOD_JIG + "Note: details in practices/refine-motion.md.\n"
        self.assertIn("NESTED_REF", rules(make_skill({"jigs/practices/make-motion.md": bare})))

    def test_verb_paths_exist(self):
        verb = "# make\n\n1. Load `jigs/practices/make-type.md`.\n"
        self.assertIn("MISSING_PATH", rules(make_skill({"workshop/verbs/make.md": verb})))

    def test_verb_path_patterns_are_not_checked(self):
        verb = "# make\n\n1. Load `jigs/practices/make-<discipline>.md` and `jigs/checks/*.md`.\n"
        self.assertNotIn("MISSING_PATH", rules(make_skill({"workshop/verbs/make.md": verb})))

    def test_size_cap(self):
        long = GOOD_JIG + "\n" * 130
        self.assertIn("CAP", rules(make_skill({"jigs/practices/make-motion.md": long})))

    def test_absolutes(self):
        shouty = GOOD_JIG.replace("Animate from", "NEVER animate except from").replace(
            "Not when: the reveal is the content (a story, a showcase).", "Not when: —")
        self.assertIn("ABSOLUTE", rules(make_skill({"jigs/practices/make-motion.md": shouty})))
        argued = GOOD_JIG.replace("Animate from", "NEVER animate except from").replace(
            "Not when: the reveal is the content (a story, a showcase).",
            "Not when: no exception found; hidden-first content fails every slow device.")
        self.assertNotIn("ABSOLUTE", rules(make_skill({"jigs/practices/make-motion.md": argued})))
        quiet = GOOD_JIG.replace("Animate from", "Never animate except from").replace(
            "Not when: the reveal is the content (a story, a showcase).", "Not when: —")
        self.assertIn("ABSOLUTE", rules(make_skill({"jigs/practices/make-motion.md": quiet})))

    def test_probes(self):
        head = "id\tjig\twant\tpattern\tnote\tscope\n"
        good = head + "p1\tmotion-07\tabsent\topacity:\\s*0\thidden first\ttext\n"
        self.assertNotIn("PROBE", rules(make_skill({"jigs/probes.tsv": good})))
        for bad in ("p1\tmotion-99\tabsent\tx\tn\n", "p1\tmotion-07\tPresent\tx\tn\n",
                    "p1\tmotion-07\tabsent\tx\tn\tvisible\n", "p1\tmotion-07\tabsent\t(unclosed\tn\n"):
            self.assertIn("PROBE", rules(make_skill({"jigs/probes.tsv": head + bad})), bad)

    def test_stray_line_in_a_jig_is_flagged(self):
        stray = GOOD_JIG.replace("Why:", "An unlabelled sentence.\nWhy:")
        self.assertIn("TEMPLATE", rules(make_skill({"jigs/practices/make-motion.md": stray})))
        self.assertNotIn("TEMPLATE", rules(make_skill({})))

    def test_description_length(self):
        long = "---\nname: x\ndescription: " + "a" * 1025 + "\n---\n"
        self.assertIn("DESC_LEN", rules(make_skill({"SKILL.md": long})))

    def test_built_on_matches_is_warning(self):
        skill = make_skill({"jigs/BUILT-ON": "0.0.9\n"})
        problems = cp.check_all(skill)
        self.assertIn("VERSION", {p.rule for p in problems})
        self.assertEqual(cp.exit_code(problems), 0)

    def test_orphan_ids(self):
        hist = Path(tempfile.mkdtemp())
        (hist / "ledger.md").write_text(
            "# Ledger\n\nID · outcome · source · date · reason\n\n"
            "motion-07 · add · demo · 2026-12-14 · first\n"
            "motion-08 · add · demo · 2026-12-14 · gone missing\n"
            "motion-09 · reject · demo · 2026-12-14 · vague\n")
        self.assertIn("ORPHAN", rules(make_skill({}), history=hist))  # motion-08 has no jig
        (hist / "ledger.md").write_text(
            "motion-07 · add · demo · 2026-12-14 · first\n"
            "motion-09 · reject · demo · 2026-12-14 · vague\n")
        self.assertNotIn("ORPHAN", rules(make_skill({}), history=hist))
        (hist / "ledger.md").write_text("motion-09 · reject · demo · 2026-12-14 · vague\n")
        self.assertIn("ORPHAN", rules(make_skill({}), history=hist))  # motion-07 has no row

    def test_retired_ids_are_not_orphans(self):
        hist = Path(tempfile.mkdtemp())
        (hist / "ledger.md").write_text(
            "motion-07 · add · demo · 2026-12-14 · first\n"
            "motion-03 · add · demo · 2026-12-01 · old\n"
            "motion-03 · retire · demo · 2026-12-14 · distilled into motion-07\n")
        self.assertNotIn("ORPHAN", rules(make_skill({}), history=hist))

    def test_personal_data(self):
        leaky = GOOD_JIG.replace("slow devices.", "slow devices (see /Users/someone/notes).")  # privacy-ok
        self.assertIn("PRIVATE", rules(make_skill({"jigs/practices/make-motion.md": leaky})))
        mail = GOOD_JIG.replace("slow devices.", "slow devices, says me@example.com.")  # privacy-ok
        self.assertIn("PRIVATE", rules(make_skill({"jigs/practices/make-motion.md": mail})))
        terms = Path(tempfile.mkdtemp()) / "terms.txt"
        terms.write_text("Zorbleton\n")
        named = GOOD_JIG.replace("slow devices.", "slow devices, as on Zorbleton.")
        self.assertIn("PRIVATE", rules(make_skill({"jigs/practices/make-motion.md": named}), private_terms=terms))
        self.assertNotIn("PRIVATE", rules(make_skill({}), private_terms=terms))
        shouted = GOOD_JIG.replace("slow devices.", "slow devices, as on ZORBLETON and zorbleton.")
        self.assertIn("PRIVATE", rules(make_skill({"jigs/practices/make-motion.md": shouted}), private_terms=terms))

    def test_nothing_inside_the_skill_is_exempt_from_privacy(self):
        # the owner's layer lives outside the skill (~/.considered), so no folder in it is private
        skill = make_skill({"personal/makers-mark.md": "Lives at /Users/someone\n"})  # privacy-ok
        self.assertIn("PRIVATE", rules(skill))

    def test_ledger_is_read_only_when_given(self):
        # a user's own ledger has no rows for the shipped jigs: no history, no orphan check
        self.assertNotIn("ORPHAN", rules(make_skill({})))
        self.assertFalse(hasattr(cp, "default_history"))

    def test_upgrade_leaves_jigs(self):
        import shutil
        before = make_skill({})
        after = Path(tempfile.mkdtemp()) / "after"
        shutil.copytree(before, after)
        (after / "workshop" / "VERSION").write_text("0.2.0\n")
        (after / "jigs" / "BUILT-ON").write_text("0.2.0\n")
        self.assertNotIn("UPGRADE_TOUCHED_JIGS", rules(after, compare=before))
        (after / "jigs" / "practices" / "make-motion.md").write_text(GOOD_JIG + "\n")
        self.assertIn("UPGRADE_TOUCHED_JIGS", rules(after, compare=before))
        (after / "jigs" / "practices" / "make-motion.md").write_text(GOOD_JIG)
        (after / "jigs" / "checks").mkdir()
        (after / "jigs" / "checks" / "new.md").write_text("# new\n")
        self.assertIn("UPGRADE_TOUCHED_JIGS", rules(after, compare=before))

    def test_malformed_ledger_rows(self):
        hist = Path(tempfile.mkdtemp())
        for row in ["| copy-13 | add | demo | 2026-12-14 | x |", "copy-14 · Add · demo · 2026-12-14 · x",
                    "- copy-15 · add · demo · 2026-12-14 · x"]:
            (hist / "ledger.md").write_text("motion-07 · add · demo · 2026-12-14 · first\n" + row + "\n")
            self.assertIn("MALFORMED", rules(make_skill({}), history=hist), row)

    def test_unknown_outcome(self):
        hist = Path(tempfile.mkdtemp())
        (hist / "ledger.md").write_text("motion-07 · add · demo · 2026-12-14 · first\n"
                                        "motion-07 · keep · demo · 2026-12-15 · ?\n")
        self.assertIn("MALFORMED", rules(make_skill({}), history=hist))

    def test_ledger_reason_may_mention_ids(self):
        hist = Path(tempfile.mkdtemp())
        (hist / "ledger.md").write_text("motion-07 · add · demo · 2026-12-14 · distilled from motion-03\n")
        self.assertNotIn("MALFORMED", rules(make_skill({}), history=hist))

    def test_list_style_jig(self):
        bad = GOOD_JIG + "\n- [copy-16] ALWAYS do X.\n"
        self.assertIn("MALFORMED", rules(make_skill({"jigs/practices/make-motion.md": bad})))

    def test_repo_privacy_scan(self):
        repo = Path(tempfile.mkdtemp())
        (repo / "scripts").mkdir()
        (repo / "scripts" / "x.py").write_text("path = '/Users/someone/x'\n")  # privacy-ok
        (repo / ".git").mkdir()
        (repo / ".git" / "config").write_text("/Users/ignored\n")  # privacy-ok
        found = cp.scan_privacy(repo)
        self.assertEqual([p.path for p in found], ["scripts/x.py"])

    def test_privacy_ok_marker_exempts_a_line(self):
        repo = Path(tempfile.mkdtemp())
        (repo / "x.py").write_text("ok = '/Users/fixture'  # privacy-ok\nbad = '/Users/real'\n")
        self.assertEqual([p.line for p in cp.scan_privacy(repo)], [2])

    def test_unreachable_jig_file(self):
        # make.md only loads jigs/practices/make-motion.md (literal); a refine file nobody loads is unreachable
        skill = make_skill({"jigs/practices/refine-motion.md": GOOD_JIG.replace("motion-07", "motion-08")})
        self.assertIn("REACH", rules(skill))

    def test_reach_follows_patterns(self):
        verb = "# make\n\n1. Load `jigs/practices/make-<discipline>.md` and `jigs/calibrations/<discipline>.md`.\n"
        skill = make_skill({"workshop/verbs/make.md": verb,
                            "jigs/calibrations/type.md": "# c\n\n[type-01] x.\nWhy: y.\nNot when: z.\nObserved: 2026-12-15 · opus\n"})
        self.assertNotIn("REACH", rules(skill))

    def test_hold_is_a_known_outcome_without_a_jig(self):
        hist = Path(tempfile.mkdtemp())
        (hist / "ledger.md").write_text("motion-07 · add · demo · 2026-12-14 · a\n"
                                        "copy-01 · hold · demo · 2026-12-14 · after a refine cut exists\n")
        r = rules(make_skill({}), history=hist)
        self.assertNotIn("MALFORMED", r)
        self.assertNotIn("ORPHAN", r)


if __name__ == "__main__":
    unittest.main()


class TestA11yIds(unittest.TestCase):
    def test_discipline_names_with_digits_are_jigs(self):
        jig = GOOD_JIG.replace("[motion-07]", "[a11y-07]").replace("Make · motion", "Make · a11y")
        skill = make_skill({"jigs/practices/make-motion.md": None, "jigs/practices/make-a11y.md": jig,
                            "workshop/verbs/make.md": "# make\n\n1. Load `jigs/practices/make-a11y.md`.\n"})
        hist = Path(tempfile.mkdtemp()); (hist / "ledger.md").write_text("ID · outcome\n")
        self.assertIn("ORPHAN", rules(skill, history=hist))
