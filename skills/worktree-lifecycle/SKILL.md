---
name: worktree-lifecycle
description: "Use when a second concurrent writer needs an isolated tree, or a git worktree needs census, ownership check or disposal. Merge conflicts and repo cleanup are out of scope."
license: MIT
compatibility: Any coding agent on a git repository. Uses the worktree and cleanup tooling the
  repository declares (AGENTS.md or README); without any, plain git.
metadata:
  author: coding-agent
  version: "1.5.12"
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

Read the project's concurrency policy (its AGENTS.md or README) and run `git worktree list` first. When the project's agent protocol declares verbs to open, close, census and reap trees, use them; the raw git below is the fallback for a repository without them.

## Open a second tree
- **Only when two sessions write at once**: each takes its own linked worktree, never a clone. A session that only reads, or the only one writing, uses the existing tree. Never one per micro-task, and never because a task feels big.
- Where the project's agent protocol gives each tree its own row (a work item), its rules decide when a second tree for that row may open and when it closes.
- **Price it.** The checkout plus the build and dependency output, times the number of trees, against the free disk. When it does not fit, serialize the writes in one tree: a full disk fails writes silently, the saving commit included. A runtime's `isolation` flag may write a clone and call it a worktree: read what it produced.
- **Let the creation finish.** Reuse your own clean tree first. In a large repository run the creation in the background and never kill it midway: a half-created tree stays locked. If it was interrupted, confirm the process has stopped and rerun the same command.
- Before you write a file another writer also edits, re-read it and keep your diff narrow.

## Close and clean
Commit through the project's declared path. After integration or explicit abandonment, close the tree with the declared verb, from outside it. The fallback: commit what is yours, `git worktree remove <absolute path>` without `--force`, then `git branch -d <branch>`.

- **A junction or symlink inside the tree** (a linked `node_modules`, a shared venv), or any leftover, goes through the repository's ONE declared cleanup route, which unlinks first and preserves before it removes. A raw `git worktree remove` or a recursive delete can descend through a junction and delete its target.
- Your own trees, ownerless ones and loose residue need no extra order on that route. Another seat's retired tree leaves the same way only where the project's agent protocol or the USER's quoted order (`--order`) allows it.
- With no supported tool for a leftover, ask the cleanup door's dry run what keeps the house (`<cleanup door> reap --only <house>`), then delete file by file, naming each path. If it names a link or cannot judge the tree, preserve it and report it.
- Stop when the readback confirms the transition. Report path, branch, what was removed, and what stayed because its ownership was not established.

**Boundary:** never touch a tree you do not own, discard another writer's uncommitted work or force a removal git refused: git refuses an unmerged branch or a dirty tree on purpose. Old, ownerless-looking or without a running process does not mean disposable. When you preserve another writer's uncommitted work, open an Issue in that repo with the ref, SHA, files and restore commands, in the same act. A refusal that names a real loss (bytes, ownership, a secret) is a finding to report; one that names none is a defect of the tool, reported verbatim to its owner.

## What the tooling cannot decide
- On a shallow checkout, `git log` stops at the shallow boundary and cannot show whether an older merge landed: ask the forge's compare API (base and head SHAs).
- Resolve a SHA with `git ls-remote <remote> <ref>`. `FETCH_HEAD` is overwritten by any fetch in the same git directory, another writer's included.
- After an unclean shutdown, check the shared git config (`<git-common-dir>/config`) for NUL bytes before any write to it, a worktree add included. Report a corrupted file to its owner; never repair it in place.
