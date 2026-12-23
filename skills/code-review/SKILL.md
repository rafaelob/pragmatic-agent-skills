---
name: code-review
description: "Use when asked to review a diff, PR or uncommitted change for correctness and regressions. Not OWASP/authz -> security-review. Not deleting extras -> kill-slop."
license: Apache-2.0
metadata:
  tags:
  - code-quality
  - code-review
  - pr-review
  - pull-request
  - quality-gate
  - severity-scoring
  - standards-compliance
  - architecture-review
  - commit-hygiene
  - user_level:advanced
  version: "2.5.2"
  author: rafael
  category: code-quality
  subcategory: quality-validation
  vendor: universal
  short-description: Evidence-based PR and code review, findings split into defect, hypothesis and preference
  audience: developer
  output_format: markdown
  modality: text
  coding_agent: true
  replaces: pr-reviewer
  lifecycle: active
  upstream: https://github.com/mattpocock/skills
  upstream_author: Matt Pocock
  adaptation_summary: 'Partial graft, not a fork of the upstream skill: from skills/engineering/code-review/SKILL.md
    at c0d6901 (2026-08-06) this skill keeps the Spec vs Standards finding tags and the Fowler smell
    baseline in references/CODE_REVIEW_CHECKLIST.md. Everything else is house text. The upstream MIT
    text ships as LICENSE-mattpocock-skills.txt; the skill as a whole is Apache-2.0.'
---

# Review the change, not your preferred rewrite

Read the request, diff, affected contracts and available test evidence. Focus on behavior, safety, compatibility and maintenance problems introduced or exposed by this change. Identify requested behavior missing from the diff, even when the implemented code is correct. Review the actual candidate including relevant uncommitted changes; a HEAD label alone does not identify a dirty tree.

For a finding, explain the location, plausible input or call path, incorrect result and why it matters. Separate a demonstrated defect, a hypothesis needing a check and an optional preference. No minimum finding count; at most five preferences (style nits). One fix round: after the fixes, re-check only the findings you raised, without opening a new review. Do not reject a correct idiomatic design because another design is fashionable.

## Review tests for information
Ask what failure each new test detects, whether it exercises production behavior, and whether its expected result is independent. Flag brittle snapshots, mock-only assertions, exact incidental wording, duplicate layers and unchanged trivial wrappers when they add no distinct protection. Do not demand another test merely because a file changed or a percentage dropped; preserve any genuinely required threshold until its owner changes it.

Request a targeted additional check only for a concrete uncovered risk. Evidence from a different environment cannot prove that environment's integration.

Lead with the verdict and the material findings, then the limits: what you read and what you could not (an unreadable diff, tests not run, a branch that moved), each marked UNVERIFIED. A task or environment problem (a missing base, a diff that does not match its description, a tree you did not make dirty) is reported, not guessed around. For a change at a security boundary (authentication, authorization, input handling, secrets), ask whether it stops the case it must stop (an unauthorized caller, hostile input, a leaked value) on the real path; depth belongs to `security-review`. A large diff may be split by surface among readers when the runtime offers them; whoever reports answers for each finding and re-checks it against the code. A read-only review does not authorize edits, CI changes or remote scans. A review report is not a replacement for the project's release decision.

Report findings in the format the request asks for. [A finding example](assets/finding-example.md) and `assets/pr_review_template.md` are optional shapes; `references/CODE_REVIEW_CHECKLIST.md` is an optional Fowler smell baseline, consulted only when the change suggests one. For a defect whose cause the review can only suspect, use `diagnosing-bugs`; for proving the change is reachable end to end, use `layered-testing-executor`.

When a change moves a check out of a lock or transaction, confirm each precondition it relied on is re-verified under that lock: a path, link, copy or claim can change in the gap.

When you receive review feedback, verify it against the actual code before accepting it: confirm the cited location and the claimed behavior, and answer or decline a suggestion the code contradicts.
