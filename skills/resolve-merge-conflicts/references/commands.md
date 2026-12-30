---
name: conflict-command-reference
description: Commands and rule format for the conflict helper
genre: reference
mode: DocumentMode
status: live
---

# Command reference

Run the [helper](../scripts/resolve_conflicts.py) as
`python -B scripts/resolve_conflicts.py COMMAND --repo REPO SELECTION` from
the skill directory. Select `--from-git` or `--paths src/a.py tests/a.py`.
Paths use exact repository-relative slash spelling. Directory traversal,
basename matching and link targets are rejected.

| Command | Behavior |
| --- | --- |
| `inspect` | Report paths, block locations, text and diff3 presence. |
| `classify` | Report clean, conflict or error classifications. |
| `plan` | Validate rules and print input/output hashes without writing. |
| `preview` | Print unified diffs and an approval token without writing. |
| `apply` | Recompute the plan and write only when `--approve TOKEN` matches. |
| `verify` | Exit nonzero for markers, malformed files or read failures. |

Inspection reports errors in its JSON output. Use `verify` for the exit-code gate.
With `--from-git`, any unmerged index entry also fails verification, even if its
working file has no markers. With `--paths`, verification checks only file text.

Plan and preview require `--rules RULES.json`. Rules must cover each selected
conflicted file and must not reference unselected files. Clean files need no rule.

Example rules:

```json
{
  "src/a.py": ["head", "theirs"],
  "tests/a.py": "both",
  "src/obsolete.py": "none"
}
```

A string applies to every block in that file. A list supplies one choice per
block in line order. `head` keeps the first side, `theirs` keeps the second,
`both` joins them with a blank line when both are nonempty, and `none` drops
both. Use `both` only for compatible adjacent additions. Diff3 ancestor text is
excluded from all choices.

```bash
python -B scripts/resolve_conflicts.py preview --repo REPO --from-git --rules RULES.json
python -B scripts/resolve_conflicts.py apply --repo REPO --from-git --rules RULES.json --approve TOKEN
python -B scripts/resolve_conflicts.py verify --repo REPO --from-git
```

The token binds the repository root and selected changes to their original and
resulting bytes. The helper rechecks inputs and rejects hard-linked writes.
Each file is replaced from a complete same-directory temporary file. The
original mode is copied where supported, but platform-specific ACLs and other
metadata may change. Writes are sequential, not transactional. A filesystem
error can leave earlier files changed. Avoid concurrent editors or filesystem
changes during apply. Inspect the worktree after any failure.

The helper never updates the Git index. A resolved working file can remain in
Git's unmerged list until the operator stages it separately.

Only UTF-8 text with LF or CRLF and standard seven-character markers is
supported. NUL bytes, invalid UTF-8, nested markers and unbalanced blocks fail
closed. Explicitly selected files can contain literal marker examples, so inspect
their context before applying rules.
