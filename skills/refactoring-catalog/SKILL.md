---
name: refactoring-catalog
description: "Use to restructure code without changing behavior (duplication, unclear intent, coupling) when trusted tests cover it: small moves, stay green. Behavior change -> tdd. Untested -> legacy-code-change."
license: Apache-2.0
metadata:
  tags:
  - code-quality
  - refactoring
  - code-smells
  - tech-debt
  - fowler-catalog
  - openrewrite
  - jscodeshift
  - rector
  - debt-quadrant
  - user_level:intermediate
  version: "1.5.0"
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
---

# Refactor only what improves the current change

Name the pain: duplicated knowledge, confusing intent, difficult change, excessive coupling or an untestable boundary. Similar code with independent domain meanings need not be unified. Do not refactor solely to meet an invented line limit, layer count or pattern preference.

This skill changes structure and never behavior; a behavior change, even a small one, is `tdd` work with its own failing test. Find adequate existing behavioral tests. Without reliable coverage of the affected contract, go to `legacy-code-change` (characterize, cut the smallest seam) and return here afterwards. Distinguish observed legacy behavior from a known defect; do not freeze a defect as a desired contract. Keep intentional behavior changes separately understandable.

Change in place: update every caller and delete the old name, leaving no shim, alias or `_v2` copy without a present consumer. Prove the move with the affected behavioral tests on the touched path.

Prefer extract, rename, move or simplify over introducing a new engine or framework. Read `references/REFACTORING_MOVES_REFERENCE.md` only for an unfamiliar transformation; a straightforward rename needs just the caller updates and the affected behavioral check. Use an existing codemod where appropriate -- read `references/AUTOMATED_REFACTORING_TOOLS.md` for the tool catalog by language before hand-writing an AST transform -- inspect its scope and preserve unrelated WIP. Short green-to-green moves are compatible with a coherent final commit; do not create a PR per micro-edit unless the workflow requires it.

## Test stability through change
Behavioral tests should keep passing when only implementation changes; a test that breaks on a pure move is coupled to private names or call order, so retire or rewrite it through `test-audit`.

For the interface decision that precedes the move, use `codebase-design`; for choosing which checks must stay green while it happens, use `layered-testing-executor`.
