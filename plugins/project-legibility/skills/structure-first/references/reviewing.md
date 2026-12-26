# Reviewing Across Owners

Use for a requested bug review spanning several responsible units or composed contracts. Focused local reviews use the ordinary trace.

Work from the original contract and any supplied time or execution budget. Include setup, checks, challenge and reporting in that budget; reserve enough time to integrate results. Do not invent a time limit, fixed phase percentages or a separate deliverable merely to follow a procedure. Keep existing evidence and unresolved material questions in the current report or temporary notes; no new repo files for a read-only review unless requested.

## Investigate material obligations

- Pick a promised outcome and trace its actual guards, state and source facts across the supported entries. Locate the decisions, writers, effects and public results, including read-only results that can be suppressed. Preserve the exact conditions and logical direction of the contract.
- Work backward from a disputed outcome to the assignments and transformations that produce the evidence used by the consumer. Field names, successful writes, present guards or a correct response to seeded data do not establish those derivations. Where state persists, follow write, preserve and clear paths through a supported history, including unfinished or failed earlier work.
- Attempt the smallest reachable counterexample: a result without its required justification or a required result suppressed despite qualifying facts. Establish the qualifying source facts and required result in the baseline; keep the relevant conditions fixed, vary the implicated boundary and exercise the same consumer from equivalent state. Compare the still-required result, not whole-output equality. A failure of a condition that is required for validity need not preserve that result.
- Use an appropriate safe focused probe or decisive source comparison. Reuse supported seeds and verified evidence when the production of the fact is not disputed. Apply [Verification](verification.md) when the derivation is disputed. Do not invent a larger fixture or repeat a proven result in lieu of checking the actual relation.

## Challenge and integrate

Return to the original contract, including outcomes not covered by the initial findings. Test claims and dismissals against their precise conditions and witness inputs. For comparable risk, favor an unexamined relationship or unresolved material question over enlarging an established finding. Investigate and challenge iteratively as the evidence changes; finding another bug alone does not prove the rest conforms.

Record what each source comparison or executed witness establishes, along with distinct unresolved questions, concrete blockers and next checks. Failed or partial checks do not resolve those questions. Preserve useful evidence rather than repeating it. Before starting another probe, ensure execution, inspection and integration can fit the remaining user-supplied budget. When no material deciding step fits, finish with the verified findings and limitations, without claiming exhaustive conformance or waiving required checks. Keep temporary notes temporary.
