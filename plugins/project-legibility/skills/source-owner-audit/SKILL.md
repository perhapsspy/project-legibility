---
name: source-owner-audit
description: "Use for read-only investigations of current source of truth, direct consumers, ownership, or parity with an authoritative source. Skip ordinary source discovery while implementing, designing or reviewing."
---

# Source Owner Audit

Answer which source actually owns a fact, rule, decision or behavior and which current consumers depend on it. Do not confuse an intended design, generated copy or available API with the active owner.

Trace the supported entry, relevant configuration or call path to the producing source and returned or observed result. Compare the proposed or derived surface with that owner where asked. Distinguish current owner from router, derived cache, generated copy, legacy/compatibility and evidence-only surfaces; separate code authority, product intent and deployment state if they differ.

For parity, examine the material contract, including its qualifiers, inputs, permissions, lifecycle and actual consumer behavior. An omitted field in a projection does not alone prove a contract gap. An existing capability does not establish product approval or current use. Inspect only the relevant direct dependencies; widen when the evidence requires it.

Report the practical answer, sources, confirmed differences and unresolved evidence or decision. State unverified execution rather than treating source code as operational proof. Make recommendations only within the request; route any approved change to its owning workflow. A read-only audit does not authorize edits, migration or deployment.
