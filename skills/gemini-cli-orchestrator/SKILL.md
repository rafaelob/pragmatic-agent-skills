---
name: gemini-cli-orchestrator
description: "Use when delegating on Antigravity (Gemini family): pick the child from the dispatch schema by task and complexity, brief it, verify its work. Not the Gemini CLI. Slicing -> pragmatic-engineering."
license: Apache-2.0
compatibility: Antigravity (Gemini family) with invoke_subagent
metadata:
  author: rafael
  version: "1.6.6"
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

This skill keeps the identifier `gemini-cli-orchestrator`. The body is Antigravity's spawn surface, not a second Gemini CLI product; do not infer this surface on the separate Gemini CLI.

## When to use
- This session is Antigravity (Gemini family) and you will delegate to a child
- Do **not** load another runtime's orchestrator: its spawn surface does not exist here

## Identity and the brief
- A subagent is an extension of you, running under your identity, through your tools and your checkout. The one thing a brief cannot grant is authority; accountability comes from the global agent rules, and this skill adds the mechanics.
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
| Workspace | `inherit` only: the child works in your checkout. The schema also lists `branch` (a git worktree made by this runtime) and `share`; pass neither, because a subagent gets no tree. A second writer needing its own checkout gets a linked git worktree that the parent provisions before the brief (Playbook step 5) |
| Agent files | `~/.gemini/config/agents/<n>.md` (or `.../agents/<n>/agent.md`); `.agents/agents/`; `plugins/*/agents/` |
| Model | A card's `model` is a tier word: `inherit` (the session's model) or `flash`; never a model id (see "Model routing") |
| Concurrency and depth | Children run concurrently in the background; the docs publish no parallel cap, and nesting depth is capped. Read both live |
| States | `/agents` lists each child as running, done, error or killed (antigravity.google/docs/cli/commands/agents, 2026-09-26); a child re-awakens on a message |
| Skills | `~/.gemini/config/skills`, `.agents/skills` |
| Child identity | None of its own; whatever the brief grants it does as you |

## When to delegate
- Delegate per §7, up to the concurrency limit. A child runs on the tier its card names, so choosing the role chooses both the specialization and the tier; never escalate by writing `pro` or another tier into a card. Use a clone of yourself only when no listed specialist fits.
- Brief per §7. Tell a reviewer to report findings and not fix; a cleanup brief names the keep-set.
- Name in the brief the skill the task calls for: `tdd` for new behavior with a failing test first, `layered-testing-executor` to verify a change, `code-review` for a review and `security-review` when a trust boundary moves, the frontend design skill and its delivery checklist for UI, and the research skill for sources outside the repo.

## Model routing
- **Cards name a tier word, never a model id.** A card's `model` takes `inherit` (the session's model) or `flash`; an id or an unknown word makes the card vanish ("unknown agent"), and no setting remaps a tier. Read each card's own `model`: the cards that locate code or carry mechanical volume are `flash`, every other card is `inherit`.
- **The session picks the model and the effort** (`--model`, `--effort`), and an `inherit` child runs on it; a `flash` card runs on the flash tier.
- Which model id each tier resolves to, and which session model the owner chose for which kind of work, are perishable: read them in the machine provider-facts note and re-measure after an agy upgrade.

## Playbook
1. Spawn with `invoke_subagent`. Confirm the installed command before promising it.
2. Keep working after dispatch; let the runtime's concurrency limit bound what you launch.
3. Review returned files against acceptance, interfaces and risk within the child's brief. Accept evidence tied to the exact final artifact or configuration; rerun only when proof is missing, unbound or invalidated by a later change.
4. One mission per child. A child re-awakens on a message and continues in the session it already has, so send one only to correct or clarify THAT delivery — never for status, an acknowledgement, or work the acceptance did not cover. New work is a fresh `invoke_subagent`, even when a finished child already knows the project.
5. Close the dispatch: integrate the child's work into your tree and dispose of what it created (scratch, branch, tree) with your own cleanup tooling. Two children writing at once each need their own linked worktree, provisioned before the brief and named in it; with the tracker tooling each house is bound to its own row, and a second house for the same row is refused unless the first holds an open PR.

## Do not
- Route Antigravity children through another runtime's spawn surface
- Write a model id in a card, or escalate a child to `pro`; each card's `model` is `flash` or `inherit`, as the card states
- Pass `Workspace: branch` or `share`
- Infer this spawn surface on the separate Gemini CLI

## Validation
- Spawn used Antigravity `invoke_subagent` / `define_subagent`
- Every child acted only within its brief, as you; none was given an identity of its own
