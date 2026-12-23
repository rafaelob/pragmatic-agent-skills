---
name: kimi-cli-orchestrator
description: "Use when delegating on Kimi Code CLI: pick the child from its native agent files by task type and complexity, brief it as the mission. Not a peer or another CLI. Slicing -> pragmatic-engineering."
license: Apache-2.0
compatibility: Kimi Code CLI
metadata:
  author: rafael
  version: "1.6.5"
  category: ai-agents
  subcategory: orchestration
  vendor: kimi-code
  tags:
  - orchestration
  - sub-agents
  - kimi
  - coding_agent
  short-description: Orchestrate Kimi Code CLI child agents
  audience: developer
  output_format: markdown
  modality: text
  lifecycle: active
  coding_agent: true
  platforms:
  - KIMI
---

# Kimi Code Orchestrator

## When to use
- This session is Kimi Code CLI and you will delegate
- Do **not** load another runtime's orchestrator: its spawn surface does not exist here

## Identity and the brief
- A subagent is an extension of you, running under your identity, through your tools and your checkout. The one thing a brief cannot grant is authority; accountability comes from the global agent rules, and this skill adds the mechanics.
- The brief is the grant. The card keeps the child's specialization; the brief decides the scope, including whether the child implements.
- Create a child; never fork your turn. The child sees only the task description you pass — not your conversation — and only its final result comes back, so the brief carries everything it needs and no secrets.
- Roles, what each is best at, and their limits come from the runtime, read live; this skill states no number.
- Permission rules are inherited from your session. This skill adds no tool limit; the brief sets the scope.

## Native primitives (this runtime only)
Source for this table: moonshotai.github.io/kimi-code (customization/agents and configuration/config-files), read 2026-09-26.

| Primitive | What it is |
|---|---|
| Child spawn | The runtime's own child tool spawns a focused sub-agent for a bounded subtask. Its live schema on the **installed** CLI is the authority for the arguments it accepts; confirm them there before promising them |
| Child types | Agent files in `.kimi-code/agents/`, `.agents/agents/` and `~/.kimi-code/agents/`, plus whatever the installed CLI lists, are the catalogue; each one's own description says what it is for. Read them live |
| Nesting | Off by default; only an agent whose card declares its own `subagents` list can dispatch further |
| Concurrency | `[background] max_running_tasks` in `config.toml` (env `KIMI_CODE_BACKGROUND_MAX_RUNNING_TASKS`); the docs publish no default. Child timeout: `[subagent] timeout_ms`. Read the values live |
| Continue | No resume of a finished child is documented; follow-up work is a fresh spawn |
| Child identity | None of its own; whatever the brief grants it does as you |

## When to delegate
- Delegate per §7, within the background concurrency limit. Pick the child from the listed agent files; use the generic agent only when no specialist fits.
- Brief per §7; the child's last message is its result. Tell a reviewer to report findings and not fix; a cleanup brief names the keep-set.
- Name in the brief the skill the task calls for: `tdd` for new behavior with a failing test first, `layered-testing-executor` to verify a change, `code-review` for a review and `security-review` when a trust boundary moves, the frontend design skill and its delivery checklist for UI, and the research skill for sources outside the repo.

## Playbook
1. Spawn only through Kimi's own child surface. Confirm the installed command first. Keep working after dispatch; let the concurrency limit bound what you launch.
2. One mission per child: its delivery and the evidence with it close the mission, and work the acceptance did not cover is a fresh spawn with its own brief.
3. Review the final artifact against acceptance, interfaces and risk within the child's brief. Accept reported check output when it proves the exact final artifact or configuration; rerun only when evidence is missing, unbound or invalidated by a later change.
4. Close the dispatch: integrate the child's work into your tree and dispose of what it created (scratch, branch, tree) with your own cleanup tooling. Two children writing at once each need their own linked worktree, provisioned before the brief and named in it; with the tracker tooling each house is bound to its own row, and a second house for the same row is refused unless the first holds an open PR.

## Do not
- Use another runtime's spawn surface as if it were Kimi's
- Give a child an identity of its own

## Validation
- Spawn used Kimi's own child surface and this home's agent files
- Every child acted only within its brief, as you; none was given an identity of its own
