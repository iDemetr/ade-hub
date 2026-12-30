---
name: integration
description: "What must the coordinator verify and report?"
genre: reference
mode: DocumentMode
status: live
---

# Accept the combined result

1. Compare the full diff and new files with the original state and each write scope.
   Account for extra edits and actions, including those absent from worker reports.
2. Give a fresh reviewer every changed file and the acceptance criteria.
   Ask for severity, location, consequence and evidence.
   Check missed reuse, drift, error paths, naming, dead code and unnecessary complexity.
3. Return fixes to their owners. Recheck affected paths after integration.
   For governing documents, give a separate reader the questions without expected answers.
4. Verify the user scenario within the allowed boundary.
   Use `verification` to assess evidence and `patch-hygiene` when preparing a
   commit. Distinguish passed, failed and skipped checks. A partial run proves
   only its scope.

Report contributions, material findings, document changes, readiness and remaining blockers.
Keep unverified criteria open.

For handoff, use `work-tracking` to record evidence, blockers and the next
check in the authoritative tracker when writes are authorized.

For user-facing releases, distinguish verified before/after behavior from technical
provenance. Give a reproducible revision range for the latter.
