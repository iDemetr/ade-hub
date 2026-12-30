---
name: codex
description: "Which Codex models and tools handle each assignment?"
genre: reference
mode: DocumentMode
status: live
---

# Codex bindings

| Responsibility | Preferred binding |
| --- | --- |
| Primary coordinator | gpt-6.3-astra |
| All workers, including reviewers | gpt-6-luna |
| Agent environment and routing | `creator` |
| Documentation | doc_gardener |
| Investigation and review | Fresh read-only assignment |
| Implementation | Fresh worker with a bounded write scope |

Keep the primary session in charge.
A skill cannot switch its running model.
Check available models and roles before dispatch.
Launch a suitable named role through the native role selector when available.
For an explicitly requested role, report its unavailability instead of substituting another.
Never paste role instructions into a worker brief.
For documentation require the global doc-gardener skill and limit edits to assigned Markdown or MDX.
When explicit selection is permitted, request the worker model with fresh context.
Otherwise use the configured worker default and flag unverified or conflicting routing.
A role's model pin can override the requested model.
Never claim a model ran solely because this file names it.

In sessions exposing collaboration tools, use spawn_agent with fork_turns="none".
Use send_message for active work, followup_task for idle workers and wait_agent for results.
Stay within the session's available slots.
Request independent reader tests from the coordinator as sibling assignments.

[Codex agent configuration](https://developers.openai.com/codex/subagents/)
