---
name: claude-code-orchestrator
description: "Use when delegating on Claude Code: select a subagent role, brief the task, and start, stop, resume or reconcile a child. Not for peer sessions or other CLIs. Slicing -> pragmatic-engineering."
license: Apache-2.0
compatibility: Claude Code CLI with subagents
metadata:
  author: rafael
  version: "2.13.2"
  category: ai-agents
  subcategory: orchestration
  vendor: claude-code
  tags:
  - orchestration
  - sub-agents
  - delegation
  - task-decomposition
  - parallel-work
  - review-gates
  - handoff
  - coordination
  short-description: Orchestrate Claude Code subagents
  audience: developer
  output_format: markdown
  modality: text
  lifecycle: active
  coding_agent: true
  platforms:
  - CLAUDE
---

# Claude Code Orchestrator

## Identity and the brief

- A child is an extension of you, running under your identity in your checkout. The brief is the grant for scope, including whether it edits. The one thing a brief cannot grant is authority.
- Create a child, never fork your turn. Roles, tiers, tools and limits come from the runtime, read live. Check `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` and `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` when sizing work. Background children have fewer tools. Report a missing role, never substitute the nearest neighbour. Do eligible work inline while preserving review independence.

## When to delegate

Stay inline unless disjoint parallel work, noisy output or §7 review independence justifies a child. Choose the best cost-benefit from the live listing by open decisions and failure cost, regardless of file count. Pass the specialized `subagent_type` to avoid the catch-all. Omit model and effort so the card sets the tier.

## Choose the type by cost and benefit

You choose a subagent type, never a model or an effort: each card carries its own, and its live description says what it is for.
- Ladder, from the cheapest card: `light-worker` → `junior` → `pleno` → `senior` → `advisor-opus` → `advisor-fable`. Start at the cheapest role whose description fits the open decisions and the failure cost. A role too weak pays twice, so fit beats price.
- Escalate one rung only after a failure you name in the next brief; never skip a rung or escalate a failed tactic. A main session already on the model behind `advisor-fable` never calls it.
- Side cards by task: `explorer` to locate code or facts, `crawler` and `frontend` by their descriptions, `critical-reviewer` only for irreversible or silent material risk.

## The brief is the mission

Start fresh, without the `Agent` tool's worktree isolation. Your conversation does not follow the child. Include missing context in the §7 brief (goal, scope, constraints, acceptance, delivery). For review say "report findings, don't fix". For cleanup name what to preserve. Use files for long or reused briefs and large outputs.

Give each child exclusive file ownership and separate scratch with fresh script names. Forbid staging, commits, merges, stashes, restores and git removals. Children that only read share your checkout; two children writing at once each need their own separately provisioned worktree, never yours (the project's agent protocol says how), so provision each before its brief and name it in it. For sensitive paths, large logs, locked tests or subprocesses, consult [the child-brief checklist](references/child-brief-checklist.md).

## Running and continuing

Continue independent work. Never write or predict a pending child's result. Resume the same delivery with `SendMessage` only for corrections or missing evidence. New work gets a fresh `Agent` tool call to avoid replaying history. Stop scope violations or repeated failures and resolve the cause before redispatch.

## Verification before promoting any claim

- Check the actual diff, `git status` and `git diff --cached` against ownership and acceptance. Reconcile shared interfaces yourself at handoff. Tie evidence to the delivered revision and configuration.
- When auditing routing or a suspected tier mismatch, verify a subagent's effective model from the runtime's request log, never from the model's self-report.
- If no permitted reviewer qualifies, hold the affected delivery and report the blocker. Two BLOCK rounds on one slice count as an author failure under §7. Interruptions do not count.
- Preserve evidence. Dispose only of child-created scratch through the repo's tooling. Report a child-created branch or worktree outside such a row as a defect and clean it up through that tooling; a row's house leaves through its own `done` or `release`. In that model every house belongs to its own row, and the tooling refuses a second house for the same row unless the first already holds an open PR.
