---
name: claude-code-orchestrator
description: "Use when delegating on Claude Code: select a subagent role, brief the task, and start, stop, resume or reconcile a child. Not for peer sessions or other CLIs. Slicing -> pragmatic-engineering."
license: Apache-2.0
compatibility: Claude Code CLI with subagents
metadata:
  author: rafael
  version: "2.14.3"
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

- A child is an extension of you, running under your identity in your checkout. The brief is the grant for scope, including whether it edits; the one thing it cannot grant is authority.
- Create a child, never fork your turn: it starts fresh, without your conversation.
- Stay inline unless disjoint parallel work, noisy output or an independent review justifies a child, regardless of file count. Size the work to `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` and `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`. Background children have fewer tools.

## Pick the card
Roles, tiers, tools and limits come from the runtime, read live. Name a specialized `subagent_type`, never the catch-all, a model or an effort: each card carries its own. If a role is missing, use the nearest one that has the tools and say so.
- Ladder, from the cheapest card: `light-worker` → `junior` → `pleno` → `senior` → `advisor-opus` → `advisor-fable`. Start at the cheapest whose description fits the open decisions and the failure cost; a role too weak pays twice.
- Escalate one rung, only after a failure you name in the next brief. A main session already on the model behind `advisor-fable` never calls it.
- Side cards by task: `explorer` to locate code or facts, `crawler` and `frontend` by their descriptions, `critical-reviewer` only for irreversible or silent material risk.

## Brief it
- Goal, scope, owned files, constraints, acceptance, delivery, and the context the child cannot see. A review says "report findings, don't fix"; a cleanup names what to preserve. Long briefs and large outputs go in files.
- Each child gets its own files and its own scratch, with fresh script names. Forbid staging, commits, merges, stashes, restores and git removals.
- Readers share your checkout. Two children writing at once each need their own worktree, never yours and never the `Agent` tool's worktree isolation: provision it before the brief, the way the project's agent protocol says, and name it in the brief.
- For sensitive paths, large logs, locked tests or subprocesses, use [the child-brief checklist](references/child-brief-checklist.md).

## Run it
- Never write or predict a pending child's result.
- `SendMessage` resumes the same delivery, for a correction or missing evidence. New work gets a fresh `Agent` tool call.
- Stop a scope violation or a repeated failure and fix the cause before the next dispatch. A child's objection or BLOCKED is a claim to check against its evidence, not a veto.

## Verify before you promote a claim
- Read the actual diff, `git status` and `git diff --cached` against ownership and acceptance; you reconcile shared interfaces.
- A child's effective model comes from the runtime's request log, never from its self-report. A safeguard flag re-runs the child on a fallback model, and its report may then open with "⚠ This agent switched to <model>": judge it as that model's work (`/tasks` shows it). With no fallback, or `switchModelsOnFlag` false, the child ends with `Agent terminated early due to an API error`.
- When no permitted reviewer qualifies, hold the affected delivery and report the blocker.
- Remove only child-created scratch, through the repo's tooling. A branch or worktree a child created outside the tree you gave it is a defect: report it and clean it up the same way. Where the project's agent protocol gives each tree its own row (a work item), its verbs close the tree.
