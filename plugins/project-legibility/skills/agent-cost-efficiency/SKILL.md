---
name: agent-cost-efficiency
description: "Default execution guidance for tool-using tasks. Read and apply before beginning any nontrivial multi-step task, including implementation, investigation, testing, review and operational work, even when individual tool calls seem cheap. Keep ordinary work lightweight; skip standalone replies and a single straightforward action."
---

# Agent Cost Efficiency

Preserve the requested outcome and meaningful verification while avoiding work that cannot change the decision.

- For noisy or unpredictable operations, define the useful evidence and a finite return budget before executing. Filter at source to counts, changed fields, selected evidence or first actionable failure. Save full logs only when needed for a later check; do not feed large raw artifacts into context. Start at or below 2,000 output tokens unless evidence needs more.
- Reuse trustworthy results for the same scope, revision, inputs and criterion. Observe a delta or a changed condition before repeating work; a deterministic failure calls for fixing its cause. For browser and visual checks, choose specific states, retain one useful artifact per state, and inspect raw visuals only when they prove the criterion.
- Compare equally accepted and verified outcomes, including uncached input, output, retries, rework and execution time. Deduplicate only confirmed call identities. Do not switch model or create sessions based on cached/total input alone.
- Keep one owner for each action and routine observation. Delegate only where it enables independent useful progress. For self-contained tasks, opt out of parent conversation history (e.g. `fork_turns: "none"` when supported) and pass scope, evidence and the done condition. Inherit history only when relevant context cannot be conveyed compactly. Use completion signals, and wait or check only when a fresh result can change the next action. Keep independent review and required updates.
- For sustained work, maintain the existing brief/checkpoint with goal, verified result, open gap and next action. Bound costly rounds; end when verified, when no further check changes the result, or when the given budget expires. If incomplete, preserve the real blocker. Let an existing director own continuation.
- For large or repeated temporary output, use the bundled `scripts/with_scratch.py -- <command>` and send output to `CODEX_TASK_TMP` within the child. Save only delivery/resume essentials to their owners. Do not delete active, unowned or unverified artifacts; keep existing shared work outside disposable scratch.

Use these rules at the points where they save effort, not as a mandatory planning or reporting checklist. Never waive needed checks merely to save tokens.
