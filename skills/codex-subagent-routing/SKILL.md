---
name: codex-subagent-routing
description: "Use when you delegate a task in Codex CLI, choose a role, spawn parallel subagents, resume a finished child or reconcile changes. For example, 'Qual agente uso para delegar a subagentes em paralelo?'"
license: Apache-2.0
compatibility: Codex CLI with [features.multi_agent] and <home>/agents/*.toml
metadata:
  author: rafael
  version: "3.8.6"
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

Peers and other CLIs are out of scope. For task boundaries see `pragmatic-engineering`.

Keep sequential work and shared small edits inline. Delegate for disjoint parallel work, isolated context or required independence. Choose the best cost-benefit from live cards by failure cost and open decisions. If a role is missing, use the nearest one that has the tools and say so; if none fits, do eligible work inline and flag unmet requirements.

## Choose the type by cost and benefit

You choose a subagent type, never a model or an effort: each card carries its own, so pass none at spawn, and its live description says what it is for.
- Ladder, from the cheapest card: `light-worker` → `junior` → `pleno` → `senior` → `advisor-opus`, the last rung. Start at the cheapest role whose description fits the open decisions and the failure cost. A role too weak pays twice, so fit beats price.
- Escalate one rung only after a failure you name in the next brief.
- Side cards by task: `explorer` to locate code or facts, `crawler` and `frontend` by their descriptions, `critical-reviewer` only for irreversible or silent material risk.

## The brief is the mission

The child starts without your conversation. Whether AGENTS.md reaches it is UNVERIFIED. Follow the project's delegation rules. State the goal, scope, constraints, acceptance check and expected delivery. Restate every binding rule, security limit and cleanup keep-set. Put no secrets in the brief. Tell reviewers to report findings and not fix.

Readers can share your checkout. Give each concurrent writer a separate linked worktree and include its path in the brief. Where supported, use distinct names on the same work item even before a pull request opens. Follow the project's protocol for sequential worktrees.

## Dispatch

Continue independent work. On timeout inspect status and the artifact. Never wake a child for status or acknowledgement.

Use `send_message` to redirect a running child. It does not start a new turn. Use `followup_task` to wake an idle child only to finish the same delivery. For new work start fresh to avoid replaying a finished child's history.

## Verification before promoting any claim

Check the actual artifact against the brief and reconcile shared interfaces before integration. Reuse evidence tied to the delivered code, inputs and environment. A SHA bump from unrelated work does not invalidate evidence. Contract, dependency or environment changes do. Recheck gaps and invalidated results, honoring exact-revision gates. A required check that was skipped, unavailable or mocked remains a BLOCKER. So does a missing independent reviewer when required.

After integration, the parent removes its own scratch files and uses the project's tools to confirm release of each dedicated worktree for cleanup or reuse. Preserve unmerged work and other writers' files. See `worktree-lifecycle` if a tree stays behind.
