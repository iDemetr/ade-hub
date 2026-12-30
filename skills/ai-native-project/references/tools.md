---
name: tools
description: "Decide what to install"
genre: reference
mode: DocumentMode
status: live
---

# Decide what to install

Inventory first. Select task skills through [capabilities](capabilities.md).
Use the repository’s declared versions, lockfiles, CI and approved distribution channels.
Verify a missing command against the project’s documented local tool path before suggesting a
download.

| Need | Prefer | When absent |
| --- | --- | --- |
| Change review | Existing VCS and diff tools | For an authorized new Git repo, initialize only after checking ancestor roots |
| Search | git grep for tracked files, rg for broader source searches | Use native search in approved directories |
| Verification | Existing SDK, test runner and documentation checker | Resolve the pinned SDK from the official vendor. Reuse its standard library for new checks |
| Work tracking | Existing tracker and authenticated connector | Use its web interface or official CLI. Choose bd only for an agreed Beads workflow |
| Agent roles | Project-supported Codex runtime | Check [role support](https://developers.openai.com/codex/subagents/) before provisioning |

For each missing dependency name the blocked task, source, version, scope, verification and
rollback.
Prefer project-local installs.
Install only within authorization. Never install automatically.
Avoid adding dependencies solely for style.
Record unresolved gaps without credentials.
See [commands](commands.md).

## Patch checks

Prefer the project's existing checker, such as a .NET analyzer.
Use the installed patch-hygiene checker for uncovered needs when available.
For different thresholds, use the installed skill's starter only when available and justified.
Pass the local JSON with --config. See the skill's checker guide for keys and exit codes.
Keep the script in the skill.
