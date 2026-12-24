#!/usr/bin/env python3
"""Generate CREDITS.md from the framework's history.

    python3 scripts/credits.py <history-dir> > CREDITS.md

Credits every source whose ideas live in the framework now (latest ledger
outcome is live), with the disciplines it shaped. Reasons and rejections stay
private: they never reach the output.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

LEDGER_RE = re.compile(r"^\[?([a-z][a-z0-9]*)-(\d{2,})\]?\s*·\s*([a-z-]+)\s*·\s*([^·]+?)\s*·")
LIVE = {"add", "reframe", "replace", "distill", "promote-to-stance"}


def source_meta(history: Path, slug: str) -> tuple[str, str, str]:
    """(title, url, license) from the source report header; falls back to the slug."""
    report = history / "sources" / f"{slug}.md"
    title, url, lic = slug, "", ""
    if report.exists():
        text = report.read_text()
        m = re.search(r"^# Source:\s*(.+)$", text, re.M)
        title = m.group(1).strip() if m else slug
        m = re.search(r"URL:\s*(https?://[^\s·]+)", text)
        url = m.group(1) if m else ""
        m = re.search(r"License:\s*([^·\n]+)", text)
        lic = m.group(1).strip() if m else ""
    return title, url, lic


def works(history: Path, slug: str) -> list[str]:
    """Works listed under '## Works' in a source report ('- title · author · url'), rendered as linked titles only."""
    report = history / "sources" / f"{slug}.md"
    if not report.exists():
        return []
    m = re.search(r"^## Works\n(.*?)(?=^## |\Z)", report.read_text(), re.M | re.S)
    out = []
    for line in (m.group(1).splitlines() if m else []):
        parts = [x.strip() for x in line.lstrip("- ").split("·")]
        if len(parts) >= 2 and line.startswith("- "):
            title, author = parts[0], parts[1]
            url = parts[2] if len(parts) > 2 and parts[2].startswith("http") else ""
            out.append(f"  - [{title}]({url})" if url else f"  - {title}")  # link only: clipped bylines can be wrong
    return out


def render(history: Path) -> str:
    history = Path(history)
    latest, contributors = {}, {}
    for line in (history / "ledger.md").read_text().splitlines():
        m = LEDGER_RE.match(line.strip())
        if m:
            discipline, num, outcome, sources = m.groups()
            jid = f"{discipline}-{num}"
            latest[jid] = (discipline, outcome)
            if outcome in LIVE:  # every source that shaped a jig keeps its credit while the jig lives
                contributors.setdefault(jid, set()).update(s.strip() for s in sources.split("+"))
    shaped: dict[str, set] = {}
    for jid, (discipline, outcome) in latest.items():
        if outcome not in LIVE:
            continue
        for slug in contributors.get(jid, ()):
            if slug and slug != "own":
                shaped.setdefault(slug, set()).add(discipline)
    lines = ["# Credits", "",
             "Ideas in this framework came from these sources, rewritten in its own voice. Thank you.", ""]
    for slug in sorted(shaped, key=lambda s: source_meta(history, s)[0].lower()):
        title, url, lic = source_meta(history, slug)
        name = f"[{title}]({url})" if url else title
        extra = f" · {lic}" if lic else ""
        lines.append(f"- {name}{extra} · shaped: {', '.join(sorted(shaped[slug]))}")
        lines += works(history, slug)
    if not shaped:
        lines.append("- None yet.")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: credits.py <history-dir>")
    sys.stdout.write(render(Path(sys.argv[1])))
