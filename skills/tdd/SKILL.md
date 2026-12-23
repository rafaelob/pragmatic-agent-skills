---
name: tdd
description: "Use when about to write code and its tests for a feature or bugfix and no failing test exists yet: red-green-refactor. Pruning tests -> test-audit. Layers -> layered-testing-executor"
license: Apache-2.0
metadata:
  tags:
  - tdd
  - red-green-refactor
  - test-driven-development
  - behavioral-testing
  - mocking
  - tracer-bullet
  - pytest
  version: "1.8.1"
  author: coding-agent
  category: code-quality
  subcategory: quality-validation
  vendor: universal
  lifecycle: active
  coding_agent: true
  audience: developer
  output_format: markdown
  modality: text
  freshness: 2026-12
  upstream: https://github.com/mattpocock/skills
  upstream_mode: adapted
  upstream_baseline_commit: 3f599139104dfceabc7754eeb91319802f85e042
  upstream_baseline_date: 2026-10-24
  upstream_author: Matt Pocock
  upstream_path: skills/engineering/tdd/SKILL.md
  upstream_not_adopted:
    cursor-skill-tool: Upstream says `call the Skill tool with "codebase-design"`. This catalog is harness-neutral and already names `codebase-design` as a reference, not a Cursor tool call.
    em-dash-sweep: Repo-wide em-dash removal (3216582) is cosmetic here; house voice keeps em-dashes that separate a constraint from its reason.
---

# Test-driven development, not test-count development

## Before writing a test
Ask one question: which distinct regression does this case catch that the existing tests cannot? Name the observable behavior it protects at the real boundary (never through an export, flag or hook only a test needs) and the credible change that makes it fail. No answer, no case. Extend the existing test or table that owns that behavior instead of adding a near-copy. A case matching `test-audit`'s junk patterns fails unless it guards a contract on its own; one that breaks under a behavior-preserving refactor asserts implementation. Derive the expected result from a requirement, worked example, independent oracle or valid invariant, never by copying the production calculation. See [good and bad tests](references/tests.md) or [useful test examples](references/useful-test-examples.md) when unsure.

Observe RED for the intended behavior. A missing runtime, unrelated import error or no tests collected is a setup problem, not useful RED. For a known bug, demonstrate the regression with the smallest representative input where feasible: the test must fail on the pre-fix code, for the reason the bug exists, and pass after the fix. One that never failed proves the mock, not the fix. When the pre-fix failure cannot be reproduced (the old environment is gone, or the failure is nondeterministic), say so as a weaker-evidence limit instead of claiming a red that was never observed. One regression at the owner boundary covers the bug; do not replay it at every layer it crosses.

Take one behavior at a time: no batch of speculative tests before the first behavior is implemented. Implement the simplest change that satisfies the case and existing contracts. Test doubles are useful at the boundary outside the assertion's scope; do not mock away the persistence, authorization or transport behavior you claim to test. See [when to mock](references/mocking.md) when the boundary is unclear. Do not unit-test framework primitives or private helpers.

Refactor while green when a local change improves clarity or reduces current coupling. See [refactor candidates](references/refactoring.md) for concrete signals once tests are green. Keep structural moves distinguishable from changed behavior; no mandatory new architecture or reviewer for each rename.

A spike may explore before its tests; verify its production contract before merge. Stop when accepted behavior and material risks are covered, not when every imagined input has an example.

Run the delta (the new or touched test file or `-k` expression plus the regression it affects; the whole suite only when the user asks) and report the command and rc of the RED and the GREEN you observed.

Which layers and real integrations a finished change owes, and how a skipped or empty run is reported, belong to `layered-testing-executor`; an unknown failure cause goes to `diagnosing-bugs`; code with no trusted tests, to `legacy-code-change`.
