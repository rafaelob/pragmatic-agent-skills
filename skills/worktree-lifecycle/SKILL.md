---
name: worktree-lifecycle
description: "Use when a second concurrent writer needs an isolated tree, or a git worktree needs census, ownership check or disposal. Not merge conflicts. Whole-repo cleanup is out of scope."
license: MIT
compatibility: Any coding agent on a git repository. Uses the worktree and cleanup tooling the
  repository declares (AGENTS.md or README); without any, plain git.
metadata:
  author: coding-agent
  version: "1.5.11"
  category: ci-cd
  subcategory: build-pipelines
  vendor: universal
  lifecycle: active
  coding_agent: true
  audience: developer
  output_format: markdown
  modality: text
  short-description: Census, ownership, merge order and disposal of worktrees on a shared tree
  freshness: 2026-12
  tags:
  - git
  - worktree
  - multi-agent
  - shared-tree
  - resource-balancing
---

# Isolate only the work that needs it

Read the project's concurrency policy (its AGENTS.md or README) and run `git worktree list` before creating a tree. When the project's agent protocol declares verbs to open, close, census and reap trees, use them; the raw git below is the fallback for a repository without them.

## When a second tree is justified
- Only when two sessions write at once: each takes its own linked worktree, never a clone. A session that only reads, or the only one writing, uses the existing tree. Never open one because a task feels big, and never a tree, dependency environment and service stack per micro-task.
- Where the project's agent protocol gives each tree its own row (a work item), its rules decide when a second tree for that row may open and when it closes.
- Before you write a file that another writer also edits, re-read it right before the edit and keep your diff narrow.

**Price it first.** A linked worktree costs its checkout plus the build and dependency output it will create; a clone adds a full copy of `.git`. A runtime's `isolation` flag may write a clone while calling it a worktree, so read what it produced. Multiply by the number of trees and compare with free disk; when it does not fit, serialize the writes in one tree. A full disk fails writes silently, including the commit that would have preserved the work.

**Creating a tree takes time in a large repository.** Reuse your own clean tree first. Run the creation in the background with a deadline above its measured duration and never kill it midway: a half-created tree is left locked. If it was interrupted, confirm the original process has stopped, then rerun the same command instead of repairing the tree by hand.

## Close and clean
Commit through the project's declared path. After integration or explicit abandonment, close the tree with the declared verb, run from outside the tree. The fallback is to commit what is yours, `git worktree remove <absolute path>` without `--force`, then `git branch -d <branch>`.

- **A junction or symlink inside the tree** (a linked `node_modules`, a shared venv), or any leftover, goes through the repository's ONE declared cleanup route, which unlinks links first and preserves before it removes. A raw `git worktree remove` or a recursive delete can descend through a junction and delete its target.
- Your own trees, ownerless ones and loose residue need no extra order on that route. Another seat's retired tree leaves the same way only where the project's agent protocol or the USER's quoted order (`--order`) allows it.
- With no supported tool for a leftover, ask the cleanup door's dry run first (`<cleanup door> reap --only <house>`): it names what keeps the house, links included. Then delete file by file, naming each path. If it names a link or cannot judge the tree, preserve it and report it.
- Stop when the requested transition is confirmed by readback; do not sweep the machine. Report path, branch, what was removed, and what stayed because its ownership was not established.

**Boundary:** never touch a tree you do not own, discard another writer's uncommitted work or force a removal git refused: git refuses an unmerged branch or a dirty tree on purpose. A directory without a visible owner, an old one, or one with no running process is not thereby disposable. When you preserve another writer's uncommitted work, open an Issue in that repo with the ref, SHA, files and restore commands, in the same act. A refusal that names a real loss (bytes, ownership, a secret) is a finding to report; one that names none is a defect of the tool, reported verbatim to its owner.

## What the tooling cannot decide: a shallow root and a shared git directory
- On a shallow root checkout, `git log` stops at the shallow boundary and cannot show whether an older merge landed. Ask the forge's compare API (base and head SHAs) instead.
- Resolve a SHA with `git ls-remote <remote> <ref>`. `FETCH_HEAD` is overwritten by any fetch in the same git directory, so a SHA read from it may belong to another writer's fetch.
- After an unclean shutdown, check the shared git config (`<git-common-dir>/config`) for NUL bytes before any write to it, a worktree add included. Report a corrupted file to its owner; never repair it in place.
