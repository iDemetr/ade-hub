---
name: dotnet-mutation
description: Check a .NET regression test against a controlled fault in isolation.
genre: reference
mode: DocumentMode
status: live
---

# .NET mutation probes

Use a disposable copy inside a verified isolated environment when tests can
start processes, touch the OS or access user data. Inspect test setup, teardown,
build targets and dependencies first. Follow stricter project safety rules.

1. Copy the relevant source and tests into isolation. Confirm the copy has no
   links to live targets and use fictional fixtures.
2. Select one named test and run it against the unchanged source. For VSTest,
   use `dotnet test <test-project> --filter "FullyQualifiedName=<test-name>"`.
   Inspect the actual selected and passed counts and confirm the target is called.
   Check the runner's filter syntax if the project uses another test platform.
3. In the copy only, replace the rule with the pre-fix behavior or a plausible
   boundary error. Inspect the diff and run the same selection again.
4. Confirm the intended assertion failed after the changed code was reached.
   Build failures, unrelated exceptions, skips, empty selections and infrastructure
   errors are inconclusive. A passing test that reached the changed rule survives.
5. Restore the copied source from its saved original or discard the isolated copy.
   If restored, rerun the selection and confirm the baseline passes.

Record the exact test, source change, assertion and counts. Check for stale build
outputs if the changed behavior did not execute. Do not modify the live source,
install mutation tooling, or run tests on the host merely to obtain a verdict.
