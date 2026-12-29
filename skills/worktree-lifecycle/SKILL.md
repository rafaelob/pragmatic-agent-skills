---
name: worktree-lifecycle
description: "Use when concurrent writers or project rules require isolation, or a git worktree needs census, ownership checks or disposal. Merge conflicts and repo cleanup are out of scope."
license: MIT
compatibility: Any coding agent on a git repository. Uses the worktree and cleanup tooling the
  repository declares (AGENTS.md or README); without any, plain git.
metadata:
  author: coding-agent
  version: "1.5.15"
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

Read the concurrency rules in AGENTS.md or README and run `git worktree list` first. Use project worktree tools where provided. Plain Git is the fallback.

## Open a second tree
- Readers and sole writers reuse the current tree by default. Honor explicit isolation requests and project rules for second tasks. Where each tree has its own row in the tracker, project rules govern when it opens and closes.
- Each concurrent writer needs a separate linked worktree, never a clone. Verify what `isolation` created. Budget disk for each checkout, build and dependencies. If space is tight, serialize writes in one tree where allowed. Otherwise report the shortage before writing.
- Reuse your own clean tree if it meets those rules. Let large checkouts finish in the background. Interruptions can leave locks.
- **After interruption**, confirm the process stopped. Check `git worktree list --porcelain`, path, branch and ownership. Preserve and report anything uncertain or unowned. Reuse your clean, complete tree at the expected branch and commit. Follow documented project recovery, including prescribed retries. With plain Git, retry only if nothing changed. A branch alone blocks `-b`. Report partial results without forcing repairs.
- Before you write a file another writer also edits, re-read it and keep your diff narrow.

## Close and clean
After integration or explicit abandonment, close the tree from outside it with the project's tool. If the project has none, first check ownership, integration and `git status --short --ignored` in the worktree. Only for your own clean, integrated tree without links or leftovers, run `git worktree remove <absolute path>` without `--force`, then `git branch -d <branch>`.

- A junction to shared dependencies or an ignored file may point to work someone still needs. Use the project's cleanup preview to check what stays. Preserve links and uncertain files if the tool cannot safely handle them.
- Release another writer's tree only through the project tool with explicit authorization under the project's rules. If the owner is active and the tool requires `--order`, quote the user's instruction authorizing release of that specific tree. Without it, preserve the tree.
- At delivery, verify through the project's tooling that each worktree opened for your task was reused or released. If you delegated, this check stays with you. Report the path, branch and outcome. If cleanup is blocked, preserve the tree and report why.

**Boundary:** Never edit or manually remove another writer's tree, discard their uncommitted work or force a removal Git refused. An old tree, an unknown owner or a missing process does not imply permission. When you preserve another writer's uncommitted work, open an Issue in that repo with the ref, SHA, files and restore commands, in the same act. Report refusals that identify a real loss (bytes, ownership, a secret). Otherwise report the refusal verbatim to the tool's owner.

## What the tooling cannot decide
- On a shallow checkout, `git log` stops at the shallow boundary and cannot show whether an older merge landed: ask the forge's compare API (base and head SHAs).
- Resolve a SHA with `git ls-remote <remote> <ref>`. `FETCH_HEAD` is overwritten by any fetch in the same git directory, another writer's included.
- After an unclean shutdown, check the shared git config (`<git-common-dir>/config`) for NUL bytes before any write to it, a worktree add included. Report a corrupted file to its owner; never repair it in place.
