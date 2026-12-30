---
name: commands
description: "PowerShell setup commands"
genre: reference
mode: DocumentMode
status: live
---

# PowerShell setup commands

Run from the intended project root.
Inspect before executing project scripts.

~~~powershell
Get-Location
Get-Command git,rg,gh,bd,codex -ErrorAction SilentlyContinue | Select-Object Name,Source
git rev-parse --show-toplevel
git status --short
git ls-files -- AGENTS.md .agents .codex docs
Get-ChildItem -Force -Name
~~~

If Git reports no repository, check the parent and intended scope before initializing.
For a requested standalone repository with no existing VCS root:

~~~powershell
git init -b main
~~~

For a justified new project skill with skill-creator installed in Codex, replace the example name.
Inspect generated files and replace scaffold text before validation.

~~~powershell
$homeDir = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $HOME '.codex' }
$creator = Join-Path $homeDir 'skills/.system/skill-creator/scripts'
python "$creator/init_skill.py" verify-release --path .agents/skills --resources references
python "$creator/quick_validate.py" .agents/skills/verify-release
~~~

Review changes separately.
Untracked files need individual inspection.

~~~powershell
git diff --check
git diff --cached --check
git status --short --untracked-files=all
~~~
