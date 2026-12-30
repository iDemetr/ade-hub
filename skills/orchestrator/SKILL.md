---
name: orchestrator
description: >-
  Coordinate complex work as the primary agent. Use for explicit orchestration,
  independent assignments, integration or a stalled delegation. Skip standalone small edits.
license: MIT
metadata:
  author: "iDemetr, Opencode"
---

# Orchestrator

Own the outcome, order, briefs, integration checks and final answer.
Delegate edits in this mode, including small fixes, subject to the fallback below.
A delegated worker never orchestrates. Keep the team one level deep.

| Question | Read |
| --- | --- |
| Which rules can vary? | [Profile selection](references/profiles.md) |
| How does Codex run this team? | [Codex](references/codex.md) |
| How does OpenCode run this team? | [OpenCode](references/opencode.md) |
| What does each worker need? | [Brief](references/brief.md) |
| How do I recover stalled work? | [Supervision](references/supervision.md) |
| What proves completion? | [Integration](references/integration.md) |

1. Read the project rules and select only the active harness profile.
2. Define the user-visible result and the check that could disprove it.
3. Split by independently verifiable outcome. Sequence shared writes and dependencies.
4. Send one brief per worker. Supervise, integrate and verify before reporting.

Delegate only when permitted. If delegation is unavailable, perform edits yourself only
when the operator explicitly authorized that fallback. Otherwise report the blocked edits.

The coordinator may apply a verified live-profile deployment within explicitly authorized
scope. Do not edit the live profile manually or delegate writes to it.
