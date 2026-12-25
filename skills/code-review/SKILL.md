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
  version: "2.5.3"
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

Read the request, the actual candidate (relevant uncommitted changes included; a HEAD label does not identify a dirty tree), the affected contracts and the test evidence. Look for wrong behavior, safety, compatibility and maintenance problems this change introduces or exposes, and for requested behavior missing from the diff.

- **A finding** names the location, a plausible input or call path, the incorrect result and why it matters. Keep apart a demonstrated defect, a hypothesis that needs a check and an optional preference. No minimum count; at most five preferences. Do not reject a correct idiomatic design because another is fashionable.
- **Tests:** ask which failure each new test detects, whether it runs production behavior and whether its expected result is independent. Flag brittle snapshots, mock-only assertions, incidental wording and duplicate layers. Do not demand a test because a file changed or a percentage dropped, and keep a genuinely required threshold until its owner changes it. Ask for one more check only for a concrete uncovered risk.
- **Security boundary** (authentication, authorization, input handling, secrets): does it stop the case it must stop, an unauthorized caller, hostile input or a leaked value, on the real path? Depth belongs to `security-review`.
- **A check moved out of a lock or transaction:** each precondition it relied on is verified again under that lock, because a path, link, copy or claim can change in the gap.
- **One fix round:** after the fixes, re-check only the findings you raised.

## Report
Lead with the verdict and the material findings, in the format the request asks for, then the limits: what you read and what you could not (an unreadable diff, tests not run, a branch that moved), each marked UNVERIFIED. A missing base, a diff that does not match its description or a tree you did not make dirty is reported, not guessed around. Readers may split a large diff by surface; whoever reports re-checks each finding against the code. A read-only review authorizes no edits, CI changes or remote scans, and does not replace the project's release decision.

When you receive review feedback, confirm the cited location and behavior in the code before you accept it; answer or decline a suggestion the code contradicts.

Optional shapes: [a finding example](assets/finding-example.md), `assets/pr_review_template.md`, and the smell baseline `references/CODE_REVIEW_CHECKLIST.md` when the change suggests one. For a cause you can only suspect, use `diagnosing-bugs`; to prove the change is reachable end to end, `layered-testing-executor`.
