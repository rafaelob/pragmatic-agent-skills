---
name: grok-build-orchestrator
description: "Use when delegating on Grok Build via spawn_subagent: pick the child by task and complexity from the live schema, brief it. Not peers or other CLIs. Slicing -> pragmatic-engineering."
license: Apache-2.0
compatibility: Grok Build TUI with spawn_subagent
metadata:
  author: rafael
  version: "1.7.6"
  category: ai-agents
  subcategory: orchestration
  vendor: grok
  tags:
  - orchestration
  - sub-agents
  - grok
  - spawn_subagent
  - coding_agent
  short-description: Orchestrate Grok Build spawn_subagent children
  audience: developer
  output_format: markdown
  modality: text
  lifecycle: active
  coding_agent: true
  platforms:
  - GROK
---

# Grok Build Orchestrator

## When to use
- This session is Grok Build and you will spawn children
- User asks to orchestrate subagents on Grok
- Do **not** load another runtime's orchestrator: its spawn surface does not exist here

## Identity and the brief
- A subagent is an extension of you, running under your identity, through your tools and your checkout. The one thing a brief cannot grant is authority; accountability comes from the global agent rules, and this skill adds the mechanics.
- The brief is the grant. The card keeps the role's specialization; the brief decides the scope, including whether the child implements.
- Create a child; never fork your turn. The child gets the `prompt` you pass and no parent history — not your conversation — so the brief carries everything it needs and no secrets.
- Roles, what each is best at, and their limits come from the runtime, read live; this skill states no number.
- MCP servers are inherited from your session by default, but the read-only built-in roles cannot edit, so a brief that asks for changes goes to a role that can make them. This skill adds no tool limit; the brief sets the scope.

## Native primitives (this runtime only)
Source for this table: github.com/xai-org/grok-build docs, subagents and config reference, read 2026-09-26.

| Primitive | What it is |
|---|---|
| `spawn_subagent` | Child of this turn: `prompt` (the brief), a short `description`, `run_in_background`, `resume_from`, `cwd`. `subagent_type` is a role from the live schema, not an identity. The live schema is the authority for the arguments it accepts — pass nothing it does not list |
| Concurrency | `[subagents]` in config: `max_concurrent` (the docs state no default), `limit_behavior` (`queue` or `fail` when full), `max_depth`. Read the values live |
| `resume_from` | Continues a prior child with its transcript, tool state and model: every resume re-reads that history at your cost |
| Child output | The runtime's bounded wait or snapshot on a child. Do not poll in a loop |
| `isolation: worktree` | Never passed to a child. **It writes a full CLONE, not a linked worktree** (each child copies the whole `.git`), and a subagent gets no tree and no clone: it works in your checkout. Serialize children whose files overlap. A second writer needing its own checkout gets a linked worktree the parent provisions before the brief (Playbook step 5), never this flag |
| Child identity | None of its own, and an identity variable inherited from the parent's environment is not one. Whatever the brief grants it does as you |

## When to delegate
- Delegate per §7, within the `[subagents]` limits; overlap serializes. Pick the role the live schema lists; you choose the role, never a model or an effort.
- Brief per §7. Tell a reviewer to report findings and not fix; a cleanup brief names the keep-set.
- Name in the brief the skill the task calls for: `tdd` for new behavior with a failing test first, `layered-testing-executor` to verify a change, `code-review` for a review and `security-review` when a trust boundary moves, the frontend design skill and its delivery checklist for UI, and the research skill for sources outside the repo.

## Playbook
1. Do not hand the child the parent's session tokens or a separate identity. It never registers or claims work as itself, and it keeps no roster or plan of its own.
2. An implementing child works in the parent's checkout. Keep working after dispatch; let the `[subagents]` limits bound what you launch.
3. Trust the report only within the child's brief. Review the final diff or output against acceptance, interfaces and risk; accept checks tied to the exact final artifact or configuration, and rerun only missing, unbound or invalidated checks.
4. One mission per child. Its delivery and the evidence with it close the mission: accept or reject that artifact. `resume_from` only to correct that same delivery; anything the acceptance did not cover goes to a fresh `spawn_subagent` with its own brief.
5. Close the dispatch: integrate the child's work into your tree and dispose of what it created (scratch, branch, tree) with your own cleanup tooling. Two children writing at once each need their own linked worktree, provisioned before the brief and named in it; with the tracker tooling each house is bound to its own row, and a second house for the same row is refused unless the first holds an open PR.

## Do not
- Use another runtime's spawn surface or agent definitions as the spawn API. Definitions Grok reads from another product's home are compatibility, never the spawn: spawn remains `spawn_subagent`, and custom agents live in `.grok/agents/` and `~/.grok/agents/`
- Give a child an identity of its own because the parent has one
- Pass `isolation: worktree` to a child, or use it to coordinate writers
- Invent model ids on Grok

## Validation
- Every spawn used `spawn_subagent` with a typed role
- Every child acted only within its brief, as you; none was given an identity of its own
- Lead verified each promoted claim
