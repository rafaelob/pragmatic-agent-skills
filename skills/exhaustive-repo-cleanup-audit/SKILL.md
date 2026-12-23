---
name: exhaustive-repo-cleanup-audit
description: "Use when asked to audit or clean up a repository, or identify files safe to delete. Audit every file; delete proven junk only when removal is requested. Dead code -> kill-slop."
license: Apache-2.0
metadata:
  tags:
  - code-quality
  - cleanup
  - repo-hygiene
  - audit
  - coverage-proof
  - dead-code
  - junk-files
  - filesystem-inventory
  - user_level:intermediate
  version: "1.5.4"
  author: coding-agent
  category: code-quality
  subcategory: quality-validation
  vendor: universal
  lifecycle: active
  coding_agent: true
  audience: developer
  output_format: markdown
  modality: text
  freshness: 2026-09
---

# Exhaustive Repo Cleanup Audit

Turn a broad cleanup request into a coverage-backed audit. Only an ACTION request ("clean up the repo", "remove the junk") then removes the junk FILES proven safe; a QUESTION ("what can I delete?"), an audit or a review gets the report with a "Would remove" column and deletes nothing. Dead CODE is only nominated, with `kill-slop`'s finders and false-positive checks; deleting it is that skill's job.

## Workflow

1. Confirm scope, workspace, branch and dirty state. Every tracked modification you did not make and every linked worktree (`git worktree list`) is another writer's WIP, never a target.
2. Build two inventories: Git-visible (status, tracked files, ignored/untracked summary, recent diffs) and filesystem-visible (hidden folders, ignored files, generated artifacts, caches, large directories). Count reparse points (symlinks/junctions) separately and do not recurse into them.
3. If the user asked to "read everything", read every regular file bytewise and record file count, bytes, unreadable count and enumeration errors. Generated/vendor trees (`node_modules/`, `.venv/`, `dist/`, `build/`, `target/`, `vendor/`, `.git/objects/`, package caches) are counted and byte-totalled only, and named as an exclusion, unless the user names one as a target. Never print secrets or `.env*` contents; report them as suppressed.
4. Then judge: junk files (below), duplicate or obsolete reference packs, generated caches and stale exports, oversized evidence artifacts, docs links to historical folders, dead code.
5. If the user asked for parallel subagents, split read-only coverage by non-overlapping surfaces and review their evidence; removal stays with you.

## Junk files

Git holds no copy of an untracked file: deleting one is permanent.

- Untracked: removable only in the accidental-name class (shell-redirect or typo names like `nul`, `-`, `=1.2`, `'`, `2>&1`, a mangled absolute path `C:Users...`, `$null`) or when this session created it. Everything else untracked (`*.orig`, `*.rej`, `*.bak`, `* - Copy*`, swap files, `PLAN.md`, `notes.txt`) may be a deliberate backup or an in-progress patch: reported, never deleted.
- Tracked: stray dumps, scratch outputs, duplicate or superseded reports, accidental names.

Proof before removing, all four; anything that misses one is reported, never deleted:

1. Tracked: `git grep -n --untracked <name>` (or `rg -F --hidden --no-ignore-vcs -g '!.git' -- <name>`) finds it nowhere, `.github/` included, and nothing finds it by convention: `LICENSE`, `CONTRIBUTING.md`, `CODEOWNERS`, `renovate.json`, `.github/**`, tool configs (`pyproject.toml`, `package.json`, `*.config.*`), folders a docs site globs.
2. It is not a test fixture: nothing under a test data or snapshot folder (`tests/fixtures/`, `testdata/`, `__snapshots__/`).
3. It is outside the protected roots: lockfiles, changelogs, and the stop lines below.
4. It is not another writer's WIP (step 1).

Age, size or name alone never proves junk or dead.

Removal:

- Untracked: delete it by name, one literal path at a time, never a glob or a recursive sweep.
- Tracked: `git rm` by literal path, then run the build or check that could reference the file; commit by explicit path through the commit tooling the repository declares (plain `git commit -- <paths>` if none), the message listing each file with its proof.
- No backup, quarantine, `archive/` or `old/` folder: for tracked files git is the archive.
- A work-tracking folder or file (`sprints/`, `TODO.md`): in a cleanup task, move live items into the tracker and delete the file in the same commit; in read-only work, report it.

## Stop lines (never removal targets)

- Paths the repository's AGENTS.md or README declares as live state, coordination data, governance, reference material or installed/managed payload. Untracked or gitignored proves nothing: tooling often ignores live state on purpose. A file with no importer is not dead if a managed-file marker or the repo's docs say a tool installed it.
- **Rescue refs and parked worktrees, the path an audit most often mistakes for junk.** Never propose worktree, stash, reflog or gc cleanup; each is another writer's preserved work until its owner or the repo's docs say otherwise.
- Never run or recommend `git clean -xdf`, or deleting `.git`, `.env*` or evidence folders.

## Report Shape

```markdown
# Cleanup Audit

## Outcome
- One line: removed (or would remove) N, candidates needing proof N, coverage complete or not, what could not be verified.

## Coverage
- Workspace, branch, date, command/tool path; git-visible and filesystem inventories.
- Regular files read, bytes read, read/enumeration errors; explicit exclusions and why.

## Removed (a question: Would remove)
| Path | Tracked? | Proof (class or git grep, not fixture, not protected, not WIP) | Commit |

## Candidates Needing Proof
| Candidate | Type | Why suspicious | Proof still missing | Risk |

## Stop Lines
- What must not be deleted broadly.

## Next Steps
- Ordered, bounded increments with validation (dead code -> kill-slop).
```

Before finishing, `git show --stat <removal commit>` lists exactly the tracked removals reported. An enumeration that returned zero files or failed on part of the tree is reported as not covered. A live worktree moves, so report count mismatches between passes.
