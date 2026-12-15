---
name: grok-build-orchestrator
description: "Use when delegating on Grok Build via spawn_subagent: pick the child by task and complexity from the live schema, brief it. Not peers or other CLIs. Slicing -> pragmatic-engineering."
license: Apache-2.0
compatibility: Grok Build TUI with spawn_subagent
metadata:
  author: rafael
  version: "1.7.2"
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
| `isolation: worktree` | Never passed to a child. **It writes a full CLONE, not a linked worktree** (each child copies the whole `.git`), and a subagent gets no tree and no clone: it works in your checkout. Serialize children whose files overlap. A second writer needing its own checkout takes a linked git worktree (`git worktree add`) itself, never this flag |
| Child identity | None of its own, and an identity variable inherited from the parent's environment is not one. Whatever the brief grants it does as you |

## When to delegate
- Look for parallelism at every plan and phase change: split independent investigations, implementations, tests and reviews into children with disjoint ownership when each gains speed, coverage or quality worth its brief and review, up to the concurrency limit only for work that is actually independent — never by routine, never as a quota. N children cost roughly N× the tokens, and overlap serializes. Keep simple work, work that needs tight back-and-forth with the user, and work whose setup costs more than the parallelism saves.
- Pick the role the live schema lists by task type and complexity, at the best cost-benefit; a role too weak pays twice. You choose the role, never a model or an effort. Where the listed roles form a ladder, follow the §7 ladder rule.
- Name in the brief the skill the task calls for: `tdd` for new behavior with a failing test first, `layered-testing-executor` to verify a change, `code-review` for a review and `security-review` when a trust boundary moves, the frontend design skill and its delivery checklist for UI, the codebase-mapping skill to locate code, and the research skill for sources outside the repo.

## The brief is the mission
Brief per §7: the goal and why it matters, the scope, the checks, the acceptance with the check that proves it, and the delivery shape. An independent reviewer is briefed to report findings and not fix.

## Playbook
1. Do not hand the child the parent's session tokens or a separate identity. It never registers or claims work as itself, and it keeps no roster or plan of its own.
2. An implementing child works in the parent's checkout. Keep working after dispatch; let the `[subagents]` limits bound what you launch.
3. Trust the report only within the child's brief. Review the final diff or output against acceptance, interfaces and risk; accept checks tied to the exact final artifact or configuration, and rerun only missing, unbound or invalidated checks. If the SHA, scope or pertinent environment changed, the proof is dead and must be rerun.
4. One mission per child. Its delivery and the evidence with it close the mission: accept or reject that artifact. `resume_from` only to correct that same delivery; anything the acceptance did not cover goes to a fresh `spawn_subagent` with its own brief.
5. Close the dispatch: it ends when the child's work is IN your tree and nothing of the child's is left outside it. Integrate and clean in the same pass. The child ran under your identity, so its scratch, branch and tree are yours to dispose of, with the cleanup tooling you use for your own work (the repository's declared tooling, else plain git), and only what the child created; a branch or tree of a child outside a row of its own is a defect to report, not a tree to keep. Two children writing at once each need their own separately provisioned worktree (the project's agent protocol says how): provision each before its brief and name it in it. In that tooling model each house is tied to its own row, and a second house for the same row is refused unless the first holds an open PR.

## Do not
- Use another runtime's spawn surface or agent definitions as the spawn API. Definitions Grok reads from another product's home are compatibility, never the spawn: spawn remains `spawn_subagent`, and custom agents live in `.grok/agents/` and `~/.grok/agents/`
- Give a child an identity of its own because the parent has one
- Pass `isolation: worktree` to a child, or use it to coordinate writers
- Invent model ids on Grok

## Validation
- Every spawn used `spawn_subagent` with a typed role
- Every child acted only within its brief, as you; none was given an identity of its own
- Lead verified each promoted claim
