---
name: pragmatic-engineering
description: "Use when a trade-off needs a call (simplest thing, reversibility, tracer bullet, estimate, \"over-engineered?\") or a mission needs slicing. Removal -> kill-slop. Interfaces -> codebase-design."
license: Apache-2.0
metadata:
  author: coding-agent
  version: "1.2.2"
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
If uncertainty changes the decision, use the cheapest observation that settles it. Use a tracer bullet for a path you will keep or a prototype for a disposable question. See [Ambitious missions](references/ambitious-missions.md) for larger improvements.

## Slice a larger mission, and locate before changing

Split only where a consumer can verify a distinct result. Never shrink the requested outcome to fit the session. Keep it in the existing tracker and report partial delivery accurately. See [Slicing](references/slicing.md).

Before changing unfamiliar code, find the owner, its caller, the contract and the nearest test, and follow only that path. See [Locate the owner](references/locate-the-owner.md).

## Principle to behaviour

| Idea | What you do |
|---|---|
| Easy to change (ETC) | Between two designs, pick the one whose likely next change touches fewer places. Without a clear winner take the simpler one; do not design for a guessed future. |
| Orthogonality | Keep a change local: editing one component should not force edits in unrelated ones. Prefer small interfaces and passed-in data over globals and chained calls. Interface design -> `codebase-design`. |
| No final decisions | Hide a genuinely volatile choice (vendor, store, format) behind one seam. Do not build a plugin system for a decision nobody will revisit. |
| Tracer bullet | A thin end-to-end path through the real layers that you keep and widen. It is production code, so it gets the production checks. |
| Prototype | A throwaway that answers ONE named question. Record the answer, then delete or harden it; it never becomes the product by drift. |
| Good-enough software | Treat quality as a requirement agreed with the user, not endless polish. Deliver what the outcome needs, state known limits, never ship behaviour you know is wrong. |
| Refactor early and often | Restructure in small behaviour-preserving steps with tests green, apart from feature changes. Real duplication and unclear intent earn it; taste alone does not. |
| Estimates | When asked, give a range with assumptions and revise it as evidence changes. Time performance claims. |

## Naming and language

Write new and touched code in English using local conventions. User copy follows product locale. Do not bulk-rename untouched code. Comment only on non-obvious constraints.

## Red flags

Reuse existing mechanisms. Keep an abstraction only if it isolates real variation, enables a needed test or removes duplicate knowledge. Cut speculative hooks, single-value flags, shims or versioned copies without consumers, unpromoted spikes and stale comments. Avoid drive-by refactors and changes without a runnable intermediate step. Simplicity never skips required tests or safety checks. Use `kill-slop` for proven extras.
