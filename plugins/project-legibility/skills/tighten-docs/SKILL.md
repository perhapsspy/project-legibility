---
name: tighten-docs
description: "Draft, edit or review human-authored documentation whose usefulness depends on clear, accurate, complete and proportionate reader understanding or action, including substantive documentation delivered as part of another task. Skip isolated wording or mechanical value edits, generated artifacts, append-only history, pure translation, unresolved design decisions and always-read instruction design."
---

# Tighten Docs

Make the selected documentation a coherent current version that serves its intended reader. Apply from first draft through review, including meaningful documentation changes accompanying implementation; do not impose a universal review gate.

## Scope and meaning

- Identify the document's purpose, audience, what readers need to understand or do, and the claims it owns. Respect the requested surface and permission: review is read-only; editing changes only the relevant selected surface. Create, move or delete documents only when justified. Keep isolated wording or mechanical corrections local.
- Follow user and repository instructions, the document's format contract, verified source evidence, then these general principles. Preserve facts, commitments, names, identifiers, paths, protocol terms, constraints, dates and adopted decisions. Distinguish confirmed state, proposals, assumptions and unknowns. A draft is not a decision. Route unresolved product, policy, implementation or source-authority questions to their owners; ask only for a necessary dependency.

## Reader-centered composition

- Establish the whole message before polishing sentences. Lead with the subject, purpose and most consequential information for the reader. Cover the material parts of the subject in proportion to their importance. Check for omissions, misleading emphasis, unsupported generalizations and overrepresentation of the latest change or available evidence. A correct detail can still mislead when it dominates the whole.
- Choose an information structure appropriate to the document's purpose, not a fixed template. Use meaningful headings, direct sentences, consistent terminology and parallel descriptions. Make relationships, scope, tradeoffs and distinctions visible. Use lists, tables, examples or diagrams where they improve comprehension or use; do not add them or explanatory text as decoration. Keep density proportional to the reader's knowledge and task. Use the requested prose language and preserve literal identifiers.
- In an entrypoint or overview, convey durable purpose, major capabilities and the practical starting point; send details to their owners. In explanatory material, make the relationships, relevant context and limitations understandable. In a report, lead with supported results and implications, with evidence and unresolved matters clearly distinguished; do not turn internal review steps into findings. In a guide or reference, give the actual supported usage and relevant constraints, not a history of implementation attempts.
- Apply a feature or policy change where it alters the reader's understanding or action. Do not turn a stable overview into a changelog. Do not rebuild unrelated sections just because a small change is convenient.

## Current canon and ownership

- Apply latest corrections to final prose. Remove rejected, stale, duplicate, defensive and edit-history material with no current purpose. Search the selected current scope for discarded decisions' names, aliases, dependent reasons, negations, caveats and fallbacks. If that decision had never existed, would a reader need the statement to understand, act correctly or stay safe? If not, delete it. Keep genuine history, safety, compatibility and decision-rationale evidence at its actual owner; retain active exclusions and duties.
- Keep each current rule, claim or contract at its authoritative document. Entrypoints and routers direct readers to it; they need not repeat detail. Distinguish current canon from evidence, history, drafts and backlog. Split only when reader purposes or change responsibilities are independently useful. Preserve native forms, useful links and coordinated edits. Do not rewrite append-only logs for style.
- For operational runbooks preserve applicable preconditions, supported actions, stop/approval boundaries, observable verification, rollback and recovery. Do not invent missing policy or procedures.

## Verify and finish

Reread the final document as its intended reader, against the whole subject and governing source, not just the modified fragment. Check whether important claims, examples, counts, names, links, commands and coverage are accurate and usable; use existing verification or the smallest necessary check. Check companion documents and language pairs when the change actually affects them, not as an unrelated expansion. Distinguish evidence from inference and unresolved gaps. In review, report material issues with evidence, effect and correction; in authorized edits, fix them in place and verify the resulting reader path. Do not create additional reports, task records or processes unless requested or required by the owning workflow.
