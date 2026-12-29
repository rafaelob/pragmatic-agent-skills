---
name: gemini-cli-orchestrator
description: "Use when delegating on Antigravity (Gemini family): pick the child from the dispatch schema by task and complexity, brief it, verify its work. Not the Gemini CLI. Slicing -> pragmatic-engineering."
license: Apache-2.0
compatibility: Antigravity (Gemini family) with invoke_subagent
metadata:
  author: rafael
  version: "1.6.9"
  category: ai-agents
  subcategory: orchestration
  vendor: gemini-cli
  tags:
  - orchestration
  - sub-agents
  - gemini
  - antigravity
  - coding_agent
  short-description: Orchestrate native Antigravity subagents
  audience: developer
  output_format: markdown
  modality: text
  lifecycle: active
  coding_agent: true
  platforms:
  - ANTIGRAVITY
---

# Antigravity subagent orchestrator

## When to use
- This session is Antigravity (Gemini family) and you will delegate to a child
- Do **not** load another runtime's orchestrator: its spawn surface does not exist here

## Identity and the brief
- A subagent is an extension of you, running under your identity in the checkout you assign. The one thing a brief cannot grant is authority.
- The brief is the grant. The card keeps the child's specialization; the brief decides the scope, including whether the child implements.
- Create a child; never fork your turn. The child starts from a clean slate — not your history — so the brief carries everything it needs and no secrets.
- Roles, what each is best at, and their limits come from the runtime, read live; this skill states no number.
- The child inherits your allowed command prefixes, file read/write scope and sandbox settings (antigravity.google/docs/subagents, 2026-09-26). This skill adds no tool limit; the brief sets the scope.

## Native primitives (this runtime only)
| Primitive | What it is |
|---|---|
| `invoke_subagent` | Spawn a concurrent child (asynchronous). Parent keeps working |
| `define_subagent` | Transient custom child for this session; its arguments are in the live schema |
| Child types | The built-in types and the agent files the runtime lists at spawn are the catalogue; each type's own description says what it is for. Read them live |
| Workspace | [Antigravity documents](https://antigravity.google/docs/subagents/) `inherit` (parent workspace), `branch` (creates a Git worktree) and `share` (shared storage). Check the live schema. Project rules govern checkout selection. |
| Agent files | `~/.gemini/config/agents/<n>.md` (or `.../agents/<n>/agent.md`); `.agents/agents/`; `plugins/*/agents/` |
| Model | A card's `model` is a tier word: `inherit` (the session's model) or `flash`; never a model id (see "Model routing") |
| Concurrency and depth | Children run concurrently in the background; the docs publish no parallel cap, and nesting depth is capped. Read both live |
| States | `/agents` lists each child as running, done, error or killed (antigravity.google/docs/cli/commands/agents, 2026-09-26); a child re-awakens on a message |
| Skills | `~/.gemini/config/skills`, `.agents/skills` |
| Child identity | None of its own; whatever the brief grants it does as you |

## When to delegate
- Follow the project's delegation rules and stay within the runtime's concurrency limit. A child runs on the tier its card names, so choosing the role chooses both the specialization and the tier; never escalate by writing `pro` or another tier into a card. Use a clone of yourself only when no listed specialist fits.
- Give the child one goal, its scope and constraints, the acceptance check and what to return. Tell a reviewer to report findings and not fix. For cleanup, name the keep-set.
- Name in the brief the skill the task calls for: `tdd` for new behavior with a failing test first, `layered-testing-executor` to verify a change, `code-review` for a review and `security-review` when a trust boundary moves, the frontend design skill and its delivery checklist for UI, and the research skill for sources outside the repo.

## Model routing
- **Cards name a tier word, never a model id.** A card's `model` takes `inherit` (the session's model) or `flash`; an id or an unknown word makes the card vanish ("unknown agent"), and no setting remaps a tier. Read each card's own `model`: the cards that locate code or carry mechanical volume are `flash`, every other card is `inherit`.
- **The session picks the model and the effort** (`--model`, `--effort`), and an `inherit` child runs on it; a `flash` card runs on the flash tier.
- Which model id each tier resolves to, and which session model the owner chose for which kind of work, are perishable: read them in the machine provider-facts note and re-measure after an agy upgrade.

## Playbook
1. Default to `inherit` for readers and a lone writer. Give each concurrent writer a separate linked worktree and include its path in the brief. Where supported, use distinct names on the same work item even before a pull request opens. As parent, provision and verify each checkout under project rules before dispatch. If you cannot verify isolation within existing permissions, serialize writes.
2. Confirm `invoke_subagent` is available, then spawn and keep working within the runtime's concurrency limit.
3. Review returned files against acceptance, interfaces and risk within the child's brief. Accept evidence tied to the exact final artifact or configuration; rerun only when proof is missing, unbound or invalidated by a later change.
4. One mission per child. A child re-awakens on a message and continues in the session it already has, so send one only to correct or clarify THAT delivery — never for status, an acknowledgement, or work the acceptance did not cover. New work is a fresh `invoke_subagent`, even when a finished child already knows the project.
5. As parent, integrate the work, then use project tools to clean up dedicated scratch files, branches and worktrees.

## Do not
- Route Antigravity children through another runtime's spawn surface
- Write a model id in a card, or escalate a child to `pro`; each card's `model` is `flash` or `inherit`, as the card states
- Use `branch` to create an extra unmanaged checkout or count `share` as writer isolation
- Infer this spawn surface on the separate Gemini CLI

## Validation
- Spawn used Antigravity `invoke_subagent` / `define_subagent`
- Every child acted only within its brief, as you; none was given an identity of its own
