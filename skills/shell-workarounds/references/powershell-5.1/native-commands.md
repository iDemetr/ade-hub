---
name: native-commands
description: Windows PowerShell 5.1 native command invocation and status handling.
genre: reference
mode: DocumentMode
status: live
---

# Native commands

Resolve the intended executable with `Get-Command` before assuming its name or location.
A quoted executable path needs the call operator, as in `& $executable $argument`.
Native argument quoting differs from PowerShell cmdlet binding.
Avoid complex nested quoting where a script file or documented input file is supported.

Native programs may write diagnostics to stderr even when they succeed.
Inspect the program's documented exit status and `$LASTEXITCODE` immediately after invocation.
PowerShell 5.1 can surface redirected native stderr as error records.
Do not infer success or failure from console color alone.

Check whether the chosen tool accepts separate arguments or expects a single command line.
In particular, `Start-Process -ArgumentList` joins array elements into a command line.
Quote paths containing spaces according to the receiving program's rules.
