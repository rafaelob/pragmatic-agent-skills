---
name: tdd
description: "Use when writing a feature or bugfix with its tests and no failing test exists yet: red-green-refactor. Pruning tests -> test-audit."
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
  version: "1.8.2"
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

1. **Name the regression.** Which distinct failure does this case catch, at the real boundary, that no existing test does? No answer, no case. Extend the test or table that owns the behavior instead of adding a near-copy; refuse a case that matches `test-audit`'s junk patterns or needs an export, flag or hook only a test uses. Take the expected result from a requirement, a worked example or an independent oracle, never from the production calculation.
2. **See RED for the intended behavior.** A missing runtime, an unrelated import error or no tests collected is a setup problem, not useful RED. A bug's test fails on the pre-fix code, for the reason the bug exists, and passes after the fix; one regression at the owner boundary covers it. When the old failure cannot be reproduced, report that weaker evidence instead of claiming a RED nobody saw.
3. **Implement the simplest change that passes**, one behavior at a time. Fake only what lies outside the assertion: do not mock away the persistence, authorization or transport the test claims to prove. Write no unit test for a framework primitive or a private helper.
4. **Refactor while green**, with structural moves kept apart from changed behavior. Stop when the accepted behavior and the material risks are covered, not when every input has an example.
5. **Run the delta**: the touched test file or `-k` expression and the regression it affects; the whole suite only when the user asks. Report command and rc of the RED and the GREEN you saw.

A spike may explore before its tests; verify its production contract before merge.

Read only when unsure: [good and bad tests](references/tests.md), [useful examples](references/useful-test-examples.md), [when to mock](references/mocking.md), [refactor candidates](references/refactoring.md). For the layers and real integrations a finished change owes, use `layered-testing-executor`; for an unknown cause, `diagnosing-bugs`; for code with no trusted tests, `legacy-code-change`.
