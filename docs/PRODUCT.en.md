# Project Legibility Product Contract

[한국어](PRODUCT.md)

This document defines Project Legibility's product promise and skill composition.

## Product promise

Project Legibility helps projects remain understandable, reviewable, and changeable as agent-produced changes accumulate quickly. It connects code structure, decision criteria, and durable working context to the work that needs them so the project can keep absorbing change.

## Supported clients

The same skill snapshots support Codex and Claude Code. A root Agent Plugins manifest owns plugin identity and version; generated client manifests adapt installation metadata. Clients select skills using available names and metadata or explicit invocation. Package and client-loading checks establish compatibility; model selection and task outcomes need their own evidence.

## Skill composition and selection

| Role | Skills | Participation and responsibility |
|---|---|---|
| Core practices | `structure-first`, `project-context` | `structure-first` keeps changes that create or reshape flow, state, responsibility, composition, or boundary contracts readable and verifiable. When one settled domain meaning has a material risk of drifting across representations, it also keeps interpretation ownership and allowed projection or compatibility-translation boundaries in that structural contract. `project-context` carries working context across sessions or agents when continuity is needed. |
| Purpose-driven design and review | `design-review` | Choose a materially open direction or review whether code, a plan, a design, or a result serves its original purpose. Preserve adopted decisions and authority, and judge omissions and excess using evidence, counterexamples and the affected use. Skip ordinary execution or minor edits. |
| Test design and pruning | `test-design` | When designing or pruning tests, place necessary regression evidence at the narrowest reliable boundary and remove tests without useful signal. It does not participate in routine implementation or test execution. |
| Specialists | `source-audit`, `interactive-state-flow`, `tighten-docs`, `agents-md-editor` | Each owns the specific problem covered by its canonical trigger. `source-audit` handles a distinct read-only investigation of the current authoritative source and direct consumers. `tighten-docs` participates in drafting, editing, and reviewing human-authored documentation where clear, accurate, complete and proportionate reader understanding or action matters, including overviews, explanations, reports, operational and technical documents, and substantive documentation accompanying implementation. Small wording changes stay small. It removes rejected decisions instead of preserving them as negation, contrast, or warnings, and does not decide unresolved product, policy, design, or implementation meaning. |
| Work tracking | [`project-tracking`](https://github.com/perhapsspy/project-tracking) | Align tracked starts, resumptions, handoffs, completion and verified evidence with the existing issues and board. Works for single or multiple sessions without a supervisor; excludes untracked small edits and status-only questions. `project-context` owns durable work context and `agent-cost-efficiency` owns execution cost. |
| Optional helpers | `agent-cost-efficiency`, `project-context-migration` | `agent-cost-efficiency` reduces avoidable token, time, and tool-execution cost in agent work while preserving required verification and result quality. It participates automatically when broad or unpredictable output, costly execution/retry loops and progress observation even with small output, browser loops, costly or repeated delegation, or repeated compaction create clear excess-cost risk. `project-context-migration` owns migration of existing working context. |

## Common selection principles

- Users ask for work normally, and the coding agent selects skills that match the problems evident in the request.
- A selected skill performs its own responsibility and hands off to or works with another skill only when an adjacent problem actually appears.

## Composition changes

Add a skill when it fills a role the current composition does not cover, its selection boundary with adjacent skills is clear, and canonical validation plus representative invocation cases are ready for the maintainer to approve its product role and invocation boundary. Review the published composition when evidence shows a severe failure, repeated selection confusion, or role duplication without distinct value.

Each canonical `SKILL.md` owns that skill's meaning, triggers, and workflow. This document owns skill addition or removal and product-level role relationships.
