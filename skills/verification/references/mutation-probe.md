---
name: mutation-probe
description: Determine whether a regression test detects a specific broken rule.
genre: reference
mode: DocumentMode
status: live
---

# Mutation probes

A passing test alone does not demonstrate that it detects the intended regression.
Compare the same test against the correct behavior and one realistic fault.

| Verdict | Evidence |
| --- | --- |
| Baseline | The selected test passes and calls the target |
| Killed | The baseline matches, the mutant is called, and the expected assertion fails |
| Survived | The matching test passes after calling the mutant |
| Inconclusive | Evidence is missing, inconsistent, or fails for another reason |

A surviving mutation can indicate a weak assertion, an equivalent behavior for the
selected input, or enforcement elsewhere. Inspect the call path before changing tests.
A killed mutation establishes evidence for this test and fault only.

Choose the old implementation where available. Otherwise choose a plausible boundary
error. Mutating a table lookup can be more informative than breaking its consumer.
Avoid always raising or returning null unless that was the actual fault.

## Providers

- For a Python module-level callable, read [pytest](providers/pytest.md).
- For C# projects, read [.NET](providers/dotnet.md).

Use disposable isolation and inspect the runner, fixtures and side effects first.
Follow the project's safety rules. Never mutate a live working tree or run a test
against real user data. If isolation is unavailable, inspect the assertions and
report the probe as unverified.

Use one fault per run. Preserve baseline evidence, the selected test, the exact
fault and the assertion result. Restore or discard only the disposable copy.
