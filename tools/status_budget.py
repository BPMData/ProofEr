"""Size check for the docs every session loads at start. Press Run in Thonny. Warnings only: never fails.

CLAUDE.md, AGENTS.md and STATUS.md load into every session, so their size is a cost on every turn and pushes the
first-question eval toward its budget (notes/architecture.md, tools/eval_new_piece.py). Over the soft limit, this
lists the biggest STATUS.md entries; run /compact-status to move their detail into the pieces' own STATUS files.
"""

import os
import re
from pathlib import Path

# SETTINGS
FILES = ["CLAUDE.md", "AGENTS.md", "STATUS.md"]
SOFT_LIMIT = 14000  # bytes, all three together (about 3,500 tokens)
SHOW_TOP = 8  # how many of the biggest STATUS.md entries to list

ROOT = Path(__file__).resolve().parents[1]


def status_entries(text):
    """Split STATUS.md into top-level bullets and numbered items, each with its continuation lines."""
    entries, current = [], None
    for line in text.splitlines():
        if re.match(r"^(- |\d+\. )", line):
            current = [line]
            entries.append(current)
        elif current is not None and line.startswith("  ") and line.strip():
            current.append(line)
        else:
            current = None
    return ["\n".join(e) for e in entries]


def main():
    sizes = {name: (ROOT / name).stat().st_size for name in FILES if (ROOT / name).is_file()}
    total = sum(sizes.values())
    for name, size in sizes.items():
        print(f"{name}: {size:,} bytes")
    print(f"Total: {total:,} of {SOFT_LIMIT:,} (soft limit)")
    if total <= SOFT_LIMIT:
        print("OK")
        return 0

    message = f"Always-loaded docs are {total:,} bytes, over the {SOFT_LIMIT:,} soft limit. Run /compact-status."
    # GitHub Actions shows this as a yellow annotation on the run; the job stays green.
    print(f"::warning::{message}" if os.environ.get("GITHUB_ACTIONS") else f"WARNING: {message}")
    entries = status_entries((ROOT / "STATUS.md").read_text(encoding="utf-8"))
    print(f"\nBiggest STATUS.md entries (candidates to move into proj/<name>/STATUS.md):")
    for entry in sorted(entries, key=len, reverse=True)[:SHOW_TOP]:
        first = entry.splitlines()[0]
        print(f"  {len(entry.encode('utf-8')):>5,} bytes  {first[:90]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
