---
name: domain-skill
description: "Template for a domain knowledge skill"
genre: reference
mode: DocumentMode
status: live
---

# Map one domain for lookup

Keep the context shared by all references in SKILL.md.
Route questions to the file that owns the answer.
Verify installation-specific facts locally.

## Example

~~~markdown
---
name: hermes-home-layout
description: Locate Hermes installation, data and profile files by ownership.
---

# Hermes home layout

Resolve the active installation and profile from the target environment.
Distinguish installed program files, persistent data and profile-specific settings.
Check ownership before suggesting a change.

| Question | File |
| --- | --- |
| Which files belong to the installation? | [Install](references/install.md) |
| Where does persistent data belong? | [Data](references/data.md) |
| Which settings belong to the active profile? | [Profiles](references/profiles.md) |
~~~

Populate each reference from the actual installation and its documentation.
Do not assume fixed paths or profile rules across installations.
Use [acceptance](acceptance.md) to test routing and readiness.
