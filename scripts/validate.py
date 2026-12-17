#!/usr/bin/env python3
"""Check every problem file against the schema and the repository rules.

Usage: python3 scripts/validate.py
Exit code 0 means every file passed.

No third-party packages are needed. The YAML block uses a fixed
"key: value" shape, so a small parser is enough.
"""

import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROBLEMS_DIR = os.path.join(ROOT, "problems")
SCHEMA_PATH = os.path.join(ROOT, "schema", "problem.schema.json")

REQUIRED_SECTIONS = [
    "## Problem",
    "## Why it matters",
    "## What is known",
    "## What an agent can do now",
    "## Verification path",
    "## References",
    "## Progress log",
]


def load_schema():
    with open(SCHEMA_PATH, encoding="utf-8") as fh:
        return json.load(fh)


def parse_front_matter(text, path, errors):
    if not text.startswith("---\n"):
        errors.append(f"{path}: file must start with a YAML block")
        return None
    end = text.find("\n---\n", 4)
    if end == -1:
        errors.append(f"{path}: YAML block is not closed")
        return None
    block = text[4:end]
    data = {}
    for line in block.split("\n"):
        if not line.strip():
            continue
        if ":" not in line:
            errors.append(f"{path}: cannot read YAML line: {line}")
            continue
        key, _, value = line.partition(":")
        value = value.strip()
        if value.startswith('"') and value.endswith('"'):
            value = value[1:-1]
        if value == "null":
            value = None
        data[key.strip()] = value
    return data


def check_fields(data, schema, path, errors):
    props = schema["properties"]
    for field in schema["required"]:
        if field not in data or data[field] in (None, ""):
            errors.append(f"{path}: missing required field '{field}'")
    for field, value in data.items():
        if field not in props:
            errors.append(f"{path}: unknown field '{field}'")
            continue
        rule = props[field]
        if value is None:
            continue
        if "enum" in rule and value not in rule["enum"]:
            errors.append(
                f"{path}: field '{field}' value '{value}' is not allowed"
            )
        if "pattern" in rule and not re.match(rule["pattern"], str(value)):
            errors.append(
                f"{path}: field '{field}' value '{value}' has the wrong format"
            )
        if "maxLength" in rule and len(str(value)) > rule["maxLength"]:
            errors.append(f"{path}: field '{field}' is too long")
        if "minLength" in rule and len(str(value)) < rule["minLength"]:
            errors.append(f"{path}: field '{field}' is too short")


def main():
    schema = load_schema()
    errors = []
    seen_ids = {}
    entries = []

    if not os.path.isdir(PROBLEMS_DIR):
        print("no problems/ directory found")
        return 1

    for folder, _dirs, files in os.walk(PROBLEMS_DIR):
        for name in sorted(files):
            if not name.endswith(".md"):
                continue
            path = os.path.join(folder, name)
            rel = os.path.relpath(path, ROOT)
            with open(path, encoding="utf-8") as fh:
                text = fh.read()

            data = parse_front_matter(text, rel, errors)
            if data is None:
                continue
            check_fields(data, schema, rel, errors)

            pid = data.get("id")
            if pid:
                if pid in seen_ids:
                    errors.append(
                        f"{rel}: id '{pid}' already used by {seen_ids[pid]}"
                    )
                else:
                    seen_ids[pid] = rel

            folder_domain = os.path.basename(folder)
            if data.get("domain") and data["domain"] != folder_domain:
                errors.append(
                    f"{rel}: domain '{data['domain']}' does not match folder "
                    f"'{folder_domain}'"
                )

            if data.get("level") == "subproblem" and not data.get("parent"):
                errors.append(f"{rel}: a subproblem must name a parent")
            if data.get("level") == "grand-challenge" and data.get("parent"):
                errors.append(f"{rel}: a grand challenge must not have a parent")

            for section in REQUIRED_SECTIONS:
                if section not in text:
                    errors.append(f"{rel}: missing section '{section}'")

            if "## Verification path" in text:
                start = text.index("## Verification path")
                chunk = text[start:].split("##")[1]
                if len(chunk.strip()) < 40:
                    errors.append(f"{rel}: verification path is too short")

            entries.append((rel, data))

    for rel, data in entries:
        parent = data.get("parent")
        if parent and parent not in seen_ids:
            errors.append(f"{rel}: parent '{parent}' does not exist")

    if errors:
        print("FAILED")
        for e in errors:
            print(" -", e)
        print(f"\n{len(errors)} problem(s) found in {len(entries)} file(s)")
        return 1

    print(f"OK: {len(entries)} file(s) passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
