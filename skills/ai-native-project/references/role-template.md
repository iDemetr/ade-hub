---
name: role-template
description: "Define a Codex specialist"
genre: reference
mode: DocumentMode
status: live
---

# Define a Codex specialist

Create .codex/agents/<name>.toml for an independently assignable responsibility.
Adapt this example to the project.
Enforce access limits with runtime permissions where available.

~~~toml
name = "migration_reviewer"
description = "Review schema migrations for data loss and rollback gaps before integration."
sandbox_mode = "read-only"
developer_instructions = """
Read the project entry map and its data boundaries first.
Inspect the proposed schema diff, compatibility contract and rollback tests.
Trace one old record through upgrade and a failed upgrade.
Do not run migrations, edit files or publish findings.
Return each risk with a code location, affected records and a safe check.
Report missing evidence separately. Escalate ambiguous retention policy.
"""
~~~

A coordinator supplies the outcome, allowed inputs, write scope, safety limits, check and return
format.
Keep model choices inherited unless a verified need justifies a pin.
Test discovery in a fresh session before claiming the role is available.
