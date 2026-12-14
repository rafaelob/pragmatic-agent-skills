---
name: kill-slop
description: "Use to remove unneeded code, dependencies, abstractions or dead code, with proof; keep behavior. Not junk files. Module shape -> codebase-design. Trade-off -> pragmatic-engineering. PRs -> code-review"
license: Apache-2.0
compatibility: Python 3.13+ and git. Windows-safe checker is scripts/check_diff.py.
metadata:
  author: coding-agent
  version: "1.7.1"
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
    Fork of iCodeCraft kill-slop (MIT). House Python checker replaces bash
    check-diff.sh so Windows/pwsh is first-class. Empty/unreadable scans fail
    (unknown ≠ zero). Not merged with a prose-editing pass: this one is code-diff only. Agent-callable.
  upstream_not_adopted:
    bash-checker: Windows agents cannot run check-diff.sh as the default path
    writing-pass-merge: this is code-diff slop, not a prose-editing pass
---

# Kill slop

Keep the diff focused on the requested behavior. Leave unrelated repository cleanup outside this task.

## Dead code

Delete only code proven dead: no hit from `git grep -n --untracked` (or `rg -F --hidden --no-ignore-vcs -g '!.git'`) across the repo, config, `.github/`, entrypoints and registrations, and the tests stay green after the deletion. That caller search is the proof. The project's own checker (unused-import/variable lint rules, `vulture`, `knip`, a compiler's `noUnused*` flags) may nominate candidates but is not required and never authorizes "delete everything flagged"; use the project's declared tooling, never a `uvx`/`npx`/`dlx` stand-in. A candidate you cannot prove stays, and the gap is reported as UNVERIFIED: unknown is never treated as dead. Go repo-wide only on an explicit "remove dead code" request.

- Check before deleting: dynamic dispatch/reflection (`getattr`, registries, plugin entry points), CLI/HTTP route registration, pytest fixtures/conftest, `__all__`/public re-exports, framework hooks/templates/serialization/ORM fields, and any installed or vendored payload that a generator or installer owns.
- Consolidate a versioned sibling (`x_v2`, `-new`, `-final`) only after proving it has no remaining consumer or external contract (API path, schema, migration, model ID, release).
- Removing a path takes what only it used: its flags, modes, aliases, fallbacks, state, permissions and config. Verify the surviving flow, including what the deleted path assumed about navigation, permissions or persisted data.

## Design questions

Use callers to decide whether a wrapper earns its place and `codebase-design` for a real boundary decision. Apply the same deletion proof to the result.

## User intent wins

Honor explicit requests for more structure. Otherwise prefer the minimum.

## File shape

Edit the existing owner. Split only when your change worsens an existing navigation or mixed-concern problem, the extracted unit is cohesive and it fits a local pattern. Cohesion alone never justifies a split.

## Diff against the asked result

Justify extra files or helpers by the problem they solve. There is no fixed file budget.

### Checker (diagnostic, no veto)

The bundled checker is optional diagnosis, never a gate. Read `scripts/check_diff.py` for flags. `OVER_BUDGET` is information and exits 0; it does not forbid finishing. `SKIP` / `EMPTY_SCAN` means the scan failed and exits 1 — report that, do not treat unknown as clean.

```text
python -X utf8 <path-to-this-skill>/scripts/check_diff.py
python -X utf8 <path-to-this-skill>/scripts/check_diff.py --base HEAD
```

## Output

If the request was ambiguous, say what you skipped.

## Attribution

Adapted from [iCodeCraft/anti-slop](https://github.com/iCodeCraft/anti-slop) (MIT), skill `kill-slop`.
