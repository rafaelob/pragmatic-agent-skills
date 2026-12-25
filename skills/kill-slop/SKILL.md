---
name: kill-slop
description: "Use to remove unneeded code, dependencies, abstractions or dead code, with proof; keep behavior. Not junk files. Module shape -> codebase-design."
license: Apache-2.0
metadata:
  author: coding-agent
  version: "1.8.2"
  category: code-quality
  subcategory: quality-validation
  vendor: universal
  lifecycle: active
  coding_agent: true
  audience: developer
  output_format: markdown
  modality: text
  short-description: Minimal-diff gate against unrequested files, deps, and drive-by refactors
  tags:
  - kill-slop
  - anti-slop
  - minimal-diff
  - code-quality
  freshness: 2026-08
  upstream: https://github.com/iCodeCraft/anti-slop
  upstream_mode: adapted
  upstream_path: skills/kill-slop/SKILL.md
  upstream_baseline_commit: c50856a01bcc2e9332e9a13f730629622855c91c
  upstream_baseline_date: 2026-08-27
  upstream_author: Imran Gadzhiev (iCodeCraft)
  adaptation_summary: >
    Fork of iCodeCraft kill-slop (MIT). No diff-budget checker: a deletion is
    decided by production-reachability proof, and unknown is never dead. Not merged with a prose-editing pass: this one is code-diff only. Agent-callable.
  upstream_not_adopted:
    bash-checker: a line or file budget proves nothing about reachability
    writing-pass-merge: this is code-diff slop, not a prose-editing pass
---

# Kill slop

Keep the diff on the requested behavior. Unrelated cleanup stays out, and a repo-wide sweep needs an explicit "remove dead code" request.

## Dead code

Delete only what is proven dead: no production path reaches it.

1. Search with `git grep -n --untracked` (or `rg -F --hidden --no-ignore-vcs -g '!.git'`) across the repo, config, `.github/`, entrypoints and registrations. No hits is a lead, not the proof.
2. Rule out what a search misses: dynamic dispatch and reflection (`getattr`, registries, plugin entry points), CLI and HTTP route registration, pytest fixtures and conftest, `__all__` and public re-exports, framework hooks, templates, serialization, ORM fields, and any installed or vendored payload a generator or installer owns. Then any external contract.
3. Delete with it what only it used: flags, modes, aliases, fallbacks, state, permissions and config. Verify the surviving flow and keep the tests green.

The project's own checker (unused-import rules, `vulture`, `knip`, `noUnused*`) may nominate candidates and never authorizes deleting everything it flags; never bring one in through `uvx`, `npx` or `dlx`. A candidate you cannot prove stays, reported as UNVERIFIED. Merge a versioned sibling (`x_v2`, `-new`, `-final`) only after proving it has no consumer or external contract (API path, schema, migration, model ID, release).

## Shape of the diff

A wrapper earns its place through its callers (`pragmatic-engineering`, "Red flags"); a real boundary decision is `codebase-design`. Edit the existing owner. Split a file only when your change worsens a mixed-concern problem it already has, the extracted unit is cohesive and the split fits a local pattern. Each extra file or helper names the problem it solves. Honor an explicit request for more structure. If the request was ambiguous, say what you skipped.

## Attribution

Adapted from [iCodeCraft/anti-slop](https://github.com/iCodeCraft/anti-slop) (MIT), skill `kill-slop`.
