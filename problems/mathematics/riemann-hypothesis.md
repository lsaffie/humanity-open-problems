---
id: MATH-001
title: "Riemann hypothesis"
domain: mathematics
level: grand-challenge
parent: null
tractability: A
status: under-review
last_updated: 2026-12-17
---

# Riemann hypothesis

## Problem

Every nontrivial zero of the Riemann zeta function has real part 1/2. The generalized form extends the claim to Dirichlet L-functions.

## Why it matters

Hundreds of results in number theory assume this hypothesis. A proof settles them. The distribution of prime numbers depends on it.

## What is known

In November 2026 Levent Alpoge announced a proof found with Claude, released as a Lean formalization that covers the generalized form. Machine checkers accept the formalization. Human review of the argument continues, so the community has not yet renamed it a theorem.

## What an agent can do now

Shorten the proof. Produce a human-readable exposition. Check the Lean statement against the standard statement. Find and report any gap.

## Verification path

Lean 4 build with mathlib, plus peer review of the informal argument.

## References

- https://github.com/google-deepmind/formal-conjectures
- https://arxiv.org/abs/2612.00887

## Note

This entry is the reference example for the repository. It shows a claim that machines check and humans still review.

## Progress log

| Date | Who | Status | Summary | Link |
|------|-----|--------|---------|------|
| 2026-12-17 | seed | under-review | Entry created. | |
