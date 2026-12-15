---
name: codex-subagent-routing
description: "Use when delegating on Codex: select an eligible role, brief it as the mission (goal, scope, acceptance) and reconcile the delivery. Not peers or other CLIs. Slicing -> pragmatic-engineering."
license: Apache-2.0
compatibility: Codex CLI with [features.multi_agent] and <home>/agents/*.toml
metadata:
  author: rafael
  version: "3.8.2"
  category: ai-agents
  subcategory: orchestration
  vendor: openai-codex
  tags:
  - orchestration
  - sub-agents
  - codex
  - routing
  - spawn_agent
  - coding_agent
  short-description: Route Codex delegation to the right role and spawn it natively
  audience: developer
  output_format: markdown
  modality: text
  lifecycle: active
  coding_agent: true
  platforms:
  - CODEX
---

# Codex Subagent Routing

## Identity and the brief

- A child is an extension of you, running under your identity in your checkout. The brief is the grant for scope, including whether it edits. The one thing a brief cannot grant is authority.
- Create a child, never fork your turn. Roles, limits and the exact contract come from the runtime, read live (`spawn_agent`, the home's `agents/*.toml` and `config.toml`). Apply the installed spawn addendum. Keep depth at one. For other settings see [configuration](references/codex-agents-config.md).

## When to delegate

Keep sequential work and shared small edits inline. Delegate for disjoint parallel work, isolated context or required independence. Choose the best cost-benefit from live cards by failure cost and open decisions. Report a missing role, never map to the nearest name. If none fits, do eligible work inline and flag unmet requirements.

## Choose the type by cost and benefit

You choose a subagent type, never a model or an effort: each card carries its own, so pass none at spawn, and its live description says what it is for.
- Ladder, from the cheapest card: `light-worker` → `junior` → `pleno` → `senior` → `advisor-opus`, the last rung. Start at the cheapest role whose description fits the open decisions and the failure cost. A role too weak pays twice, so fit beats price.
- Escalate one rung only after a failure you name in the next brief; never skip a rung or escalate a failed tactic.
- Side cards by task: `explorer` to locate code or facts, `crawler` and `frontend` by their descriptions, `critical-reviewer` only for irreversible or silent material risk.

## The brief is the mission

The child starts without your conversation. Whether AGENTS.md reaches it is UNVERIFIED. Include the §7 brief (goal, scope, constraints, acceptance, delivery) and restate every binding rule, security limit and cleanup keep-set. Put no secrets in the brief. Tell reviewers to report findings and not fix. Children that only read share your checkout; two children writing at once each need their own separately provisioned worktree (the project's agent protocol says how): provision each before its brief and name it in it. When that provisioning goes through the tracker tooling, every house belongs to its own row, and a second house for the same row is refused unless the first holds an open PR.

## Dispatch

Continue independent work. On timeout inspect status and the artifact. Never wake a child for status or acknowledgement. Use `send_message` for a running child and `followup_task` only to finish the same delivery. For new work start fresh to avoid replaying a finished child's history.

## Verification before promoting any claim

Check the actual artifact against the brief and reconcile shared interfaces before integration. Reuse evidence tied to the delivered code, inputs and environment. A SHA bump from unrelated work does not invalidate evidence. Contract, dependency or environment changes do. Recheck gaps and invalidated results, honoring exact-revision gates. A required check that was skipped, unavailable or mocked remains a BLOCKER. So does a missing independent reviewer when required.
