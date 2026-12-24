---
name: diagnosing-bugs
description: "Use when something crashes, fails intermittently, returns the wrong result or becomes slow and the cause is unknown. Not proving a seam is wired -> layered-testing-executor."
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
  version: "1.6.2"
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

Read the actual error, reported scenario and affected revision/configuration. Inspect relevant logs without exposing secrets or personal data. Reduce the symptom to a small repeatable check on the boundary that can reproduce it. A health check or import failure is not a reproduction of a wrong business result.

Form a hypothesis with a predicted observation. Choose the next inspection or experiment that distinguishes plausible causes; do not change several unrelated things or rerun the same failing command without changing the hypothesis. Use a controlled schedule for a suspected race and representative measurement for a performance defect, rather than arbitrary sleeps or speculative optimization. For slowness, fix the number to reach (the user's, or the baseline before the regression, never an invented one) and the command that measures it; change one thing, measure again, and stop when it is reached or the remainder is explained.

## Useful regression
When the defect is reproducible, strengthen the existing behavioral test that should have caught it and verify that it fails for the defect and passes after correction. Add a new test only when no existing test can be made sensitive to it: a regression test without a genuine gap in behavior coverage is noise. Avoid duplicating the same assertion across unit, service and browser layers unless each exposes a distinct failure boundary. Read `references/LOOP_TAXONOMY.md` only when the way to reproduce is unclear.

If reproduction is unavailable, continue useful permitted static investigation and report the limit. Static reasoning can demonstrate some defects, but it does not demonstrate runtime recovery. Do not manufacture a failing test unrelated to the symptom or claim a runtime fix from a plausible patch alone.

After the correction, check the original scenario and directly related risk, then run applicable project gates. Search for siblings only when the same causal mechanism plausibly applies. Remove owned temporary instrumentation; retain the regression and a brief explanation in the current work item. Do not turn every bug into a whole-repository audit. Independent read-only evidence gathering (logs of several services, bisect candidates) may go to helpers when the runtime offers them; the hypothesis and the single-cause conclusion stay with you. Report the cause with the observation that discriminates it, the fix and its regression, and what was not reproduced; a cause held only by reasoning is marked UNVERIFIED.

When the cause is already established, skip diagnosis and go straight to `tdd`; for a Windows-only path, quoting or encoding failure, use `windows-shell-interop`.
