---
name: task-skill
description: "Template for a step-by-step skill"
genre: reference
mode: DocumentMode
status: live
---

# Write a task procedure

Define the inputs, output and stop conditions. Keep a short procedure in SKILL.md.
Route substantial conditional detail separately.

## Example

~~~markdown
---
name: rebuild-desktop-app
description: Rebuild a desktop application from source and verify the resulting artifact.
---

# Rebuild a desktop app

Identify the source revision, target platform, build configuration and expected artifact.
Read the repository's build instructions and check the required toolchain.
Stop if the source revision or target configuration cannot be established.
Stop before overwriting an installed application.

Build into a new, empty output directory using the documented procedure.
Check the build result and record the revision and configuration.
Verify that the expected artifact was produced in that directory by this build.
Record its path and hash. An existing executable alone cannot prove a rebuild.
Run the documented safe smoke check on the new artifact when available.

Return the artifact path, revision, hash, checks and any unverified behavior.
~~~

Replace the example's build and verification steps with the target project's actual contract.
Use [acceptance](acceptance.md) to test routing and readiness.
