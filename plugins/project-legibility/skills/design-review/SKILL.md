---
name: design-review
description: "Use to choose or reassess a materially open product or implementation direction, or review a plan, code, PR, design, or result against its purpose. Skip settled execution, standalone source lookup, and ordinary edits."
---

# Design and Review

Judge a decision or result by the purpose it serves. Keep accepted decisions and constraints; do not reopen them just because a simpler implementation exists.

- Recover the original request, latest corrections, adopted decisions, current source and relevant evidence. Distinguish confirmed requirements from inference, existing behavior, proposals and open choices. A review or draft is not approval. An unclear fact is not permission to make a new product decision.
- For an open choice, compare only approaches that materially change the outcome, ownership, public contract, lifecycle, cost or accepted risk. Prefer the simplest sufficient direction. Keep an already suitable direction; do not invent alternatives or stages to justify a design exercise. For a review, evaluate purpose fulfillment, missing behavior and unnecessary complexity, including whether the user can actually use the result.
- Trace the affected use from a real supported entry to the relevant decision, state change, effect or result. Check the authoritative source and downstream consumers; a successful isolated check, shorter code or a generated artifact is not proof of the requested outcome. Use source-audit for a distinct source/ownership investigation and structure-first for a concrete implementation-boundary problem, not as obligatory extra passes.
- Challenge material claims with plausible counterexamples, changed conditions and simpler explanations. Reuse trustworthy evidence if it covers the same revision, conditions and criterion; otherwise perform the smallest decisive safe check. Separate observed behavior, inference and remaining uncertainty. Do not claim a cause from correlation or make unnecessary tests, documentation, policies or abstractions.
- When a consequential conclusion depends on a reported metric, verify what was counted and the measurement scope against the source or raw evidence; do not elevate a worklog label or an author’s summary into independently verified performance. If measurement provenance is missing, retain it as a reported observation and name the smallest necessary check.
- For a design request, give the chosen direction, relevant constraints, real open decisions and how to realize and verify it. For a review, lead with consequential findings, evidence and the smallest useful correction; say when no material issue was found. A review-only request ends with diagnosis. For approved implementation, continue independent work and verify the affected outcome; pause only a genuine decision or authorization dependency.

Use labels or extra review passes only when they help the reader or change the conclusion. Keep the answer proportional to the task.
