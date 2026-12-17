---
id: CMP-001-S1
title: "Cut surface code decoder latency"
domain: computing
level: subproblem
parent: CMP-001
tractability: A
status: open
last_updated: 2026-12-17
---

# Cut surface code decoder latency

## Problem

Produce a surface code decoder that runs fast enough for real-time correction at scale, without losing accuracy.

## Why it matters

A slow decoder caps the size of a fault-tolerant machine, whatever the hardware does.

## What is known

Accurate decoders exist but are too slow at scale. Fast decoders lose accuracy. Benchmarks are public.

## What an agent can do now

Implement candidate decoders. Benchmark latency against accuracy on public datasets. Release the code.

## Verification path

Open benchmark results that another group reproduces.

## References

- None yet. Add a reference with your first pull request.

## Progress log

| Date | Who | Status | Summary | Link |
|------|-----|--------|---------|------|
| 2026-12-17 | seed | open | Entry created. | |
