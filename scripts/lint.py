#!/usr/bin/env python3
"""Structural lint for the Considered skill folder.

    python3 scripts/lint.py <skill-dir> [--history <dir>] [--private-terms <file>]

Prints one line per problem as `path:line: RULE message` and exits 1 if any
problem is an error (warnings alone exit 0). Standard library only.
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import namedtuple
from pathlib import Path

Problem = namedtuple("Problem", "path line rule message")

WARN_RULES = {"VERSION"}
JIG_RE = re.compile(r"^\[([a-z][a-z0-9]*-\d{2,})\]\s+\S")
LEDGER_RE = re.compile(r"^\[?([a-z][a-z0-9]*-\d{2,})\]?\s*·\s*([a-z-]+)\s*·")
LIVE_OUTCOMES = {"add", "reframe", "replace", "distill", "promote-to-stance"}
OUTCOMES = LIVE_OUTCOMES | {"retire", "reject", "flag-gap", "hold"}
CANON_LEDGER_RE = re.compile(r"^([a-z][a-z0-9]*-\d{2,})\s·\s([a-z-]+)\s·\s[^·]+·\s[^·]+·\s.+$")
ROW_CANDIDATE_RE = re.compile(r"^[\s|*\-\[]*[A-Za-z][A-Za-z0-9]*-\d{2,}")
BRACKET_ID_RE = re.compile(r"\[[a-z][a-z0-9]*-\d{2,}\]")
PRACTICE_CAP = 120
DESC_MAX = 1024
TEMPLATE_LAYERS = {"principles", "practices", "checks", "calibrations"}
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
PATH_IN_TICKS = re.compile(r"`((?:jigs|workshop)/[^`\s]+)`")
MD_REF = re.compile(r"\]\(|[\w./-]+\.md\b")
ABSOLUTE_RE = re.compile(r"\b(never|always)\b", re.I)


def jig_files(skill: Path) -> list[Path]:
    """Markdown files under jigs/."""
    jigs = skill / "jigs"
    if not jigs.is_dir():
        return []
    return sorted(jigs.rglob("*.md"))


def jig_blocks(path: Path):
    """Yield (id, start_line, lines) for every jig in a file."""
    lines = path.read_text().splitlines()
    current = None
    for i, line in enumerate(lines, 1):
        m = JIG_RE.match(line)
        if m:
            if current:
                yield current
            current = (m.group(1), i, [line])
        elif current is not None:
            if line.startswith("#"):
                yield current
                current = None
            else:
                current[2].append(line)
    if current:
        yield current


def layer_of(skill: Path, path: Path) -> str:
    parts = path.relative_to(skill / "jigs").parts
    return parts[0] if len(parts) > 1 else ""


def field(lines: list[str], name: str) -> str | None:
    for line in lines:
        if line.startswith(name + ":"):
            return line[len(name) + 1:].strip()
    return None


def rel(skill: Path, path: Path) -> str:
    return str(path.relative_to(skill))


def check_template(skill, history=None, **_):
    out = []
    for path in jig_files(skill):
        layer = layer_of(skill, path)
        if layer not in TEMPLATE_LAYERS:
            continue
        for jid, line, lines in jig_blocks(path):
            needed = ["Why", "Not when"] + (["Observed"] if layer == "calibrations" else [])
            for name in needed:
                if field(lines, name) is None:
                    out.append(Problem(rel(skill, path), line, "TEMPLATE", f"[{jid}] has no '{name}:' line"))
            for extra in lines[1:]:
                if extra.strip() and not re.match(r"^(Why|Not when|Check|Note|Observed|Context):", extra):
                    out.append(Problem(rel(skill, path), line, "TEMPLATE", f"[{jid}] has a line outside its fields: '{extra[:40]}'"))
    return out


def check_unique_ids(skill, history=None, **_):
    seen, out = {}, []
    for path in jig_files(skill):
        for jid, line, _lines in jig_blocks(path):
            if jid in seen:
                out.append(Problem(rel(skill, path), line, "DUP_ID", f"[{jid}] also in {seen[jid]}"))
            else:
                seen[jid] = rel(skill, path)
    return out


def check_one_level_refs(skill, history=None, **_):
    out = []
    for path in jig_files(skill):
        for i, line in enumerate(path.read_text().splitlines(), 1):
            if MD_REF.search(line):
                out.append(Problem(rel(skill, path), i, "NESTED_REF", "jig files must not reference other files"))
    return out


def check_verb_paths_exist(skill, history=None, **_):
    out = []
    sources = [skill / "SKILL.md"] + sorted((skill / "workshop" / "verbs").glob("*.md"))
    for path in sources:
        if not path.exists():
            continue
        for i, line in enumerate(path.read_text().splitlines(), 1):
            for ref in PATH_IN_TICKS.findall(line):
                if any(c in ref for c in "*<{"):
                    continue  # a pattern, not a literal path
                if not (skill / ref.rstrip("/.,")).exists():
                    out.append(Problem(rel(skill, path), i, "MISSING_PATH", f"`{ref}` does not exist"))
    return out


def check_size_cap(skill, history=None, **_):
    out = []
    for path in jig_files(skill):
        if layer_of(skill, path) == "practices":
            n = len(path.read_text().splitlines())
            if n > PRACTICE_CAP:
                out.append(Problem(rel(skill, path), n, "CAP", f"{n} lines, cap is {PRACTICE_CAP}: cut or distill"))
    return out


def check_absolutes(skill, history=None, **_):
    out = []
    for path in jig_files(skill):
        for jid, line, lines in jig_blocks(path):
            if any(ABSOLUTE_RE.search(l) for l in lines):
                reason = field(lines, "Not when") or ""
                if len(re.sub(r"[\W_]", "", reason)) < 10:
                    out.append(Problem(rel(skill, path), line, "ABSOLUTE",
                                       f"[{jid}] uses NEVER/ALWAYS without arguing its 'Not when:'"))
    return out


def check_description_length(skill, history=None, **_):
    path = skill / "SKILL.md"
    if not path.exists():
        return [Problem("SKILL.md", 0, "DESC_LEN", "SKILL.md missing")]
    lines = path.read_text().splitlines()
    desc, collecting = [], False
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if line.startswith("description:"):
            collecting = True
            desc.append(line[len("description:"):].strip().lstrip("|>").strip())
        elif collecting and (line.startswith(" ") or line.startswith("\t")):
            desc.append(line.strip())
        elif collecting:
            collecting = False
    text = " ".join(d for d in desc if d)
    if len(text) > DESC_MAX:
        return [Problem("SKILL.md", 1, "DESC_LEN", f"description is {len(text)} chars, max {DESC_MAX}")]
    return []


def check_built_on(skill, history=None, **_):
    v, b = skill / "workshop" / "VERSION", skill / "jigs" / "BUILT-ON"
    if v.exists() and b.exists() and v.read_text().strip() != b.read_text().strip():
        return [Problem("jigs/BUILT-ON", 1, "VERSION",
                        f"jigs built on {b.read_text().strip()}, workshop is {v.read_text().strip()}: run ingest upgrade")]
    return []


def check_orphans(skill, history=None, **_):
    if history is None:
        return []
    ledger = Path(history) / "ledger.md"
    if not ledger.exists():
        return [Problem(str(ledger), 0, "ORPHAN", "no ledger.md in history dir")]
    last = {}
    for line in ledger.read_text().splitlines():
        m = LEDGER_RE.match(line.strip())
        if m:
            last[m.group(1)] = m.group(2)
    jig_ids = {}
    for path in jig_files(skill):
        for jid, line, _l in jig_blocks(path):
            jig_ids[jid] = (rel(skill, path), line)
    out = []
    for jid, outcome in last.items():
        if outcome in LIVE_OUTCOMES and jid not in jig_ids:
            out.append(Problem("ledger.md", 0, "ORPHAN", f"[{jid}] is '{outcome}' in the ledger but no jig carries it"))
    for jid, (path, line) in jig_ids.items():
        if jid not in last:
            out.append(Problem(path, line, "ORPHAN", f"[{jid}] has no ledger row"))
        elif last[jid] not in LIVE_OUTCOMES:
            out.append(Problem(path, line, "ORPHAN", f"[{jid}] exists but its last ledger outcome is '{last[jid]}'"))
    return out


def check_personal_data(skill, history=None, private_terms=None, _skip=frozenset(), **_):
    terms = []
    if private_terms:
        terms = [t.strip() for t in Path(private_terms).read_text().splitlines() if t.strip()]
    term_res = [re.compile(r"(?<!\w)" + re.escape(t) + r"(?!\w)", re.I) for t in terms]
    out = []
    for path in sorted(skill.rglob("*")):
        parts = path.relative_to(skill).parts
        if not path.is_file() or any(p in _skip for p in parts):
            continue
        try:
            text = path.read_text()
        except UnicodeDecodeError:
            continue
        for i, line in enumerate(text.splitlines(), 1):
            if "privacy-ok" in line:
                continue  # a deliberate fixture or pattern, marked on its own line
            hits = []
            if "/Users/" in line or "/home/" in line:  # privacy-ok
                hits.append("a local home path")
            if EMAIL_RE.search(line):
                hits.append("an email address")
            hits += [f"private term '{t}'" for t, r in zip(terms, term_res) if r.search(line)]
            for h in hits:
                out.append(Problem(rel(skill, path), i, "PRIVATE", f"contains {h}"))
    return out


def check_upgrade(skill, history=None, compare=None, **_):
    """An upgrade replaces workshop/ only: any jig change against `compare` is an error."""
    if compare is None:
        return []
    compare = Path(compare)
    def snapshot(root):
        jigs = Path(root) / "jigs"
        return {str(p.relative_to(jigs)): p.read_bytes() for p in jigs.rglob("*")
                if p.is_file() and p.name != "BUILT-ON"}
    before, after = snapshot(compare), snapshot(skill)
    out = []
    for name in sorted(set(before) | set(after)):
        if before.get(name) != after.get(name):
            what = "added" if name not in before else "removed" if name not in after else "changed"
            out.append(Problem(f"jigs/{name}", 0, "UPGRADE_TOUCHED_JIGS", f"{what} during an upgrade"))
    return out


def check_malformed(skill, history=None, **_):
    """IDs written off-format slip past every other check, so any ID-looking line must be canonical."""
    out = []
    for path in jig_files(skill):
        for i, line in enumerate(path.read_text().splitlines(), 1):
            if BRACKET_ID_RE.search(line) and not JIG_RE.match(line):
                out.append(Problem(rel(skill, path), i, "MALFORMED", "jig ID not at the start of its line"))
    if history is not None and (Path(history) / "ledger.md").exists():
        for i, line in enumerate((Path(history) / "ledger.md").read_text().splitlines(), 1):
            if not ROW_CANDIDATE_RE.match(line):
                continue
            m = CANON_LEDGER_RE.match(line.strip())
            if not m:
                out.append(Problem("ledger.md", i, "MALFORMED", "row is not 'ID · outcome · source · date · reason'"))
            elif m.group(2) not in OUTCOMES:
                out.append(Problem("ledger.md", i, "MALFORMED", f"unknown outcome '{m.group(2)}'"))
    return out


def scan_privacy(root: Path, private_terms: Path | None = None) -> list[Problem]:
    """Repo-wide personal-data scan, skipping .git."""
    return check_personal_data(Path(root), private_terms=private_terms, _skip={".git"})


def load_patterns(skill: Path) -> list:
    """Regexes for every jig path the router or a verb file names (with <placeholders> and *)."""
    pats = []
    for path in [skill / "SKILL.md"] + sorted((skill / "workshop" / "verbs").glob("*.md")):
        if not path.exists():
            continue
        for ref in PATH_IN_TICKS.findall(path.read_text()):
            if not ref.startswith("jigs/"):
                continue
            rx = re.escape(ref.rstrip("/.,"))
            rx = re.sub(r"\\<[^>]*\\>|<[^>]*>", "[a-z0-9-]+", rx).replace(r"\*", "[^/]+")
            pats.append(re.compile("^" + rx + "$"))
    return pats


def check_reach(skill, history=None, **_):
    """Every jig file must lie on some load path, or no verb will ever read it."""
    pats = load_patterns(skill)
    out = []
    for path in jig_files(skill):
        r = rel(skill, path)
        if layer_of(skill, path) == "":
            continue  # files directly under jigs/ (none expected) are not routed
        if not any(p.match(r) for p in pats):
            out.append(Problem(r, 0, "REACH", "no verb or router path loads this file"))
    return out


def check_probes(skill, history=None, **_):
    """Each evidence probe names a jig that exists, a valid want and scope, and a regex that compiles."""
    path = skill / "jigs" / "probes.tsv"
    if not path.exists():
        return []
    ids = {jid for f in jig_files(skill) for jid, _l, _ls in jig_blocks(f)}
    out = []
    for n, row in enumerate(path.read_text().splitlines()[1:], 2):
        if not row.strip():
            continue
        c = (row.split("\t") + [""] * 6)[:6]
        why = []
        if c[1] not in ids:
            why.append(f"no jig [{c[1]}]")
        if c[2] not in ("present", "absent"):
            why.append(f"want '{c[2]}' is not present/absent")
        if c[5].strip() not in ("", "source", "text"):
            why.append(f"scope '{c[5]}' is not source/text")
        try:
            re.compile(c[3])
        except re.error as e:
            why.append(f"pattern doesn't compile ({e})")
        if why:
            out.append(Problem(rel(skill, path), n, "PROBE", f"{c[0]}: " + "; ".join(why)))
    return out


CHECKS = [check_malformed, check_reach, check_template, check_unique_ids, check_one_level_refs, check_verb_paths_exist,
          check_size_cap, check_absolutes, check_description_length, check_built_on,
          check_orphans, check_personal_data, check_upgrade, check_probes]


def check_all(skill: Path, history: Path | None = None, private_terms: Path | None = None,
              compare: Path | None = None) -> list[Problem]:
    skill = Path(skill)
    out = []
    for check in CHECKS:
        out += check(skill, history=history, private_terms=private_terms, compare=compare)
    return out


def exit_code(problems: list[Problem]) -> int:
    return 1 if any(p.rule not in WARN_RULES for p in problems) else 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("skill_dir", type=Path)
    ap.add_argument("--history", type=Path, help="history folder with ledger.md (e.g. ~/.considered/history): enables the orphan check")
    ap.add_argument("--private-terms", type=Path)
    ap.add_argument("--compare", type=Path, help="skill dir before an upgrade: fail if jigs changed")
    ap.add_argument("--repo", type=Path, help="also scan this whole repo for personal data")
    args = ap.parse_args(argv)
    problems = check_all(args.skill_dir, history=args.history, private_terms=args.private_terms,
                         compare=args.compare)
    if args.repo:
        problems += [p._replace(path=f"(repo) {p.path}") for p in scan_privacy(args.repo, args.private_terms)]
    for p in problems:
        level = "WARN " if p.rule in WARN_RULES else ""
        print(f"{p.path}:{p.line}: {level}{p.rule} {p.message}")
    return exit_code(problems)


if __name__ == "__main__":
    sys.exit(main())
