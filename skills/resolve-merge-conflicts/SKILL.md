---
name: resolve-merge-conflicts
description: >-
  Resolve Git conflict markers across explicitly selected files using reviewed per-file or
  per-hunk choices. Use for merge or rebase inspection, mechanical resolution, and verification.
---

# Resolve merge conflicts

Inspect the repository's instructions and working tree first.
Preserve unrelated edits.
Use the helper for ordinary textual conflicts.
Hand-merge semantic changes or unsupported cases.

1. Inspect Git's unresolved paths with `inspect --from-git`.
   Alternatively, select exact repository-relative files with `--paths`.
   Never scan directories implicitly.
2. Review each hunk and its context.
   Determine which content belongs in the result.
   During a rebase, ours is the base onto which commits replay and theirs is the replayed work.
   Do not infer the correct side from the label.
3. Create a JSON rule map for the selected conflicted files.
   Use an ordered list for mixed hunks.
   See the [command reference](references/commands.md) for choices and examples.
4. Run `plan` and `preview`.
   Review the complete diff and obtain authorization for the actual changes before using
   the preview token with `apply`.
   A changed input requires a new preview.
5. Run `verify` on the same paths.
   Review Git's diff and unresolved index entries, and run tests within the project's safety rules.
   Marker-free text alone does not establish correctness.
   The helper does not stage or commit.

Malformed markers, missing rules, unreadable files, and unsupported encodings require investigation.
Never guess a resolution to make verification pass.

The [in-memory self-tests](scripts/test_resolve_conflicts.py) cover parsing and resolution.
Run them with Python's `-B` option to avoid bytecode files.
