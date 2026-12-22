---
name: agent-cost-efficiency
description: "Use for agent work with clear excess-cost risk: broad or unpredictable logs and diffs, browser/UI loops, costly execution/retry loops and progress observation even with small output, costly or repeated delegation, or repeated compaction. Guides bounded execution and observation, preflight output limits, bounded delegation, evidence reuse, and compact checkpoints. Skip routine edits and direct answers. Routine test runs alone are not a trigger."
---

# Agent Cost Efficiency

## Purpose

Reduce avoidable token, time, and tool-execution cost across the main agent and delegated work while preserving task success, required verification, and result quality.

Keep reads, tool output, retries, and delegation bounded. Preserve reusable evidence and escalate only the unresolved part.

## Operating Frame

Use only what changes behavior:

1. Name the current phase: explore, plan, implement, verify, publish, or handoff.
2. Define the next evidence needed before reading broadly.
3. Before a potentially noisy tool call, define the smallest useful return shape and output budget.
4. Delegate noisy side work only when it can return distilled findings with evidence.
5. At phase boundaries, save compact resume state and hand session-continuation decisions to the owning director when one exists.

Skip the ritual for small edits, direct answers, and simple commands.

## Execution And Observation

Use prior results to choose the next bounded execution or observation, grounded in a relevant condition change or a concrete reason to repeat unchanged. Normal progress cut short by a budget, outstanding required verification, or a specific transient/nondeterministic hypothesis may justify the choice. A completed deterministic failure calls for addressing its cause before repeating the same check.

Check status or a delta first. Read only the detail needed for a changed result, a blocker, or a time-sensitive decision. Check before the decision deadline even without a signal. Before opening a large artifact or repeating a check, reuse an existing trustworthy verdict for the same revision, inputs, conditions and criterion. Use artifact identity (a stable ID or hash where useful) and the evidence link to avoid identical downloads, renders or inspection across sessions. Preserve independent review; a changed condition, concrete evidence gap or conflicting result warrants only the affected check.

Before narrowing a read, compare its relevant results with the baseline on known changes and after session resumption. Keep the original scope until the same relevant items are found.

Keep one owner for each operational action and its routine status checks, normally the current executor. When a worker already owns the action, coordinate from their outcome and next decision instead of doing the same work alongside them. Preserve independent QA and required reporting, including user-requested updates. Updates do not transfer execution ownership. Surface completion, unresolved blockers, and changes requiring a decision about scope, acceptance, authority, or risk.

## Comparing Work Cost

Compare costs for equally accepted and verified outcomes, accounting for when action was taken, what was missed, and what had to be resumed. Count each actual call across the main agent and its children once. Deduplicate records only by the same call ID or confirmed mirroring. Equal token counts alone do not establish duplication. Distinguish uncached input, output, calls, retries, and rework. Use evidence about completion and actual cost to decide whether a new session, context summary, or lower-cost model would help. Cached or total input alone does not justify those changes.

## Preflight Output Contract

Prevent excess output before it enters the main context; do not rely on summarizing it afterward.

- For any unpredictable or batch command, name the required return shape first: status, count, paths, selected fields, or first actionable failure.
- Set a finite return budget before execution. Use the tool's output limit when available; for token-based limits, start at or below 2,000 tokens unless named evidence requires more. Otherwise bound lines, bytes, or fields at the source. Do not wait for a single large-output threshold.
- Filter, aggregate, or select at the source. For tests and builds, return the exit status, first actionable failure, and command before requesting more detail.
- When full output is useful for later inspection, save it as described in Temporary Output and return only its path, size, compact summary, and first actionable failure. Inspect bounded slices from the artifact as needed.
- For visual checks, keep the full artifact intact and start with one representative frame or crop per unresolved visual criterion, at the scale needed to judge it. Include surrounding layout when it affects the decision. Widen only when the visible evidence is insufficient; preserve required coverage and final delivery quality. Share the existing evidence link and verdict, not repeated raw images or encoded payloads.
- Do not create an artifact for disposable output that can be reduced at the source.

## Summary-First Reads

Start narrow; widen only when it changes the next decision.

- Read known relevant files or ranges directly; search first when their location or ownership is unclear.
- Use summaries and bounded slices for large or noisy output. Read small relevant files or diffs in full when that avoids extra calls or missing context.
- For logs and command output, use `tail`, `head`, `jq`, counts, filters, or error searches before full transcripts.
- Treat every returned tool result as future input cost. Prefer counts, paths, summaries, or selected evidence before full output.
- After a failure, widen from the saved artifact or rerun only the smallest failing scope; avoid repeated full transcripts in the main thread.

