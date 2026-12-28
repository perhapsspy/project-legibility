---
name: test-design
description: Use when asked to design or write tests, prune or replace existing tests, or decide where automated checks should run. Remove tests with no distinct value and keep the cheapest reliable check for meaningful regressions. Skip routine test runs and ordinary implementation that does not need a test-design decision.
---

# Test Design

Keep tests that catch meaningful regressions. Remove the rest rather than moving them to a different runner.

## Choose what to prove

Before implementing, decide how to verify the supported behavior, who relies on it, and one plausible failure that matters. For one-off or exploratory work, prefer direct execution and inspection when sufficient; preserve required gates. Check existing tests before adding a case. Add an automated check only when it protects a meaningful regression not already covered.

Exercise the narrowest stable boundary that can actually fail for that regression. Test a policy at its owning unit, wiring at the wired boundary, and a user interaction or rendered result only when narrower checks cannot expose its failure. Verify our contract with a dependency rather than the dependency itself; use the real dependency in a safe test environment when its semantics are central to the contract.

## Cut existing tests

During a pruning task, actively look for stale expectations, assertions coupled to implementation, coverage with no supported behavior, and repeated protection against the same failure. Check whether a cheaper existing test would fail for the same plausible regression; matching names, coverage lines, or green runs are not enough.

- **Delete** tests with no distinct useful signal when edits are authorized. Delete obsolete fixtures or helpers only if nothing still uses them. Do not preserve noise by reclassifying or skipping it.
- **Replace or merge** when a test mixes a meaningful assertion with noise, or a narrower test can retain its unique signal. Keep the useful protection before removing the original.
- **Keep** a distinct consequential check at the boundary that owns it. A browser test that merely repeats a logic check can go; a check that catches a route wrongly bypassing the correct handler cannot be replaced by testing that handler alone.
- **Relocate** a useful check only if its cost or environment warrants a different gate. Preserve repository-required gates and verify that the chosen local, PR, or release command still discovers it. Do not silently weaken a required gate.

## Verify the change

Use a targeted check of the remaining or replacement behavior; if equivalence is uncertain, try a focused counterexample or regression reproduction. Treat required but unverified coverage as open, not as preserved. When the goal is faster CI, measure the comparable workflow's critical path and runner use, not test count alone. Report the material removals or replacements, what still catches the important failure, and what remains unverified.
