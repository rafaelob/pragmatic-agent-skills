---
name: codebase-design
description: "Use when designing a module interface (deep modules, seams) or deciding if a shallow module is deleted, inlined or deepened. Removal -> kill-slop. Moves -> refactoring-catalog"
license: Apache-2.0
metadata:
  tags:
  - domain-expertise
  - codebase-design
  - deep-modules
  - ousterhout
  - module-design
  - seam
  - testability
  - interface-design
  version: "1.6.2"
  author: coding-agent
  category: domain-expertise
  subcategory: frameworks
  vendor: universal
  lifecycle: active
  coding_agent: true
  audience: developer
  output_format: markdown
  modality: text
  freshness: 2026-08
  upstream: https://github.com/mattpocock/skills
  upstream_mode: adapted
  upstream_baseline_commit: 7739eaed7f8f3915437a8def198a6d0d7206dbc7
  upstream_baseline_date: 2026-10-29
  upstream_author: Matt Pocock
  upstream_path: skills/engineering/codebase-design/SKILL.md
  adaptation_summary: 'House Design Workflow kept; glossary, design-it-twice,
    diagram, Relationships, TS examples, Checklist and Rejected Framings dropped.'
  upstream_not_adopted:
    em-dash-sweep: Cosmetic 3216582; house keeps existing punctuation.
    design-it-twice: Parallel sub-agent design comparison is ceremony here; design once and apply the deletion test.
---

# Codebase Design — Deep Modules

Design **deep modules**: a lot of behaviour behind a small interface, placed at a clean seam and testable through that interface. A shallow module has a large interface over a thin, mostly pass-through implementation.

## Principles

- **Depth belongs to the interface.** Fewer methods, simpler parameters, more complexity hidden inside. A deep module may be made of many small parts with **internal seams**; they are not part of the external one.
- **The deletion test.** Imagine the module gone. If the complexity vanishes, it was a pass-through. If it reappears across N callers, the module was earning its keep.
- **The interface is the test surface.** Callers and tests cross the same seam. A test that needs to reach _past_ the interface says the module has the wrong shape. Accept dependencies instead of creating them, and return results instead of changing shared state.
- **A seam needs a reason that exists today:** a second adapter (typically production and a test stand-in), **independent volatility** (the two sides change for different reasons), **an external contract** (a protocol, schema or published API), or **a security boundary** (trust, authorization or tenancy changes across it, and collapsing it would erase the place the check belongs). A second implementation that might appear someday is not one.

## Design a module or cluster

1. **Measure depth** with the deletion test: how much must a caller know, against how much behaviour it gets.
2. **Classify the dependencies** with the 4 categories in `references/deepening.md` (in-process, local-substitutable, remote-but-owned, true-external); they decide the testing approach. Read it too for deepening a cluster and for the replace-don't-layer testing strategy.
3. **Place the seam** and name its reason from the list above.
4. **Validate** that tests cross the same seam as callers.

## Check for shallow modules

Apply the deletion test to concrete candidates. A single caller, a single adapter or a thin wrapper is a lead, never proof: name what the boundary protects and where its complexity would land without it. A caller count from `rg` misses dynamic dispatch, registrations, configuration and external consumers. Say delete, inline, deepen or keep for each, with the reason; there is no size threshold. Change code only when asked, and delete through `kill-slop`'s proof rules. A repo-wide ranked report is its own piece of work.

## Attribution

Adapted from [mattpocock/skills](https://github.com/mattpocock/skills) (MIT). Original skill: `codebase-design`.
