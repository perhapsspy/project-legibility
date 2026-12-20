# Project Legibility Product Contract

[한국어](PRODUCT.md)

This document defines Project Legibility's product promise and skill composition.

## Product promise

Project Legibility helps projects remain understandable, reviewable, and changeable as agent-produced changes accumulate quickly. It connects code structure, decision criteria, and durable working context to the work that needs them so the project can keep absorbing change.

## Supported clients

The same skill snapshots support Codex and Claude Code. A root Agent Plugins manifest owns plugin identity and version; generated client manifests adapt installation metadata. Each client selects skills from the shared descriptions. Package and client-loading checks establish compatibility; model selection and task outcomes need their own evidence.

## Skill composition and selection

| Role | Skills | Participation and responsibility |
|---|---|---|
| Core practices | `structure-first`, `project-context` | `structure-first` keeps changes that create or reshape flow, state, responsibility, composition, or boundary contracts readable and verifiable. When one settled domain meaning has a material risk of drifting across representations, it also keeps interpretation ownership and allowed projection or compatibility-translation boundaries in that structural contract. `project-context` carries working context across sessions or agents when continuity is needed. |
| Purpose-first direction | `purpose-first-design` | Choose a materially open product or implementation direction, or reassess whether an existing direction still serves its purpose. Ground the judgment in purpose, locked decisions, constraints, authority, evidence, and observable success. Before completion, reduce scope and commitments introduced by the answer without reopening locked meaning or removing required safety and operational boundaries. Concrete specialist problems go directly to their matching skill. |
| Outcome review | `critical-review` | When asked to review or re-review code, plans, designs, or related artifacts, judge purpose fulfillment, sufficiency, and excess using evidence and counterexamples, and try to disprove the findings themselves. It does not add an automatic review gate to ordinary implementation. Concrete structural, source-of-truth, or documentation problems connect to their matching specialist. |
| Test design and pruning | `test-design` | When designing or pruning tests, place necessary regression evidence at the narrowest reliable boundary and remove tests without useful signal. It does not participate in routine implementation or test execution. |
| Specialists | `source-owner-audit`, `interactive-state-flow`, `tighten-docs`, `agents-md-editor` | Each owns the specific problem covered by its canonical trigger. `tighten-docs` is the default quality pass from first draft through final review whenever an agent creates, revises, or reviews the prose of settled human-authored documentation, including documentation changed as part of another task. It removes rejected decisions instead of preserving them as negation, contrast, or warnings, and does not decide unresolved product, policy, design, or implementation meaning. |
| Explicit supervision | [`project-director`](https://github.com/perhapsspy/project-director) | Only when explicitly asked to supervise multiple tasks, route user decisions and assignments through the project’s existing issue tracker and report verified outcomes. The owning work session implements, verifies, and merges within its authority. Skip single implementations and status requests. `project-context` owns durable context and `agent-cost-efficiency` owns execution costs. |
| Optional helpers | `agent-cost-efficiency`, `project-context-migration` | `agent-cost-efficiency` reduces avoidable token, time, and tool-execution cost in agent work while preserving required verification and result quality. It participates automatically when broad or unpredictable output, costly execution/retry loops and progress observation even with small output, browser loops, costly or repeated delegation, or repeated compaction create clear excess-cost risk. `project-context-migration` owns migration of existing working context. |

## Common selection principles

- Users ask for work normally, and the coding agent selects skills that match the problems evident in the request.
- A selected skill performs its own responsibility and hands off to or works with another skill only when an adjacent problem actually appears.

## Composition changes

Add a skill when it fills a role the current composition does not cover, its selection boundary with adjacent skills is clear, and canonical validation plus representative invocation cases are ready for the maintainer to approve its product role and invocation boundary. Review the published composition when evidence shows a severe failure, repeated selection confusion, or role duplication without distinct value.

Each canonical `SKILL.md` owns that skill's meaning, triggers, and workflow. This document owns skill addition or removal and product-level role relationships.
