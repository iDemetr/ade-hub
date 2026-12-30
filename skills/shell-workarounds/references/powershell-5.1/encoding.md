---
name: encoding
description: Windows PowerShell 5.1 text encoding and byte preservation.
genre: reference
mode: DocumentMode
status: live
---

# Encoding

| Symptom | Mechanism | Approach |
| --- | --- | --- |
| UTF-8 output begins with a BOM | `-Encoding utf8` writes a BOM in 5.1 | Use an explicit .NET UTF-8 encoding without a BOM when required. |
| BOM-less UTF-8 reads incorrectly | `Get-Content` defaults to the active ANSI code page without a BOM | Specify UTF-8 when the input is known to be UTF-8. |
| Redirected text is UTF-16LE | `>` and `Out-File` default to UTF-16LE for PowerShell output | Use explicit encoding or a tool's own file output option. |
| Punctuation looks garbled | Text may have been decoded with the wrong code page | Inspect file bytes and compare with the original before changing text. |

For a requested new UTF-8 file, .NET supports
`[System.IO.File]::WriteAllText($path, $text, (New-Object System.Text.UTF8Encoding($false)))`.
Use only an authorized destination and preserve existing content.
For a Git patch, prefer `git diff --output=<file>` over shell redirection.

Windows PowerShell can misread BOM-less scripts containing non-ASCII characters.
Use UTF-8 with BOM for such scripts when 5.1 must load them, or keep the script ASCII.
Console rendering alone does not establish file corruption.

[Microsoft encoding reference](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_character_encoding?view=powershell-5.1)
