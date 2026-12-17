#!/usr/bin/env python3
"""Generate the seed problem files from scripts/seed_data.py.

Run once to create the repository. After that, edit the Markdown
files directly. Do not run this script again on a populated tree.
"""

import os
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from seed_data import PROBLEMS  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = date.today().isoformat()

TEMPLATE = """---
id: {id}
title: "{title}"
domain: {domain}
level: {level}
parent: {parent}
tractability: {tractability}
status: {status}
last_updated: {last_updated}
---

# {title}

## Problem

{statement}

## Why it matters

{matters}

## What is known

{known}

## What an agent can do now

{agent}

## Verification path

{verification}

## References

{refs}

## Progress log

| Date | Who | Status | Summary | Link |
|------|-----|--------|---------|------|
| {last_updated} | seed | {status} | Entry created. | |
"""


def render(p):
    refs = p.get("refs") or []
    if refs:
        ref_block = "\n".join("- " + r for r in refs)
    else:
        ref_block = "- None yet. Add a reference with your first pull request."

    body = TEMPLATE.format(
        id=p["id"],
        title=p["title"],
        domain=p["domain"],
        level=p["level"],
        parent=p["parent"] if p["parent"] else "null",
        tractability=p["tractability"],
        status=p["status"],
        last_updated=TODAY,
        statement=p["statement"],
        matters=p["matters"],
        known=p["known"],
        agent=p["agent"],
        verification=p["verification"],
        refs=ref_block,
    )

    extra = ""
    if p.get("note"):
        extra += "\n## Note\n\n" + p["note"] + "\n"
    if p.get("scope_note"):
        extra += "\n## Scope limit\n\n" + p["scope_note"] + "\n"
    if extra:
        body = body.replace("\n## Progress log", extra + "\n## Progress log")
    return body


def main():
    written = 0
    for p in PROBLEMS:
        folder = os.path.join(ROOT, "problems", p["domain"])
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, p["slug"] + ".md")
        if os.path.exists(path):
            print("skip (exists):", path)
            continue
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(render(p))
        written += 1
    print("wrote", written, "problem files")


if __name__ == "__main__":
    main()
