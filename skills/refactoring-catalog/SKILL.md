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
  version: "1.4.2"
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

Change in place: update every caller and delete the old name, leaving no shim, alias or `_v2` copy without a present consumer. Edit a source, never its generated output. Prove the move with the project's own test command on the touched path (the delta, not the whole suite unless the user asks), and run the formatter and linter on the touched files. A check that could not run, or examined nothing, leaves the move **UNVERIFIED**; say so in the report.

Prefer extract, rename, move or simplify over introducing a new engine or framework. Read `references/REFACTORING_MOVES_REFERENCE.md` for the concrete moves (preconditions, mechanics, verification) once the pain is named. Use an existing codemod where appropriate -- read `references/AUTOMATED_REFACTORING_TOOLS.md` for the tool catalog by language before hand-writing an AST transform -- inspect its scope and preserve unrelated WIP. Short green-to-green moves are compatible with a coherent final commit; do not create a PR per micro-edit unless the workflow requires it.

## Test stability through change
Behavioral tests should continue to pass when only implementation changes. Remove coupling to private method names or call order unless the order itself is contractual. Do not add tests for renamed helpers just to replace deleted brittle ones. Retire a test only after its protection is preserved elsewhere, its behavior was removed or its assertion was shown not to protect a relevant requirement.

Rerun affected checks after the structural move and applicable final gates at integration.
For the interface decision that precedes the move, use `codebase-design`; for choosing which checks must stay green while it happens, use `layered-testing-executor`.
