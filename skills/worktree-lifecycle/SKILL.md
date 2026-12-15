---
name: worktree-lifecycle
description: "Use when a second concurrent writer needs an isolated tree, or a git worktree needs census, ownership check or disposal. One owner per tree. Not merge conflicts. Whole-repo cleanup is out of scope."
license: MIT
compatibility: Any coding agent on a git repository. Uses the worktree and cleanup tooling the
  repository declares (AGENTS.md or README); without any, plain git.
metadata:
  author: coding-agent
  version: "1.5.5"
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

Read the project's concurrency policy (its AGENTS.md or README) and run `git worktree list` before creating a tree. Use the harness's native isolation and the worktree tooling the repository declares; with none, plain `git worktree`. A second persistent writer may need a separate tree; do not generalize one project's rule to every harness or native child session.

Confirm owner, branch, base and intended write scope. A directory without a current owner is not disposable. Preserve unknown ownership and pending staged/unstaged work. Do not edit trunk and a slice concurrently as if they were the same workspace. A native child session that only reads, or the only one writing, uses your tree; each of two sessions writing at once takes its own linked worktree, opened through the repository's declared tooling (its agent protocol says how), never a clone. Before you write a file that another writer also edits, re-read it right before the edit and keep your diff narrow.

When the project's agent protocol declares its own verbs to open, close, census and reap trees, use them instead of raw git; the raw git below is the fallback for a repository with no lifecycle door. A raw `git worktree remove` needs an absolute literal path.

## Integrate with appropriate evidence
Run fast affected checks within the working slice, then commit through the project's declared commit path (plain `git commit` of explicit paths if none).
Do not create a worktree, dependency environment and service stack per micro-task. Do not build a new lifecycle daemon or lock registry. If git or native tooling refuses, investigate the specific owner/state conflict rather than bypassing it.

After integration or explicit abandonment, remove only resources whose ownership and preservation are established. Close the tree with the repository's declared lifecycle verb, run from outside the tree; the fallback without a lifecycle door is to commit what is yours, `git worktree remove <path>` without `--force`, then `git branch -d <branch>`. A tree that holds a junction or symlink (a linked `node_modules`, a shared venv), or any leftover, goes through the repository's ONE declared cleanup route: it unlinks links first (a raw `git worktree remove` can descend through a junction and delete its target) and preserves before it removes (commits pinned, unproven bytes copied to custody). Your own trees, ownerless ones and loose residue need no extra order there; another seat's retired tree leaves the same way only where the project's agent protocol or the USER's quoted order allows it. At close, dispose of your own scratch and temporary runs through the repository's declared cleanup tooling; never another agent's, and never by age alone (age or absence of a visible process is not deletion authority). Stop after the requested lifecycle transition is complete and its readback is confirmed, not after a cleanup sweep across the machine. Report the exact state: path, branch, what was removed, and what was left in place because its ownership was not established.

**Boundary:** never touch a tree you do not own, discard another writer's uncommitted work or force a removal git refused (operating rules §7): git refuses an unmerged branch or a dirty tree on purpose. When you preserve another writer's uncommitted work (a preserve ref or a rescue), open an Issue in that repo with the ref, SHA, files and restore commands, in the same act. Which destructive commands are refused is the guard's call and the project's agent protocol, not this skill's. A junction or symlink inside a tree is unlinked by the reaping verb, as above. With no supported tool for a leftover, first check that no path in it is a junction or symlink (`Get-ChildItem -Force -Recurse -Attributes ReparsePoint` on Windows, `find -type l` elsewhere), since a recursive delete through one removes its target; then delete it file by file naming each path. If a link is present or the inspection is incomplete, preserve the tree and report it. A refusal that names a real loss (bytes, ownership, a secret) is a finding to report; one that names none is a defect of the tool, reported verbatim to its owner (the project's agent protocol), never routed around.

When the integration itself conflicts, use a merge-conflict skill if one is installed.

## What the tooling cannot decide: a shallow root and a shared git directory
- On a shallow root checkout, `git log` stops at the shallow boundary and cannot show whether an older merge landed. Ask the forge's compare API (base and head SHAs) instead.
- Resolve a SHA with `git ls-remote <remote> <ref>`. `FETCH_HEAD` is overwritten by any fetch in the same git directory, so a SHA read from it may belong to another writer's fetch.
- After an unclean shutdown, check the shared git config (`<git-common-dir>/config`) for NUL bytes before any write to it, a worktree add included. Report a corrupted file to its owner; never repair it in place.
- Before removing `index.lock`, take a census of live git processes (image names and PIDs only). Remove the lock only when no git process can own it, and name the lock path literally.

## Price the tree before you open it
A linked worktree shares the object store and costs the checkout alone. A CLONE costs the checkout plus a full copy of `.git` — and a runtime's `isolation` flag may write a clone while calling it a worktree, so read what it produced rather than what it is named. Price a linked tree by its checkout plus the build and dependency output it will create (measure one existing tree's working files, without `.git`); price a clone by that plus the size of `.git`. Multiply by the number of trees you are about to open and compare against free disk. When the product does not fit, serialize the writes in one tree instead — do not open them and plan to clean up after, because a full disk fails writes silently, including the commit that would have preserved the work.

Creating a tree also costs time: measure it in a large repository before you plan around it. Reuse your own clean tree before opening another. Run the creation in the background with a deadline above its measured duration and never kill it midway: a half-created tree is left locked. If it was interrupted, confirm the original process has stopped, then rerun the same command of the repository's tooling instead of repairing the tree by hand.

## When a second tree is justified at all
Never open one for a task that merely feels big. Close it the ordinary way (the repository's lifecycle verb; the fallback without a door is commit, remove unforced, delete the merged branch). The repository's cleanup route is for what that leaves behind: your own, retired or ownerless trees and loose residue. Every house here belongs to its own row, and a second house for the same row is refused unless the first holds an open PR, in which case the later house is opened with `--ordem` to take the next place in the sequence.
