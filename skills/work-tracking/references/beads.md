---
name: beads
description: "How does the work loop map to Beads?"
genre: reference
mode: DocumentMode
status: live
---

# Beads

Check installed help and confirm the intended workspace with `bd where` when
available. Read context and inspect candidates first.

```text
bd prime
bd ready --json
bd show <id> --json
```

The following are independent write examples. Run only the authorized operation
needed for the current item.

```text
bd update <id> --claim
bd create "Outcome" -d "Context and scope" -t task -p 2
bd dep add <dependent-id> <prerequisite-id>
bd close <id> --reason "Result and verification evidence"
```

Recheck the claim with `bd show <id> --json`. Use `bd update --help` for progress
and acceptance fields. Prefer JSON for parsing. Inspect dependency direction
before linking.

When supported, renew long-running leases using the installed help. Inspect
stale claims before reclaiming under project policy and verify ownership after
recovery. Local claims may not be visible to remote workers until synchronized.

Snapshots are review exports and may lag the authoritative database. Follow the
project's persistence and synchronization procedure. Do not push without
authorization.

See the [Beads documentation](https://github.com/gastownhall/beads) for current
commands and [coordination guidance](https://github.com/gastownhall/beads/blob/main/docs/multi-agent/coordination.md)
for claim visibility across workers.
