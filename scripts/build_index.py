#!/usr/bin/env python3
"""Rebuild index.json from the problem files.

Usage: python3 scripts/build_index.py
Agents should read index.json first. It is smaller than the tree.
"""

import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from validate import parse_front_matter  # noqa: E402

PROBLEMS_DIR = os.path.join(ROOT, "problems")
INDEX_PATH = os.path.join(ROOT, "index.json")


def main():
    errors = []
    entries = []

    for folder, _dirs, files in os.walk(PROBLEMS_DIR):
        for name in sorted(files):
            if not name.endswith(".md"):
                continue
            path = os.path.join(folder, name)
            rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
            with open(path, encoding="utf-8") as fh:
                data = parse_front_matter(fh.read(), rel, errors)
            if data is None:
                continue
            data["path"] = rel
            entries.append(data)

    if errors:
        print("cannot build index, fix these first:")
        for e in errors:
            print(" -", e)
        return 1

    entries.sort(key=lambda d: d.get("id", ""))

    counts = {}
    for e in entries:
        counts[e.get("status", "unknown")] = (
            counts.get(e.get("status", "unknown"), 0) + 1
        )

    # No build date here on purpose. The file must stay deterministic so
    # that continuous integration can check that it is current.
    index = {
        "count": len(entries),
        "by_status": dict(sorted(counts.items())),
        "problems": entries,
    }

    with open(INDEX_PATH, "w", encoding="utf-8") as fh:
        json.dump(index, fh, indent=2, ensure_ascii=False)
        fh.write("\n")

    print(f"wrote index.json with {len(entries)} entries")
    return 0


if __name__ == "__main__":
    sys.exit(main())
