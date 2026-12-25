---
name: diagnosing-bugs
description: "Use when something crashes, fails intermittently, returns the wrong result or becomes slow and the cause is unknown."
license: Apache-2.0
metadata:
  tags:
  - debugging
  - bug-diagnosis
  - feedback-loop
  - root-cause-analysis
  - regression
  - code-quality
  - user_level:intermediate
  version: "1.6.3"
  author: coding-agent
  category: code-quality
  subcategory: analysis
  vendor: universal
  lifecycle: active
  coding_agent: true
  audience: developer
  output_format: markdown
  modality: text
  freshness: 2026-08
  upstream: https://github.com/mattpocock/skills
  upstream_mode: adapted
  upstream_baseline_commit: f3fc5632f401156837ee3872f14fe33ccf1024ea
  upstream_baseline_date: 2026-10-24
  upstream_author: Matt Pocock
  upstream_path: skills/engineering/diagnosing-bugs/SKILL.md
  adaptation_summary: 'Adopted 1dab982: Phase 6 no longer hands off to a
    user-invoked sibling. House HITL is Python, not bash. Redact section is
    ours-plus-upstream. Loop taxonomy and completion-gate wording stay house. The slowness
    sentence is house text.'
  upstream_not_adopted:
    em-dash-sweep: Cosmetic 3216582; house keeps existing punctuation.
    Skill-tool phrasing: House names sibling skills in catalog kebab-case, never
      "call the Skill tool".
    "Ways to construct one, in roughly this order": >-
      The active workflow intentionally groups the upstream ten loop choices into
      four selection buckets in `### Choose one feedback loop`; complete ordered
      setup guidance remains in `references/LOOP_TAXONOMY.md`, and the Python HITL
      implementation is `scripts/hitl_loop_template.py`.
---

# Diagnose by discriminating evidence

1. **Reproduce.** Read the actual error, the reported scenario and the affected revision and configuration; inspect logs without exposing secrets or personal data. Reduce the symptom to a small repeatable check at the boundary that shows it. A health check or an import failure does not reproduce a wrong business result. Read `references/LOOP_TAXONOMY.md` only when the way to reproduce is unclear.
2. **Form a hypothesis with a predicted observation**, and run the experiment that separates the plausible causes. Never change several unrelated things at once, or rerun a failing command under the same hypothesis. A suspected race needs a controlled schedule, not a sleep.
3. **For slowness**, fix the number to reach (the user's, or the baseline before the regression, never an invented one) and the command that measures it. Change one thing, measure again, and stop when it is reached or the rest is explained.
4. **Fix the cause**, then check the original scenario and the directly related risk. Look for siblings only where the same mechanism applies; a bug is not a repository audit.
5. **Leave one regression.** Strengthen the existing test that should have caught it, and see it fail for the defect and pass after the fix. Add a new test only when no existing one can be made sensitive to it, and never replay one assertion at every layer.

When you cannot reproduce, continue the static investigation and report the limit. Reasoning can show a defect; it does not show runtime recovery. Never manufacture a failing test unrelated to the symptom.

Helpers may gather read-only evidence (logs of several services, bisect candidates); the hypothesis and the conclusion stay with you. Remove your temporary instrumentation. Report the cause with the observation that separates it from the others, the fix and its regression, and what was not reproduced; a cause held only by reasoning is UNVERIFIED.

When the cause is already established, go straight to `tdd`. For a Windows path, quoting or encoding failure, use `windows-shell-interop`.
