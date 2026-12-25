---
name: legacy-code-change
description: "Use to change code that has no trusted tests (fix, feature or refactor): characterize, cut the smallest seam, red then green. Trusted tests, structure only -> refactoring-catalog."
license: Apache-2.0
metadata:
  author: coding-agent
  version: "1.3.2"
  category: code-quality
  subcategory: quality-validation
  vendor: universal
  lifecycle: active
  coding_agent: true
  audience: developer
  output_format: markdown
  modality: text
  tags:
  - legacy
  - characterization-testing
  - seam
  - sprout
  - wrap
  - golden-master
  - approval-testing
  - refactoring
  - safety-net
---

# Legacy Code Change

Legacy code is code without tests you trust. Pin the behavior first, then change it. With trusted tests in place, a structure-only change goes to `refactoring-catalog` and a behavior change to `tdd`; an unknown cause goes to `diagnosing-bugs` first.

1. **Characterize what it does today, quirks included.** Control the clock, randomness and ordering. At the real seam, run the code on representative inputs and record what it returns, then cover the reachable branches, boundaries and error paths of the behavior you will change and what it can reach, not the whole module. Name a deliberate quirk (`test_..._quirk_preserves_trailing_space`) instead of normalizing it. For wide output, use one golden-master snapshot. Do not fix unrelated bugs here.
2. **Cut a seam only when there is nowhere to observe from.** Take the smallest change that creates a testable boundary; it is structural, never semantic.
   - **Sprout** (default): write the new behavior as a new, tested function or class and call it from one line in the old code.
   - **Wrap:** rename the old method and give its name to a new one that calls it, when the new behavior must run before or after every call.
   - **Break a dependency**, only as much as the test needs: extract an interface, parameterize a constructor, extract-and-override in a test subclass, inject the clock.
3. **Add the new behavior** with `tdd` at that seam, then rerun the characterization tests. When a pinned behavior conflicts with the intended result, decide explicitly whether it is a bug or a contract; never rewrite the pin silently. If no correct seam exists, record that finding instead of a shallow test.
4. **Exercise the changed path against real collaborators** at least once: a boundary proven only with test doubles is unproven.
5. **Clean up.** Remove temporary harnesses, debugging, dead toggles and redundant characterization tests; keep those that pin undecided behavior. Structure-only moves go through `refactoring-catalog` and stay separable from behavior changes.

## Attribution

Practice vocabulary from Michael Feathers, *Working Effectively with Legacy Code* (2004): characterization tests, seams, sprout and wrap. Approval testing per Llewellyn Falco's approvals work.
