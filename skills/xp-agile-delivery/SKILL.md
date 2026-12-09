---
name: xp-agile-delivery
description: "Use when a story moves from ready to in-progress, or a mission needs slicing. Larger missions: sub-issues in the tracker. Test layers -> layered-testing-executor. Trade-offs -> pragmatic-engineering"
license: Apache-2.0
metadata:
  author: rafael
  version: "1.7.0"
  category: process-automation
  subcategory: sop-workflows
  tags:
  - xp
  - agile
  - tdd
  - ci
  - invest
  - user-stories
  - acceptance-criteria
  - coding_agent
  - delivery
  vendor: universal
  short-description: XP values, vertical slices, pairing and risk-sized feedback
  audience: developer
  output_format: markdown
  modality: text
  coding_agent: true
  lifecycle: active
---

# XP delivery with useful feedback

## Start with a usable result
Read the request, current acceptance and work authority. Express the next slice as a consumer-visible result, not a list of layers. The consumer may be a person, API client, worker or library caller. An API-only delivery is legitimate when that API is the agreed product; a UI feature is not complete merely because its API exists.

Resolve nonblocking uncertainty during the task instead of requiring another discovery document. Decide reversible details yourself; when only the user can settle something, ask with your recommendation and pause only the work that depends on it. Trade-off or over-engineering doubt -> `pragmatic-engineering`.

## Slice into the tracker item, never into a plan file
When the mission is larger than one slice, cut it before writing code: name the real entry point and observable result of each slice, and keep a learning spike, an implemented slice and the full requested outcome as three distinct states. The map is the repo's one declared tracker item, with native blocked sub-issues when the tracker supports them (operating rules §5); a local plan file or PRD exists only when the user explicitly asks for one, and then it is the deliverable. Update it when learning changes the next decision, not after every keystroke. A clear low-risk edit needs a short execution sequence, not a plan at all. Never shrink the requested outcome to fit the session: when room runs out, record the verified state and the next action in the tracker item and stop, and report a delivered slice as a slice.

## Build, test and integrate
Drive new behavior through `tdd`. Prefer extending an existing meaningful test over creating an overlapping suite. Which layers to run belongs to `layered-testing-executor`.

## Collaborate without manufacturing handoffs
Use a specialist when risk, unfamiliarity or independent work justifies the cost. When pairing, name a driver who writes and a navigator who challenges the diff; hand over write ownership explicitly when switching. A reviewer does not take quality responsibility away from the implementer. Do not force a pair, rotation ceremony or approval chain for every task.

Urgency reduces batch size and optional work, not required acceptance. A deployment-ready change and a deployed feature are different states. Done means the acceptance was observed on the real path at the version delivered; report the outcome first and say whether the work is local, committed, pushed, merged or deployed, since each is a different claim.

Capture real bottlenecks in the existing tracker; add no velocity dashboard, sprint ledger or retrospective ritual by default.

Read [XP choices](references/xp-choices.md) for a concrete trade-off between testing, pairing, integration and cadence. Read [the XP & Agile guide](references/XP_AGILE_GUIDE.md) for practice tables and story-splitting patterns when a concrete example is needed beyond this skill's principles.

Use [the optional slice note](assets/slice-note.md) only when the existing work item lacks a useful format.
