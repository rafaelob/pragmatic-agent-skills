---
name: kimi-cli-orchestrator
description: "Use when delegating on Kimi Code CLI: pick the child from its native agent files by task type and complexity, brief it as the mission. Not a peer or another CLI. Slicing -> pragmatic-engineering."
license: Apache-2.0
compatibility: Kimi Code CLI
metadata:
  author: rafael
  version: "1.6.2"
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
- Look for parallelism at every plan and phase change: split independent investigations, implementations, tests and reviews into children with disjoint ownership when each gains speed, coverage or quality worth its brief and review, up to the concurrency limit only for work that is actually independent — never by routine, never as a quota. For simple tasks the main agent is cheaper: each child spends its own tokens, so N children cost roughly N× the tokens. Keep sequential or interactive work yourself.
- Pick the child the runtime lists by task type and complexity, at the best cost-benefit; a tier too weak pays twice. Where the listed agent files form a ladder, follow the §7 ladder rule. Use the generic agent only when no specialist fits.
- Name in the brief the skill the task calls for: `tdd` for new behavior with a failing test first, `layered-testing-executor` to verify a change, `code-review` for a review and `security-review` when a trust boundary moves, the frontend design skill and its delivery checklist for UI, the codebase-mapping skill to locate code, and the research skill for sources outside the repo.

## The brief is the mission
Brief per §7: the goal and why it matters, the scope, the checks, the acceptance with the check that proves it, and the delivery shape (its last message is the result). An independent reviewer is briefed to report findings and not fix.

## Playbook
1. Spawn only through Kimi's own child surface. Confirm the installed command first. Keep working after dispatch; let the concurrency limit bound what you launch.
2. One mission per child: its delivery and the evidence with it close the mission, and work the acceptance did not cover is a fresh spawn with its own brief.
3. Review the final artifact against acceptance, interfaces and risk within the child's brief. Accept reported check output when it proves the exact final artifact or configuration; rerun only when evidence is missing, unbound or invalidated by a later change. If the SHA, scope or pertinent environment changed, the proof is dead and must be rerun.
4. Close the dispatch: it ends when the child's work is IN your tree and nothing of the child's is left outside it. Integrate and clean in the same pass. The child ran under your identity, so its scratch, branch and tree are yours to dispose of, with the cleanup tooling you use for your own work (the repository's declared tooling, else plain git), and only what the child created; a branch or tree of a child outside a row of its own is a defect to report, not a tree to keep. Two children writing at once each need their own separately provisioned worktree (the project's agent protocol says how): provision each before its brief and name it in it. With that tooling each house is bound to its own row, and a second house for the same row is refused unless the first holds an open PR.

## Do not
- Use another runtime's spawn surface as if it were Kimi's
- Give a child an identity of its own

## Validation
- Spawn used Kimi's own child surface and this home's agent files
- Every child acted only within its brief, as you; none was given an identity of its own
