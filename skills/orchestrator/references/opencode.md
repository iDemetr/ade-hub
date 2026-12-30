---
name: opencode
description: "Which OpenCode roles and continuation mechanism apply?"
genre: reference
mode: DocumentMode
status: live
---

# OpenCode bindings

Use the active primary agent. Prefer tech-lead where configured.
Read the local agent definitions for model choices and permissions.

| Work | Preferred local agent |
| --- | --- |
| Investigation | explore |
| Implementation | build if child-capable, otherwise a writable subagent |
| Independent review | general with a read-only brief |
| Documentation | doc-gardener |

Verify each role supports child sessions before dispatch.
On installations exposing background-result, wait for that event.
Resume interrupted work with continue on the same sessionID if supported.
For changed requirements, send the corrected brief instead.

[OpenCode agent configuration](https://opencode.ai/docs/agents/)