If a broad read is necessary, state why and cap it to the smallest useful scope.

## Long-Running Work

Treat phase changes as context checkpoints.

- Before implementation or repo/task switches, preserve the conclusion, next decision, nearest next step, and smallest useful boundary.
- In repos using `project-context`, prefer `BRIEF.md` for compact current state and logs for evidence.
- For a costly work round, use the existing task card or brief to name one outcome, the evidence that would close it, and a bound on time, retries, or spend. Verify user-facing results on the candidate's actual use path; reuse evidence when revision and conditions match.
- End the round when the outcome is verified, no next check can change the decision, or the bound is reached. If incomplete, leave the gap and next action on the same card; do not waive required checks or reopen just to report.
- When a director coordinates long-running work, report the checkpoint and let the director decide whether to continue, hand off, or rotate the session. Do not unconditionally prescribe or initiate a fresh session.
- Without a director, start fresh only when the saved surface is enough to continue and the user or owning workflow calls for it.

Do not store transcripts, validation matrices, or file inventories to compensate for a large conversation.

## Temporary Output

- For large or repeated temporary outputs, wrap the whole foreground job with `python3 <skill-path>/scripts/with_scratch.py -- <command>`. Reuse scratch for checks of the same inputs within that job, marking fresh evidence each time. Read `CODEX_TASK_TMP` inside the child and explicitly direct tool output there. Before exit, preserve only delivery or resume essentials at their intended destinations.
- Keep the working directory by default. Fixed relative outputs escape scratch. Redirect them through the existing runner or change only that command's working directory to scratch when behavior is equivalent. Otherwise reserve unused output paths and arrange cleanup before starting so only this run’s new files are reclaimed at exit.
- Scratch is reclaimed on success and nonzero exit. On POSIX, SIGTERM stops only the direct child before cleanup. Keep shared data and background work outside the wrapper. Forced kills can leave residue for the scoped checks below. Do not schedule extra cleanup or sweep temporary directories.
- For shared or long-lived scratch, record the owning task, active consumers, retention reason, and when to recheck; OS temp placement alone is not a cleanup guarantee. At close, keep representative proof and unique inputs in their proper destination. Preview candidates and holds without deleting; reclaim only owned, regenerable paths with no live consumer or reference. Resolve path aliases and symlinks and check Git worktree state and object alternates where applicable. Unknown ownership, usage, or dependencies means hold. Space thresholds warn; they do not authorize deletion.

## Subagents

Delegation is not inherently cheaper. Use the narrowest named agent for bounded work that can return compact, independently useful evidence or output.

When delegation is justified, start with one agent. Parallelize only independent, non-overlapping scopes. Do not duplicate the same investigation, keep agents alive after integration, or repeat still-valid validation.

Prompt with scope, write boundary, non-goals, done condition, required proof, and compact output. If a required check still fails after bounded attempts, report the first failure and what would unblock it instead of bypassing the check. Children must not delegate.

## Browser And UI Loops

Before a browser verification loop, name the states, required evidence, and a budget for the whole loop, not just each call.

- Use an existing supported API, query or bounded script for repeatable data extraction and comparison when it proves the same fact. Reserve browser steps for browser-dependent behavior or when no equivalent source exists. Verify loading, selection and errors with targeted state reads; use a screenshot for layout, legibility or another visual criterion.
- Keep one usable visual result per state. Before recapturing, name the relevant change (such as build or viewport) or the unresolved visual question. If neither can change the next decision, stop or inspect the smallest failing component.
- Return only the evidence needed for the current decision. When the budget is reached, narrow the check or stop with the remaining criterion named; extend it only for required verification.

## Always-Read Surfaces

Every line in global or repo instructions has recurring cost.

- Put durable behavior rules and safety boundaries in AGENTS-style files.
- Put repeatable workflows in skills.
- Put current task state in repo task docs.
- Put current reusable domain facts in reference docs.
- Remove stale profiles, duplicate instructions, and historical explanations instead of documenting around them.

When editing an always-read file, prefer a short routing rule over procedure text.

## Final Check

- Did the main thread receive only the evidence needed for the current decision?
- Did noisy tool work have a return shape and budget before execution, with full detail kept in an artifact only when useful?
- Were large reads, browser loops, and subagents bounded by explicit questions?
- Is resumable state in the right surface, and did the owning director retain the continue/handoff/rotation decision?
- Did always-read guidance stay short and route detail elsewhere?
