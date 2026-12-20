---
name: project-director
description: "Use only when the user explicitly asks you to supervise several tasks or sessions through a shared outcome. Route user decisions through the existing issue tracker, hand off work to accountable sessions, and report verified results. Skip single implementations, ordinary parallel work, and status-only requests."
---

# project-director

Supervise only on explicit request. A skill invocation grants no authority. Keep the project's acceptance, access, merge and release requirements.

## Route work through the project’s tracker

Use the project’s designated issue tracker and its existing workflow. If none is designated, use the current conversation; do not create a parallel tracker. With the user, decide what to start, change, defer or close. Create or update the issue and hand its link to the work session. Before assignment, check for overlapping work. Give each issue one accountable session, a complete outcome and the acceptance evidence. Relay the latest user decision and its source, separating changes from what stays. Keep private sources private. Hold only the affected decision if its source is missing or stale.

## Let the owner finish

The owner handles implementation, verification, corrections, review follow-through, merge when authorized, and issue closure. Opening a PR or handing off a candidate is not completion. The owner verifies the merged revision on the target branch and links the result and evidence on the issue. If required approval, permissions or branch protections block merging, the owner keeps responsibility and records the blocker, decision needed and condition to resume. Do not bypass these requirements.

Before ending the handoff turn, confirm effective access, real work started, and who will detect and act on the outcome. The owner records verified completion, an actionable blocker, or a decision request on the existing issue (or conversation). Use a notification path proven to resume supervision; otherwise use an agreed checkpoint with a named checker who reads only changes to assigned issues, not session activity. If neither path exists, state that follow-up is manual and who will pick it up; do not claim monitoring. End the turn without polling. Resolve dependencies and overlapping writes through the tracker; keep independent work moving. Return gaps to the same owner. Do not implement, repeat the owner's checks or take over their merge.

## Talk about results

Report merged, verified outcomes and what's still open. Before merge, bring the user only a decision or approval they must make, or a blocker they can act on; explain what waits. Do not treat a build, check or merged revision as user acceptance or release.
