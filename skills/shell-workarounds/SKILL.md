---
name: shell-workarounds
description: >-
  Diagnose Windows PowerShell 5.1 quoting, text encoding and native command
  argument problems when that runtime is in use.
---

# Shell workarounds

If the current shell is PowerShell, identify its runtime with `$PSVersionTable`.
Check `PSEdition`, `PSVersion` and the operating system.
Apply the references only to Windows PowerShell 5.1.
For other runtimes, use their documented behavior.

Choose the reference matching the symptom.

- [Quoting](references/powershell-5.1/quoting.md) covers nested quotes and argument parsing.
- [Encoding](references/powershell-5.1/encoding.md) covers changed bytes, BOMs and redirects.
- [Native commands](references/powershell-5.1/native-commands.md) covers argument passing
  and exit codes.

Preserve existing files and use approved workspace paths for any requested changes.
Do not assume a particular executable, code page or installation path.
