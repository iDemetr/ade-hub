---
name: manual-template
description: "Write a local manual when needed"
genre: reference
mode: DocumentMode
status: live
---

# Write a local manual when needed

First inspect the artifact and existing rules. A separate manual is useful when recurring
operations need a shared contract that has no owner. Keep a short rule beside its artifact.
A skill can serve as the manual when it already owns the procedure.

~~~markdown
---
name: manual
description: "[What this manual governs]"
genre: manual
mode: DocumentMode
status: live
---

# [Artifact or process]

## Authority
[What this governs, who may change it and where its canonical state lives.]

## Contract
[Required fields, allowed states and invalid transitions.]

## Operation
[Inputs, steps, permissions, stop conditions and recovery.]

## Check
[One valid example, one rejected example and how to verify each.]
~~~

For tracker mechanics, use the installed work-tracking provider when available.
Keep only the project's policy and authority here. See [capabilities](capabilities.md).
