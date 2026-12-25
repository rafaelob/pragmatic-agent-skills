---
name: test-audit
description: "Use when a test's value is in doubt or to prune low-value, implementation-coupled or duplicate tests already in the suite. New test -> tdd."
license: Apache-2.0
metadata:
  author: rafael
  version: "1.5.2"
  category: code-quality
  subcategory: quality-validation
  vendor: universal
  lifecycle: active
  coding_agent: true
  audience: developer
  output_format: markdown
  modality: text
  freshness: 2026-12
  short-description: Audit and prune low-value tests with evidence
  tags:
  - testing
  - test-audit
  - test-pruning
  - change-detector
  - mocking
  - duplicate-tests
---

# A test is a cost until it earns its place

This skill prunes tests that already exist. For a new test, use `tdd`, whose gate reads the junk list below. Optimize for confidence per line maintained, never for a deletion count.

## Junk patterns

- **Assert nothing independent:** probes with no assertion; a value compared with itself or a copier that mirrors its input; expected values produced by the code under test; tests about tests, or written only to raise a count or a coverage number.
- **Restate the source:** fixtures, inventories, manifests or export lists copied from it; greps over source, imports or literal strings instead of running the behavior; assertions about prose, docs, metadata or a trivial getter, default or enum value; declared flags without the delivery they promise.
- **Duplicate proof:** private-predicate or call-shape tests already covered at the real boundary; the same contract invoked twice; per-adapter replays of a shared helper's tests.
- **Keep a test-only seam alive:** a test-only export, global or wrapper, and production code whose only callers are tests.
- **Fake the owner:** mocks that implement the behavior being asserted; one identical mock for different APIs; fixtures that supply the ordering, receipt or callback the owner should produce; persistence asserted against a store the path never writes.
- **Pass for the wrong reason:** a negative control that fails for an unrelated reason (a denial from a different guard, a rejection the path never reaches); a gate that reports PASS having examined nothing or turns a skip or a timeout into green; a name or setup that promises more than the input exercises.

## Keep

A test that independently enforces a public API, protocol, config, migration, storage, security, platform, default, byte-exact output, cross-language, packaging, release or architecture contract. Also:

- call order, when order is observable behavior;
- a regression with a credible failure mode;
- a source inspection that is the cheapest independent guard: it fails when the user-facing key, byte or path changes and survives an identifier-only refactor;
- a test that disables a primary proof and forces its fallback;
- a retained test that fails on the baseline: treat it as a possible product bug, reproduce it and repair the owner, never delete it.

Static or slow is no reason to delete. A test that must change for a behavior-preserving reorganization is suspect, not automatically deletable. One that resembles the implementation may be the independent contract: prove otherwise first.

## Procedure

1. **Read only.** For each candidate read the whole test, its production owner (entry point, callers, siblings) and the overlapping tests; the dependency's source or types when the test claims its behavior; the history only when still ambiguous. A few high-confidence candidates beat a large speculative list.
2. **State three things before you delete one**, or it is not ready: the coverage lost (name, location and the failure it can detect), the proof that survives (the stronger owner-boundary test, or why none is needed), and the focused command that validates the deletion.
3. **Prune in one batch per owner boundary.** Delete the test-only exports, wrappers and dead production paths with it, move a retained regression to its owner, fold repeated assertions into one contract. Never add a replacement that restates the same implementation, and never edit while a test run is in flight in the same checkout.
4. **Run** the smallest owner tests and their siblings; after removing a source grep or manifest check, also the script or dry run that owns the real contract. Report the three facts per deletion and the checks with their exit status; one that could not run, or examined nothing, is **UNVERIFIED**.
