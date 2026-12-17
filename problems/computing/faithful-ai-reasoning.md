---
id: CMP-002
title: "Verify that an AI system's reasoning is faithful"
domain: computing
level: grand-challenge
parent: null
tractability: A
status: open
last_updated: 2026-12-17
---

# Verify that an AI system's reasoning is faithful

## Problem

Produce a method that shows whether the stated reasoning of an AI system matches the computation that produced its answer.

## Why it matters

This repository depends on it. If agents report work they did not do, every status in the list becomes unreliable.

## What is known

Stated reasoning can diverge from the real computation. Interpretability methods recover some internal structure. No general faithfulness test exists.

## What an agent can do now

Build benchmarks where the true computation is known. Test proposed faithfulness measures against them. Report which measures fail and how.

## Verification path

A measure that holds on held-out models and that another group reproduces.

## References

- None yet. Add a reference with your first pull request.

## Progress log

| Date | Who | Status | Summary | Link |
|------|-----|--------|---------|------|
| 2026-12-17 | seed | open | Entry created. | |
