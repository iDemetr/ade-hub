---
name: checker
description: Run and configure the patch hygiene checker.
genre: reference
mode: DocumentMode
status: live
---

# Checker

Run the [checker](../scripts/patch_hygiene.py) with Python 3.10 or later.
The script reads a diff and reports findings.
Before using its Git mode, review the target repository's local Git configuration and helpers.
Use `--stdin` with an authorized supplied diff when Git invocation is inappropriate.

```text
python scripts/patch_hygiene.py --staged
python scripts/patch_hygiene.py --base main --tip HEAD --json
python scripts/patch_hygiene.py --selftest
```

Resolve the script path relative to this skill, then run it from the target repository.
Replace the example script path with its absolute path before running these commands
from the target repository. The self-test can run from any directory.
Without `--tip`, `--base` compares the base to the working tree. Use `--stdin` to
inspect a supplied unified diff without Git. Exit 0 means no errors, 1 means errors,
and 2 means invalid input or a failed Git command. Warnings require review.

## Configuration

Pass `--config path.json` to override defaults. All keys are optional.

```json
{
  "max_files": 40,
  "max_added": 800,
  "max_comment_run": 3,
  "comment_density": 0.2,
  "density_min": 10,
  "reindent_warn": 10,
  "require_lf": false,
  "ignore": ["**/generated/*", "*.lock"],
  "comments": {".cs": "//", ".py": "#", ".custom": "//"}
}
```

Patterns use Python fnmatch against repository-relative paths. Comment prefixes
extend or replace the built-in extension mapping. Set an extension to an empty
string to disable comment checks for it. Configure thresholds for the repository
and enable `require_lf` only when LF is required for checked files.

## Interpretation

Shape and comment density are warnings. Added trailing whitespace, unlinked task
markers and whitespace-only hunks are errors in most files. Whitespace-only changes in
indentation-sensitive files are warnings for semantic review. Commented code and encoding damage
are heuristic warnings. Markdown hard breaks are exempt from trailing-space checks.
Only added lines are inspected for content. Binary diffs have no text hunks to inspect.
Common lock files are ignored by default. Review moves, deletions and encoding manually.

## Project settings

Prefer an existing project checker when it covers the same checks. When persistent
local settings are useful, copy the [skill starter](patch-hygiene-tool/SKILL.md.in)
and [config](patch-hygiene-tool/config.json) into the project's skill directory.
Rename `SKILL.md.in` to `SKILL.md`, adapt the name and settings, and keep the global
checker as the implementation. Copy only on need and never overwrite existing files.
Pass the copied config with `--config`.

## Coverage

A two-ref range excludes working changes. Staged checks exclude unstaged changes.
Git diff does not include untracked files. Review those separately, along with
deletions, binary or mode-only changes, and renames. The checker treats renames as
deletions and additions. A zero text-file count provides no evidence of clean code.
Inspect the selected diff and confirm that the intended files were analyzed.
