---
name: profiles
description: "Which settings may change with the harness?"
genre: reference
mode: DocumentMode
status: live
---

# Select a profile

Identify the running harness from the session, never from files in the repository.
Open its profile from the map.
Never combine profiles.

| Setting | Owner |
| --- | --- |
| Permissions, tools, available models and concurrency | Live runtime |
| Role names, model preferences, spawn and resume mechanics | Harness profile |
| Local paths, checks, narrower limits and explicit routing overrides | Project instructions |

Apply explicit authorized task choices over defaults within the permitted scope.
A profile cannot grant access, allow recursion or waive verification.
If a required capability is missing, report the gap before assigning dependent work.
For an unknown harness use exposed roles and inherited models when permitted.
Never guess tool names or silently substitute a required model.

To add a harness, supply only its bindings and one map entry.
To change a model, edit its binding alone.
