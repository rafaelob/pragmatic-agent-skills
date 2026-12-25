---
name: layered-testing-executor
description: "Use when a changed capability is ready to verify: tests to pick and run, seams to prove reachable, genuine zero vs unknown. Not first failing test -> tdd."
license: Apache-2.0
compatibility: Any AI coding agent. Requires git diff or change description; collect mode also requires a runnable test toolchain.
metadata:
  author: rafael
  version: "1.8.3"
  category: process-automation
  subcategory: sop-workflows
  vendor: universal
  tags:
  - process-automation
  - testing
  - layered
  - change-type
  - test-router
  - evidence
  - regression
  - unit
  - integration
  - e2e
  - agents-md
  - functional-first
  - skill_level:intermediate
  audience: developer
  output_format: markdown
  modality: text
  agents_md_sections:
  - '4'
  - '7'
  lifecycle: active
  coding_agent: true
---

# Select useful tests for this change

## Select the smallest adequate proof
Read the diff (staged, unstaged and generated), the acceptance and the declared runner. Group by changed behavior and trust boundary, not by file. Inspect the existing affected tests first, and add one only for a distinct uncovered failure, invariant or contract (pruning: `test-audit`).

- Local rule: unit or domain check. Local interaction: component test. Collaborator behavior: a real integration. Browser-dependent or cross-boundary outcome: a browser journey (`testing-e2e-playwright`). These are choices, not a ladder whose every rung must run.
- Copy-only UI edit: rendered text, overflow or accessible name. Configuration precedence: the effective value.
- Mocks isolate units and never prove a live database, queue, cache, auth or provider claim. An absent required real integration is NO_VERDICT, not a mocked substitute.
- A changed security boundary runs on the real path with the case it must stop; a passing happy path says nothing about it.

To write a failing test first, or for a behavior with no test yet, use `tdd`.

Use the project's runner, lock and environment, and preserve the exit status and the runner's summary.

## Prove the seam, and keep zero distinct from unknown
Trace the accepted entry point through the effect and any required readback. Count every boundary one real run proves, and check separately only what it misses. Code invoked solely in tests is not application wiring, and a health endpoint does not prove route registration. Read-only probes by stack: [seam probes](references/seam-probes.md).

A check ends in one of three states:

- **PASS**: a completed relevant check with the expected result observed; for a merge, at the exact head being merged.
- **FAIL**: it ran and the result is a failure.
- **NO_VERDICT**: everything else: zero collection, timeout, xfail, skip, a deselection that leaves no relevant test executed, an unreadable result, a dispatch-only exit, a head that has moved, a stopped machine, a CPU refusal, an exhausted budget, an unavailable checker. Report it as UNVERIFIED (<reason>), with the claim it leaves open and the read-only check that would settle it; never describe the check as passed.

A fallback of zero, an empty list or a success badge must not erase a failure. The cheapest proof is the counterexample: the same empty payload after a completed run and after a failed run must produce different consumer behaviour.

## Escalate or finish
Investigate a failure at the smallest responsible seam instead of adding a heavier suite. Widen only for an uncovered contract, a cross-cutting effect, a concurrency or data risk, a known escape or an explicit gate. An unrelated blocked check does not stop independent work, but still blocks the claim that depends on it.

Record command, rc, revision, verdict and gaps once in the existing work record. For ambiguous cases and evidence reuse, see [selection examples](references/test-selection.md).
