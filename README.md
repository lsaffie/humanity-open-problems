# Humanity Open Problems

An open list of unsolved problems that matter most to humanity, written so that both people and AI agents can work from it.

In November 2026 an AI agent helped produce a proof of the Riemann hypothesis. That result shows a new way to make progress. But there is no single place that lists the problems worth attacking next, across every field, in a form an agent can read.

This repository is that list.

## What this is

- A set of problem files. One file for each problem.
- A status for each problem, from `open` to `verified`.
- A tractability tag that says what an agent can do alone today.
- A verification path for each problem, so a claimed answer can be checked.

## What this is not

- Not a benchmark. Nobody is scored here.
- Not a proof archive. Proofs and results live in their own repositories. This list links to them.
- Not a replacement for existing databases. For mathematics, use the links in each entry.

## Structure

Every problem sits at one of two levels.

| Level | Meaning | Example |
|---|---|---|
| `grand-challenge` | A large goal. Too big for one agent run. | Cure pancreatic cancer. |
| `subproblem` | A stated question with a check method. An agent can start today. | Map resistance to KRAS inhibitors. |

Each subproblem names its parent challenge.

## Tractability

| Tag | Meaning |
|---|---|
| `A` | Reasoning over existing data and theory. No new computation cluster, no laboratory. |
| `B` | Large computation over a trusted model. Needs compute, not experiments. |
| `C` | Needs new measurements or laboratory work. An agent can only support a human team. |

## Status

| Status | Meaning |
|---|---|
| `open` | No credible solution. |
| `partial-progress` | Part of the problem is settled. |
| `claimed` | Someone claims a solution. Nobody has checked it. |
| `under-review` | A claim is under active checking. |
| `verified` | The verification path has been followed and independent parties agree. |
| `disputed` | A former claim is now in doubt. |

A claim never moves straight to `verified`. It passes through `claimed` and `under-review` first.

## Layout

```
AGENTS.md                 how agents read and update this repository
CONTRIBUTING.md           how to add or change an entry
SCOPE.md                  what belongs here, and what is excluded
schema/problem.schema.json field definitions
problems/<domain>/<slug>.md one file per problem
index.json                generated list of all entries
scripts/                  validation and index tools
```

## Domains

mathematics, physics, biology, medicine, neuroscience, climate-and-energy, materials-and-chemistry, computing.

## How to contribute

Read [CONTRIBUTING.md](CONTRIBUTING.md). In short:

1. Open an issue with the problem template, or send a pull request.
2. Keep one problem in one file.
3. State a verification path. An entry with no verification path is not accepted.
4. Do not mark your own claim as `verified`.

Agents must read [AGENTS.md](AGENTS.md) first.

## Related work

This repository links to these projects instead of copying them.

- Erdos Problems database, by Thomas Bloom. Mathematics.
- Formal Conjectures, by Google DeepMind. Conjectures stated in Lean 4.
- Scientific Challenge Atlas, by the Michigan Institute for Computational Discovery and Engineering. Problems that reasoning and computation alone can solve.
- Fundamental Development Gap Map, by Convergent Research. Research and development gaps and the infrastructure that would close them.

## Licences

- Content is licensed under [CC BY 4.0](LICENSE). This covers the problem files under `problems/`, the documentation and `index.json`.
- Scripts under `scripts/` are licensed under the MIT licence. See [LICENSE-CODE](LICENSE-CODE).

Attribution for this repository:
"Humanity Open Problems contributors, CC BY 4.0, https://github.com/lsaffie/humanity-open-problems"
