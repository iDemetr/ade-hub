---
name: capabilities
description: "Which specialist should handle this task?"
genre: reference
mode: DocumentMode
status: live
---

# Select capabilities

Resolve roles and skills installed in the target project or harness before using them.
Do not use a developer checkout.
Keep the repository's rules and chosen tracker authoritative.
Reuse an existing capability before adding a project skill.

| Task | Capability when installed |
| --- | --- |
| Design or debug agent routing and runtime setup | `creator` (Codex role) |
| Author or validate a skill | `skill-creator` |
| Coordinate independent work | `orchestrator` |
| Claim, resume or close tracked work | `work-tracking` |
| Capture discussion outcomes and trace requirements | `requirements-management` |
| Plan checks and assess evidence | `verification` |
| Review a patch | `patch-hygiene` |
| Resolve selected Git conflicts | `resolve-merge-conflicts` |
| Review Markdown with tracked suggestions | `criticmarkup-review` |
| Diagnose an argument in prose | `analyze-argumentation` |
| Diagnose Windows PowerShell 5.1 shell behavior | `shell-workarounds` |
| Edit or compact documentation | `doc-gardener` |
| Compare a rewrite with its original | `review-rewrite-fidelity` |

For regression mutation probes, use `verification` and select the applicable provider in its
mutation-probe reference after checking isolation.
Select the runtime profile separately from the tracker provider.
Use local procedures where they own the rule. Report missing capabilities.
