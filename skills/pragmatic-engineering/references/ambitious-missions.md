# Ambitious missions

Challenge the whole path, not just the slowest-looking component. Don't promise a multiplier. Ask what would have to change for the user to get a meaningfully better result.

1. **Measure the finish line.** Time from a real start to a usable result on a representative workload. Record the end-to-end baseline and enough stage timings to locate the wait. Say what cannot regress, including correctness, privacy and the user-visible contract. If the baseline is missing, measure it before claiming a gain.
2. **Make the explanations compete.** Put two or three plausible bottlenecks against the measurements. Separate hard limits you can show, inherited assumptions you can challenge, and gaps where you cannot yet tell. Ask whether a whole step can disappear or run off the critical path, not just how to make it faster.
3. **Try the cheapest thing that can prove you wrong.** Say what result would change the decision, then run the smallest reversible experiment that could produce it. Compare the same workload at the same boundary. Stop when the evidence settles the choice, the effect is indistinguishable from noise, or a safeguard fails. Record the evidence, decision and next useful action in the existing issue.

Cut duplicate work, tests or gates only when the surviving check protects the same behavior and catches a known violating case. Keep required protections intact. Turn a family of regressions into a property test that fails against a known-bad version. Use a scoped proof or counterexample search only when the invariant matters and simpler checks cannot give enough confidence. State the limits of what you checked.

## Examples

- **Legal search: full text that can actually be found.** On a fixed batch, measure from collection to an authorized search returning the right decision, full text and source. Time fetching, extraction and index visibility separately. If extraction finishes quickly but text waits to be indexed, test smaller indexing batches before rewriting the extractor. Check the same search after a retry: no duplicates, missing text or disclosure beyond the caller's access.
- **A slow review screen.** Time to the first usable row and to the complete result. Use a trace to distinguish serial requests, render work and a screen that waits for optional detail. If optional detail is holding the list, defer it and measure again. A spinner is not usable content; the final data must remain correct, and an obsolete response must not overwrite the current result.
- **Not this: a known single-field validation bug.** Fix it and run the targeted regression. No benchmark campaign, rewrite or new gate.
