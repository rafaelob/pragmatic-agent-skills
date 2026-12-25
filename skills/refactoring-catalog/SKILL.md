---
name: refactoring-catalog
description: "Use to restructure code without changing behavior (duplication, unclear intent, coupling) when trusted tests cover it. Behavior change -> tdd. Untested -> legacy-code-change."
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
  version: "1.5.1"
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

1. **Name the pain:** duplicated knowledge, confusing intent, a difficult change, excessive coupling or an untestable boundary. Similar code with independent domain meanings need not be unified, and an invented line limit, layer count or pattern preference is no reason.
2. **Check the net.** Find the behavioral tests that cover the affected contract. Without reliable ones, go to `legacy-code-change` and return here afterwards. A behavior change, even a small one, is `tdd` work with its own failing test.
3. **Move in short green-to-green steps.** Prefer extract, rename, move or simplify over a new engine or framework. Update every caller and delete the old name: no shim, alias or `_v2` copy without a present consumer. Use an existing codemod where it fits, inspect its scope and preserve unrelated work.
4. **Prove it** with the affected behavioral tests on the touched path. A test that breaks on a pure move is coupled to private names or call order: retire or rewrite it through `test-audit`.

Several green steps can be one coherent commit. Read `references/REFACTORING_MOVES_REFERENCE.md` only for an unfamiliar move, and `references/AUTOMATED_REFACTORING_TOOLS.md` (tools by language) before hand-writing an AST transform. For the interface decision that comes before the move, use `codebase-design`; for which checks must stay green, `layered-testing-executor`.
