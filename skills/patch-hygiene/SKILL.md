---
name: patch-hygiene
description: >-
  Review an authored patch before committing or handing it to a maintainer.
  Use for diff scope, whitespace churn, comments, and reviewable changes across languages.
license: MIT
metadata:
  author: "iDemetr, Opencode"
---

# Patch hygiene

Review the actual change and its intended theme. Preserve unrelated work and follow
repository conventions. Do not reformat upstream code merely to adopt these rules.

## Review

- Keep one theme per commit. Separate mechanical moves and formatting from behavior.
- Keep edits to existing files focused. Explain unusually large changes in the commit
  body or split them when that improves review.
- Preserve indentation, encoding, line endings and final newlines outside the change.
- Explain external constraints and invisible consequences in comments. Remove narration,
  disabled code and temporary justifications. Link actionable TODOs to an issue.
- Prefer types, assertions and behavioral tests for contracts. Verify a regression test
  fails without the fix in an authorized safe environment.
- Fix the class of bug where appropriate. Avoid unused hooks, vendored forks and tests
  tied only to implementation spelling.

For unresolved Git conflicts, use `resolve-merge-conflicts` to review and resolve
explicitly selected hunks before reviewing the resulting patch.

## Check

Inspect the diff and run the [checker and project settings](references/checker.md) on
the intended range or staged changes when permitted. Review findings in context.
Heuristics cannot establish correctness or replace behavioral verification. Document
justified exceptions in the review or commit body. Respect repository safety rules
before running any command. Report skipped checks and reasons.
