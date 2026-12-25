---
name: testing-e2e-playwright
description: "Use when writing, fixing or de-flaking a Playwright/e2e browser test: fixtures, locators, waits, user-visible assertions. Not the pre-delivery UI pass."
license: Apache-2.0
metadata:
  author: coding-agent
  version: 1.6.1
  category: code-quality
  subcategory: quality-validation
  vendor: universal
  lifecycle: active
  coding_agent: true
  tags:
  - testing
  - e2e
  - playwright
  - user_level:intermediate
  audience: developer
  output_format: markdown
  modality: text
---

# Browser tests with a distinct purpose

Name the user journey. When a cheaper layer can prove it, use `layered-testing-executor`; calculation permutations stay in domain tests. Read the installed runner, its configuration and the existing tests, and extend a journey before adding one.

- **Drive what the user sees.** Role and label locators, real interactions, an assertion on a user-observable result or a durable effect. No selectors tied to DOM structure and no fixed waits: use the runner's own waiting assertions.
- **Isolate.** Own data and authorization fixtures, set up through the API or a fixture, without bypassing the behavior under test. Control time and nondeterministic boundaries. A simulated provider proves the UI reaction, not the connection. No paid generation, real messaging or production mutation without authorization.
- **Pick the risky scenario**, not the easiest: realistic data volume, a failure or recovery branch, a permission edge when they apply.
- **Start the app on `127.0.0.1`** and stop only what you launched. `scripts/with_server.py` (`--help` first) starts servers, waits until each answers, runs a command and cleans up; exit 3 means a port is taken, 4 that a server died before it was ready.
- **A pass after a retry is flaky evidence.** Look at fixture isolation, timing and the system before raising a retry or a timeout. Quarantine only with a stated gap, an owner and a way back.
- **Zero collected tests, old assets or a missing dependency prove nothing.** Report the journey as **UNVERIFIED** instead of loosening the assertion or skipping it.

Run the journeys the change touches; more browsers or the full matrix only for a changed global component, a browser-specific defect or a required gate. Report the command with the runner's report or trace, so another person can rerun it. Traces, screenshots and videos can hold tokens and personal data: redact them or leave them out.

Read `references/PLAYWRIGHT_PATTERNS.md` for selector, fixture, network, visual-regression and server code, and `references/DOC_LINKS.md` for the official pages. The pre-delivery pass over a changed screen is a separate gate: do not stretch a test to stand in for it.
