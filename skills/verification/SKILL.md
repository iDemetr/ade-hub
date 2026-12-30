---
name: verification
description: >-
  Plan and evaluate verification of code, tests and rules, including regression
  probes, isolation, failure diagnosis and evidence reporting.
---

# Verify changes

Read project instructions and identify the behavior and acceptance criteria.
Choose checks that exercise the changed behavior and its important boundaries.
Inspect test setup, fixtures, commands and tool resolution before running anything.

## Safety and scope

Determine what each check can read, write, start or contact, including setup,
teardown and subprocesses. Use fictional data in a disposable environment.
For filesystem fixtures, check resolved paths and link boundaries before and after
use. For OS, registry, process or program effects, use mocks or a verified isolated
environment without host data. Do not run checks against live user data or systems
without the applicable authorization and isolation. Stop unsafe checks and continue
independent safe verification. Follow stricter project rules.

Check shared temporary directories, caches, ports and concurrent runners for
collisions. Give each run its own isolated resources where supported. Confirm the
actual interpreter, executable and configuration used. An installed tool may be
unavailable to the runner.

For migration or cleanup, classify irreplaceable and rebuildable data and identify
the canonical resolver and owner. Require a preflight, recovery path and post-check.
Stop on ambiguous collisions.

## Prove the check

1. Confirm the command selects the intended tests and that they reach the changed
   behavior. Inspect actual assertions and per-test results.
2. For a regression or new rule, demonstrate failure on the old behavior and
   success with the fix. Where appropriate, use a small mutation probe on a
   disposable copy, then discard the copy. Never break the working tree for a probe.
3. Include a positive case and a near miss when distinguishing behavior matters.
   Confirm the negative case fails for the intended reason and the restored case
   passes. A skipped or empty selection supplies no evidence.
4. Inspect the runner's detailed results, not just its exit code. Check that fixtures
   use the production resolution path and patches affect the actual call site.

## Diagnose and report

Distinguish product defects from stale fixtures, incorrect assertions, missing tools,
runner crashes and environmental failures. Check the baseline in equivalent
isolation when needed. Fix the cause supported by evidence and rerun the affected
checks. Do not weaken a valid assertion to get a green result.

Report commands, selected scope, relevant environment, pass and failure counts,
skips and limitations. Separate targeted checks from full-suite results. For
unverified behavior, state what evidence is missing and why.

For a focused check of a specific regression, read
[mutation probes](references/mutation-probe.md). Use its provider only after
confirming isolation and the intended test selection.
