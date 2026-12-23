---
name: pragmatic-engineering
description: "Use when a trade-off needs a call (simplest thing, reversibility, tracer bullet, estimate, \"over-engineered?\") or a mission needs slicing. Removal -> kill-slop. Interfaces -> codebase-design."
license: Apache-2.0
metadata:
  author: coding-agent
  version: "1.3.1"
  category: domain-expertise
  subcategory: frameworks
  vendor: universal
  lifecycle: active
  coding_agent: true
  audience: developer
  output_format: markdown
  modality: text
  freshness: 2026-12
  short-description: Everyday engineering trade-offs, from Pragmatic Programmer ideas plus XP values
  tags:
  - pragmatic-programmer
  - extreme-programming
  - trade-offs
  - simplicity
  - dry
  - tracer-bullets
  - broken-windows
  - estimation
  - slicing
---

# Pragmatic engineering

## Decision procedure

Choose the smallest change that serves a current caller. Decide reversible details immediately. For a hard-to-reverse choice, narrow the change and establish recovery first.
If uncertainty changes the decision, use the cheapest observation that settles it. Use a tracer bullet for a path you will keep or a prototype for a disposable question. See [Ambitious missions](references/ambitious-missions.md) for larger improvements. When asked for an estimate, give a range with its assumptions and revise it as evidence changes.

## Slice a larger mission, and locate before changing

Split only where a consumer can verify a distinct result. Identify the first result a consumer can exercise and the dependencies that actually block it. Never shrink the requested outcome to fit the session. Keep it in the existing tracker and report partial delivery accurately. See [Slicing](references/slicing.md).

Before changing unfamiliar code, find the owner, its caller, the contract and the nearest test, and follow only that path. See [Locate the owner](references/locate-the-owner.md).

## Red flags

Reuse existing mechanisms. Keep an abstraction only if it isolates real variation, enables a needed test or removes duplicate knowledge. Cut speculative hooks, single-value flags, shims or versioned copies without consumers, unpromoted spikes and stale comments. Avoid changes without a runnable intermediate step. Simplicity never skips required tests or safety checks. Use `kill-slop` for proven extras.
