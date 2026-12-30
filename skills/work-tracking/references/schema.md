---
name: schema
description: "Which fields make a work item resumable?"
genre: reference
mode: DocumentMode
status: live
---

# Work item fields

Use native fields where available and headings in the description otherwise.

| Field | Content |
| --- | --- |
| Identity | Stable provider ID and link |
| Title | One verifiable outcome |
| Context | Why it matters and affected scope |
| Type | Bug, feature, task, maintenance, decision or container |
| Priority | Project-defined urgency |
| State | Open, active, blocked or completed, mapped to native states |
| Owner | Current accountable person or agent identity |
| Dependencies | IDs of actual prerequisites |
| Acceptance | Observable criteria and verification method |
| Progress | Changed scope, evidence, remaining work and next step |
| Resolution | Outcome and verification evidence, or reason for cancellation |

A prerequisite must finish before the dependent item can proceed. Parent-child
relationships group work and do not by themselves imply blocking. Link related
items separately. Check closed prerequisites for cancellation or incomplete outcomes.
