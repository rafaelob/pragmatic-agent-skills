---
name: test-audit
description: "Use when a test's value is in doubt or to audit and prune low-value, implementation-coupled or duplicate tests already in the suite. New test -> tdd. Layer choice -> layered-testing-executor."
license: Apache-2.0
metadata:
  author: rafael
  version: "1.5.1"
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

This skill owns the pruning of tests that already exist: hunt the ones that restate the code, duplicate stronger proof, couple to implementation, or keep test-only production seams alive. Writing a new test, with its gate and bug-regression rule, belongs to `tdd`. Optimize for confidence per line maintained, never for a deletion count.

## Junk patterns

An audit hunts existing tests that match one; `tdd`'s gate refuses a new test that matches one, and reads this list as the single authority.

- assert nothing independent: probes with no assertion, written to touch lines; a value compared with itself or a copier that mirrors its own input; expected values produced by the code under test; tests about tests, or written only to raise a count or a coverage number;
- restate the source: fixtures, inventories, manifests or export lists copied from it; greps over source, imports or literal strings in place of running the behavior; assertions about prose, docs, metadata or trivial mechanics (a getter, a default, an enum value); capability tests that restate declared flags without exercising the delivery the flag promises;
- duplicate proof: private-predicate or call-shape tests already covered at the real boundary; the same contract invoked twice; per-adapter replays of a shared helper's tests;
- keep a test-only seam alive: tests that exist only to keep a test-only export, global or wrapper alive, and production code whose only callers are tests;
- fake the owner: mocks that implement the behavior being asserted, or one identical mock standing in for different APIs; fixtures that supply the ordering, receipt or callback the owner should produce; persistence asserted against a store the path never writes;
- pass for the wrong reason: negative controls that pass for an unrelated reason, such as a denial from a different guard or a rejection the path never reaches; gates that report PASS having examined nothing (empty input, zero tests collected, zero items scanned) or that turn a skip or a timeout into green; names or setups that promise more than the input exercises.

## Value bar

A test pays for its upkeep by protecting behavior, a credible regression or an independent contract. In an audit, a test that must change for a behavior-preserving reorganization is suspect, not automatically deletable; `tdd`'s gate still refuses new ones like it.

Before judging a candidate, read the repo's instruction files, then the whole test and its production owner: entry point, callers, callees, sibling implementations, and overlapping tests; read its history only when the deletion is still ambiguous. When the test claims behavior of a dependency, read the dependency's source or types.

## Retention bar

Keep a test that independently enforces a public API, protocol, config, migration, storage, security, platform, default, byte-exact output, cross-language, packaging, release or architecture contract. Also keep:

- call order, when order is observable behavior;
- a regression with a credible failure mode;
- a source inspection that is the cheapest independent guard: it fails when the contract changes (the user-facing key, byte or path) and survives an identifier-only refactor;
- a retained test that fails on the baseline. Treat it as a possible product bug: reproduce it and repair the owner, never delete it;
- a test that disables a primary proof and forces its fallback: without one, the fallback never runs and may be dead.

Static or slow is not a deletion reason. A test that resembles the implementation may be the independent contract; prove otherwise before removing it.

## Procedure

Read-only first, with evidence reported before any edit; a few high-confidence candidates beat a large speculative inventory. Hunt the junk patterns across the surface. Before deleting a candidate, state three things; a missing one means it is not ready:

- the coverage lost: the test's name and location, and the failure it can actually detect;
- the proof that survives: the stronger owner-boundary test, or why none is needed;
- the focused command that validates the deletion.

Then prune in one coherent owner-boundary batch. Delete test-only exports, globals, wrappers and dead production paths instead of keeping aliases; move a retained regression to its canonical owner; fold repeated package or dependency assertions into one generic contract; prefer net-negative production LOC. Never add a replacement test that restates the same implementation, and never delete uncertain candidates to raise a count. Do not edit while a test run is in flight in the same checkout. Run the smallest owner tests and their siblings with the repo's own runner; if you removed a source grep or manifest check, also run the script or dry-run that owns the real contract. Report what was removed with the three facts per deletion and the checks run with their exit status; a check that could not run, or examined nothing, is **UNVERIFIED**.
