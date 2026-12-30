---
name: quoting
description: Windows PowerShell 5.1 quoting and nested command text.
genre: reference
mode: DocumentMode
status: live
---

# Quoting

PowerShell parses command text before passing arguments to a native executable.
Backslash is not PowerShell's quote escape.
Single-quoted strings are literal except that a doubled single quote represents one quote.
Double-quoted strings expand variables and subexpressions.

For complex Python or JavaScript code, prefer a script file in an authorized workspace.
Pass its path as an argument and avoid nesting code inside `py -c` or `node -e`.
Check the receiving program's argument rules if a command still fails.

Use the call operator with a quoted executable path.
Pass arguments separately where possible and verify the actual received values using a harmless
fixture in an authorized environment.
Do not assemble untrusted text into an executable command.

[Microsoft parsing reference](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_parsing?view=powershell-5.1)
