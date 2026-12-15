---
name: gemini-cli-orchestrator
description: "Use when delegating on Antigravity (Gemini family): pick the child from the dispatch schema by task and complexity, brief it, verify its work. Not the Gemini CLI. Slicing -> pragmatic-engineering."
license: Apache-2.0
compatibility: Antigravity (Gemini family) with invoke_subagent
metadata:
  author: rafael
  version: "1.6.2"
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
  - GEMINI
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
| `define_subagent` | Transient custom child for this session (`name`, `description`, `system_prompt`) |
| Child types | The built-in types and the agent files the runtime lists at spawn are the catalogue; each type's own description says what it is for. Read them live |
| Workspace | `inherit` only: the child works in your checkout. The schema also lists `branch` (a git worktree made by this runtime) and `share`; pass neither, because a subagent gets no tree. A second writer needing its own checkout takes a linked git worktree itself |
| Agent files | `~/.gemini/config/agents/<n>.md` (or `.../agents/<n>/agent.md`); `.agents/agents/`; `plugins/*/agents/` |
| Model | `invoke_subagent` takes no model. A card's `model` is a tier word: `inherit` (the session's model) or `flash`; never a model id (see "Model routing") |
| Concurrency and depth | Children run concurrently in the background; the docs publish no parallel cap, and nesting depth is capped. Read both live |
| States | `/agents` lists each child as running, done, error or killed (antigravity.google/docs/cli/commands/agents, 2026-09-26); a child re-awakens on a message |
| Skills | `~/.gemini/config/skills`, `.agents/skills` |
| Child identity | None of its own; whatever the brief grants it does as you |

## When to delegate
- Look for parallelism at every plan and phase change: split independent investigations, implementations, tests and reviews into children with disjoint ownership when each gains speed, coverage or quality worth its brief and review, up to the concurrency limit only for work that is actually independent — never by routine, never as a quota. N children cost roughly N× the tokens, and children editing the same code at once conflict. Keep simple, sequential or interactive work yourself.
- Pick the child the runtime lists by task type, at the best cost-benefit. A child runs on the tier its card names, so choosing the role chooses both the specialization and the tier. Where the listed cards form a ladder, follow the §7 ladder rule. Otherwise a child that failed is re-briefed or replaced by another listed specialist. Never escalate by writing `pro` or another tier into a card. Use a clone of yourself only when no listed specialist fits.
- Name in the brief the skill the task calls for: `tdd` for new behavior with a failing test first, `layered-testing-executor` to verify a change, `code-review` for a review and `security-review` when a trust boundary moves, the frontend design skill and its delivery checklist for UI, the codebase-mapping skill to locate code, and the research skill for sources outside the repo.

## Model routing
- **Cards name a tier word, never a model id.** A card's `model` takes `inherit` (the session's model) or `flash`; an id or an unknown word makes the card vanish ("unknown agent"), and no setting remaps a tier. Read each card's own `model`: the cards that locate code or carry mechanical volume are `flash`, every other card is `inherit`.
- **The session picks the model and the effort** (`--model`, `--effort`), and children spawned from it run on it. Cheap volume work is a separate agy session on the routine tier, not a `flash` child: hand it the brief like any delegated mission and treat its result as evidence.
- Which model id each tier resolves to, and which session model the owner chose for which kind of work, are perishable: read them in the machine provider-facts note and re-measure after an agy upgrade.

## The brief is the mission
Brief per §7: the goal and why it matters, the scope, the checks, the acceptance with the check that proves it, and the delivery shape. An independent reviewer is briefed to report findings and not fix. A cleanup brief names the keep-set beside what the child may remove.

## Playbook
1. Spawn with `invoke_subagent`. Confirm the installed command before promising it.
2. Keep working after dispatch; let the runtime's concurrency limit bound what you launch.
3. Review returned files against acceptance, interfaces and risk within the child's brief. Accept evidence tied to the exact final artifact or configuration; rerun only when proof is missing, unbound or invalidated by a later change. If the SHA, scope or pertinent environment changed, the proof is dead and must be rerun.
4. One mission per child. A child re-awakens on a message and continues in the session it already has, so send one only to correct or clarify THAT delivery — never for status, an acknowledgement, or work the acceptance did not cover. New work is a fresh `invoke_subagent`, even when a finished child already knows the project.
5. Close the dispatch: it ends when the child's work is IN your tree and nothing of the child's is left outside it. Integrate and clean in the same pass. The child ran under your identity, so its scratch, branch and tree are yours to dispose of, with the cleanup tooling you use for your own work (the repository's declared tooling, else plain git), and only what the child created; a branch or tree of a child outside a row of its own is a defect to report, not a tree to keep. Two children writing at once each need their own separately provisioned worktree (the project's agent protocol says how): provision each before its brief and name it in it. Here the tooling maps every house to its own row, and a second house for the same row is refused unless the first holds an open PR.

## Do not
- Route Antigravity children through another runtime's spawn surface
- Write a model id in a card, or escalate a child to `pro`; each card's `model` is `flash` or `inherit`, as the card states
- Pass `Workspace: branch` or `share`
- Infer this spawn surface on the separate Gemini CLI

## Validation
- Spawn used Antigravity `invoke_subagent` / `define_subagent`
- Every child acted only within its brief, as you; none was given an identity of its own
