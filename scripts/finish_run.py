#!/usr/bin/env python3
"""Post-process one clean run: transcript, usage, and an INCOMPLETE marker if it didn't finish.

    python3 scripts/finish_run.py <out-dir>      (exit 1 when the run is incomplete)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path


def finish(out: Path) -> int:
    out = Path(out)
    for stale in ("transcript.md", "usage.txt"):
        (out / stale).unlink(missing_ok=True)
    try:
        run = json.loads((out / "run.json").read_text())
    except (OSError, ValueError):
        (out / "INCOMPLETE").write_text("no readable run.json\n")
        return 1
    (out / "transcript.md").write_text(str(run.get("result", "")) + "\n")
    u = run.get("usage") or {}
    line = "usage: in={} out={} cache_read={} cost_usd={}".format(
        u.get("input_tokens"), u.get("output_tokens"),
        u.get("cache_read_input_tokens"), run.get("total_cost_usd"))
    (out / "usage.txt").write_text(line + "\n")
    print(line)
    if run.get("is_error"):
        (out / "INCOMPLETE").write_text(str(run.get("api_error") or run.get("subtype") or "error") + "\n")
        return 1
    (out / "INCOMPLETE").unlink(missing_ok=True)
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: finish_run.py <out-dir>")
    sys.exit(finish(Path(sys.argv[1])))
