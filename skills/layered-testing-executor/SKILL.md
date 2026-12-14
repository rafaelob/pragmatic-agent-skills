---
name: layered-testing-executor
description: "Use when a changed capability is ready to verify: tests to pick and run, seams to prove reachable, genuine zero vs unknown. Narrowest layer first. Not first failing test -> tdd."
license: Apache-2.0
compatibility: Any AI coding agent (Claude Code, Codex CLI, Cursor, Windsurf, Gemini CLI). Requires git
  diff or change description; collect mode also requires a runnable test toolchain.
metadata:
  author: rafael
  version: "1.7.8"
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

## Find the real contract
Read the diff, acceptance, declared runner and applicable verification policy. Include relevant staged, unstaged and generated changes. Group by changed behavior and trust boundary, not by a mandatory row for every file. A one-line config change can have broad impact; a large generated diff can have a narrow owner.

## Select the smallest adequate proof
First inspect existing affected tests. Add or extend a test only for a distinct uncovered failure, invariant or contract (writing the test → `tdd`; pruning existing ones → `test-audit`). Use unit/domain checks for local rules; component tests for local interaction; a real integration for the collaborator behavior at issue; browser journeys for browser-dependent or cross-boundary outcomes. These are choices, not a ladder whose every rung must run.

For copy-only UI edits, verify rendered text, overflow or accessible name as relevant. Check effective configuration when precedence changes. Mocks isolate units and never prove a live database, queue, cache, auth or provider claim. Exercise a changed security boundary on the real path with the case it must stop (a passing happy path says nothing about it). An absent required real integration is NO_VERDICT, not a mocked substitute.

## Execute precisely
Use the project's existing runner, lock and environment. Preserve exit status and runner summaries. A deliberately empty lint result may be valid; an empty test suite proves no behavior.

## Prove the seam, and keep zero distinct from unknown
Trace the accepted entry point through the effect and any required readback. Count every boundary one real run proves and check separately only what it misses. Remember that code invoked solely in tests is not evidence of application wiring. A health endpoint cannot establish route registration.

Then keep the outcome's meaning. A check ends in one of three states:

- **PASS** requires a completed relevant check and an observed expected result. For merge, require evidence at the exact head being merged.
- **FAIL**: it ran and the result is a failure.
- **NO_VERDICT**: everything else — zero collection, timeout, xfail, skip, a deselection that leaves no relevant test executed (an intentional `-k` that still runs the relevant tests is not one), an unreadable result, a dispatch-only exit, a collect on a head that has moved, a stopped machine, a CPU refusal, an absent required real integration, an exhausted budget, an unavailable checker. Print `NO_VERDICT <code> <reason> next=<status read>`, where the status read is the read-only command that settles it, and never describe the check as passed.

A fallback of zero, an empty list or a success badge must not erase a failure. The counterexample is the cheapest proof — the same empty payload after a completed run and after a failed run must produce different consumer behaviour.

## Escalate or finish
Investigate a failure at the smallest responsible seam instead of adding a heavier suite. Widen for an uncovered contract, cross-cutting effect, concurrency/data risk, known escape or explicit gate—not merely because a generic file category matched. Unrelated blocked checks need not stop independent safe work, but still prevent the completion claim that depends on them.

Record command, rc, revision, verdict and gaps once in the existing work record. Group identical skip causes. See [selection examples](references/test-selection.md) for ambiguous cases and evidence reuse. For browser journeys, use `testing-e2e-playwright`.

For costly concurrency risks, use an applicable local verifier or run a bounded check within scope rather than installing a global verifier. Record model/code correspondence, bounds and a failing real-code mutation. Sequential cases cannot prove interleavings. A budget limit or unavailable checker stays NO_VERDICT.
