---
name: kimi-cli-orchestrator
description: "Use when delegating on Kimi Code CLI: pick the child from its native agent files by task type and complexity, brief it as the mission. Not a peer or another CLI. Slicing -> pragmatic-engineering."
license: Apache-2.0
compatibility: Kimi Code CLI
metadata:
  author: rafael
  version: "1.6.7"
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

Use Kimi Code CLI's native subagents for a bounded assignment such as an independent review or a change with separate ownership. Peers and other CLIs are outside this skill.

## Choose the child

Roles, tools and limits come from the runtime, read live. Check the installed `Agent` schema and choose a profile by task and complexity. Inspect project overrides in `.kimi-code/agents/` and `.agents/agents/` as well as user profiles in `$KIMI_CODE_HOME/agents/` (default `~/.kimi-code/agents/`).

- Built-in subagents cannot delegate further. Custom agents can delegate to the built-ins by default. Check the profile's `subagents` allowlist for restrictions or deeper delegation.
- Respect the active concurrency limits. Check the effective child timeout (`[subagent] timeout_ms`) separately. Report unavailable capabilities or blocked work.

## Brief and dispatch

You remain accountable for every child running under your identity. The brief is the grant of scope. The one thing a brief cannot grant is authority. Stay within the session's permissions and the profile's tools.

Create a child, never fork your turn. Kimi gives the child an isolated context. Supply a short `description` and a self-contained `prompt` with the outcome, allowed paths, constraints, relevant skills and observable acceptance check. Omit secrets. Specify whether edits are allowed. An independent reviewer reports findings without editing.

Give each concurrent writer a separate linked worktree and include its path in the brief. Where supported, use distinct names on the same work item even before a pull request opens. Serialize overlapping edits. While background work runs, advance independent work.

## Continue or close

- To correct the same delivery, pass the existing child ID in `Agent.resume` if supported. Omit `subagent_type` because the two fields are mutually exclusive.
- For a new assignment, start a fresh child with its own brief and omit `resume`. Select its profile with `subagent_type`.
- Review the result against the brief and interfaces. Reuse checks tied to the final artifact or configuration. Rerun missing, unbound or invalidated checks. Integrate accepted work before cleaning up its scratch files, branch and worktree.

See Kimi Code CLI's [agents](https://github.com/MoonshotAI/kimi-code/blob/%40moonshot-ai/kimi-code%402.10.0/docs/en/customization/agents.md), [tools](https://github.com/MoonshotAI/kimi-code/blob/%40moonshot-ai/kimi-code%402.10.0/docs/en/reference/tools.md) and [configuration](https://github.com/MoonshotAI/kimi-code/blob/%40moonshot-ai/kimi-code%402.10.0/docs/en/configuration/config-files.md) for the native mechanics.
