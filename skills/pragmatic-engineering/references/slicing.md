# Slicing a mission

- Express the next slice as a result its consumer can see, not a list of layers. The consumer may be a person, an API client, a worker or a library caller; an API-only slice is complete only when that API is the agreed product, and a UI feature is not complete because its API exists.
- Name the real entry point and the observable result of each slice. A learning spike, an implemented slice and the requested outcome are three different states; report a delivered slice as a slice.
- The map is the repo's one declared tracker item, with native sub-issues where the tracker has them. A local plan file or PRD exists only when the user asks for one, and then it is the deliverable. A clear low-risk edit needs a short execution sequence, not a plan.
- Never shrink the requested outcome to fit the session: when room runs out, record the verified state and the next action in the tracker item and stop.
- Decide reversible details yourself; when only the user can settle something, ask with your recommendation and pause only the work that depends on it.
- Pair or hand to a specialist only when risk, unfamiliarity or independent work pays for it. Name who writes and who challenges the diff, and hand over write ownership explicitly. A reviewer does not take quality responsibility from the implementer.
- Urgency shrinks the batch and the optional work, never the required acceptance. Done means the acceptance was observed on the real path at the version delivered; say whether the work is local, committed, pushed, merged or deployed.
- Put real bottlenecks in the existing tracker; add no velocity dashboard, sprint ledger or retrospective ritual.

Optional note for an item that has no useful format yet (omit what does not apply):

**Outcome:** what the consumer can do after this slice. **Scope:** what must remain true; the rest of the original scope is not silently dropped. **Next step:** the smallest step that resolves the current uncertainty. **Proof:** the existing check to reuse, or the uncovered failure to test. **Result:** what was observed and the material gap left.
