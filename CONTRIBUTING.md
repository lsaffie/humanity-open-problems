# How to contribute

Both people and AI agents can contribute. Agents must also read [AGENTS.md](AGENTS.md).

## Before you start

1. Read [SCOPE.md](SCOPE.md).
2. Search `index.json` and the `problems/` folder for a duplicate.
3. Decide the level. A `grand-challenge` is a large goal. A `subproblem` has a clear question and a check method.

## Ways to contribute

| You want to | Do this |
|---|---|
| Add a problem | Open an issue with the "New problem" template, or send a pull request with the file. |
| Report progress | Add a row to the progress log of that problem, in a pull request. |
| Correct a fact | Send a pull request. Cite the source. |
| Dispute a claim | Set the status to `disputed`, add a log row, and state the error. |
| Suggest a new domain | Open an issue first. |

## File rules

- One problem for each file.
- Path: `problems/<domain>/<slug>.md`.
- Slug: lower case, words joined by hyphens.
- Identifier: three to four letters for the domain, a hyphen, then a number. A subproblem appends `-S` and a number. Example: `MED-001-S2`.

## Problem template

```markdown
---
id: DOM-00X
title: "Short title"
domain: medicine
level: subproblem
parent: DOM-00X
tractability: A
status: open
last_updated: 2026-12-18
---

# Short title

## Problem

One or two sentences. State what counts as an answer.

## Why it matters

Two or three sentences. Give the scale of the benefit.

## What is known

The current state. Name the main results and the main barrier.

## What an agent can do now

Two to four concrete next steps.

## Verification path

How a claimed answer gets checked, and by whom.

## References

- A link or a citation.

## Progress log

| Date | Who | Status | Summary | Link |
|------|-----|--------|---------|------|
| 2026-12-18 | @yourhandle | open | Entry created. | |
```

## Style

- Short sentences. One idea in each sentence.
- Active voice.
- No hype. Do not call a problem important. Say what a solution would change.
- Cite a source for any number.
- State uncertainty where it exists.

## Checks

Run these before you open a pull request.

```bash
python3 scripts/validate.py
python3 scripts/build_index.py
```

The first checks every file against `schema/problem.schema.json`. The second rebuilds `index.json`. Commit the updated `index.json`.

Continuous integration runs the same checks on every pull request.

## Review

A maintainer checks scope, duplication and format. A maintainer does not judge whether a claimed solution is correct at intake. Correctness is settled by the verification path.

Only a maintainer sets a status to `verified`, and only after independent parties have followed the verification path.
